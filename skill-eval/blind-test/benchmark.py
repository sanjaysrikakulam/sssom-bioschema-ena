#!/usr/bin/env python3
"""Benchmark the blind runs: cost and quality per agent and iteration, against one or more reference sets (--refs).

Quality comes from the archived outputs (runs/iteration-N/<agent>/), cost from the agent logs (not archived; they
are large). The logs are read once and the numbers kept in benchmark.json, so the tables can be re-rendered
without them.

CLI (from the repository root):
  benchmark.py collect --iteration N [--attempt K] --runs DIR --logs DIR [--meta] [--json skill-eval/blind-test/benchmark.json]
                       [--refs 1.4.2,1.4.3 --split skill-eval/blind-test/split.tsv [--exposure V=FILE]]
  benchmark.py rescore --iteration N [--attempt K] --runs DIR --refs 1.4.2,1.4.3 --split FILE [--exposure V=FILE] [--json …]
  collect and rescore take --agents a,b to touch only those agents' entries (default: all).
  Agents: sonnet, codex, pi-qwen, pi-qwen-local, pi-deepseek (compared), codex-astra (iteration 7 only, added later with
  the same inputs) and opus (the author model, iterations 6 and 7, labelled "not comparable"); an absent opus or
  codex-astra run is skipped, not marked missing.
  --split takes one file for every reference, or one per reference: "1.4.3=split.tsv,1.5.0=split-1.5.0.tsv".
  --exposure (optional, per reference "V=FILE,..."): TSV property, field, kind (pair|predicate|transfer), reason;
  every listed pair must be in that reference's split. Entries then also have "heldout_unexposed" and "exposed".
                       (quality fields only, from the archived outputs; cost and time stay; no logs needed)
  benchmark.py render  [--json …] [--out skill-eval/blind-test/benchmark_tables.md]
  benchmark.py pairs --iteration N [--attempt K] --runs DIR --ref V [--json …]   (add only the run pairs to entries
                       scored before they were kept, for the like-for-like sections; nothing else changes)
  From iteration 7 on, collect and rescore also accept the alternatives in accepted-predicates-1.7.0.tsv (ACCEPTED),
  and render adds like-for-like sections (fixed-heldout-1.7.0.tsv, agreement on common pairs) after the split tables.
  Iteration 7 is scored against reference 1.7.1 only, with split-1.7.1.tsv (REF_FOR; owner decision 3b: 1.7.1 drops
  identifier -> tolid). render then adds the like-for-like sections once more against 1.7.1 (fixed-heldout-1.7.1.tsv),
  with iterations 5 and 6 re-read against 1.7.1 from their stored run pairs.
  From iteration 7 on, collect and rescore also store the strict held-out score (exposure-1.7.1.tsv), the precision with
  accepted extras and the recall without doubtful rows (MEASURES_FROM); --attempt is checked against ATTEMPTS, and
  --probe stores one attempt of the PROBE agents under "<N>-probe" (--probe P, P > 1: "<N>-probe-P"), rendered as a
  probe only.
  benchmark.py requests --iteration N --agent A --session FILE   (backfill the model-request count from a Claude Code
                                                                   or Codex session file, for iterations whose logs are gone)
Model requests: one per call to the model. pi: `turn_end` events; Claude Code: distinct assistant message ids;
Codex: `token_count` events in its session file (~/.codex/sessions, found by the log's thread id; the exec log
itself has only one turn per prompt).
Entries are keyed by (iteration, attempt, agent): the JSON key is "<agent>" for attempt 1 (an old entry without
"attempt" is attempt 1) and "<agent>@K" for attempt K > 1. With --refs and --split an entry also has "attempt",
"status" (ok|failed|timeout|missing: RUN.meta in the archived agent folder, else the <agent>.meta log file; missing =
no archive folder) and "by_ref": per reference version the checklist pairs, precision (overall: a run pair not in the
reference, or with an object the inventory cannot resolve, is extra and listed, never in a half), recall and predicate
agreement overall and on the train and heldout pairs of the split (agreement = same predicate / shared pairs).
A split that does not match a reference's positive checklist pairs, or is malformed: exit 2, nothing written.
--meta: timings come from <logs>/<agent>.meta (run_blind.sh); otherwise from the log files' times
(birth time of <agent>.jsonl, created at launch, to its last write).
"""
import argparse, glob, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import audit_logs as A  # noqa: E402
import compare_blind as C  # noqa: E402
import make_split as M  # noqa: E402

COMPARED = ["sonnet", "codex", "pi-qwen", "pi-qwen-local", "pi-deepseek"]   # the agents compared with each other
# pi-qwen-local (iteration-7 probe 4 on): the same Qwen 3.8 27B family and size, but FP8 weights, a 120k context and a
# local vLLM instead of the remote one; its own rows, never merged with pi-qwen, so comparisons with pi-qwen are approximate.
# opus: Claude Code + Opus, the model that wrote the skill and drafted the reference. Reported in its own rows, never
# in a cross-agent comparison, and never marked "missing" where it did not run (only iterations 6 and 7 have opus runs).
# codex-astra: Codex + gpt-6.2-astra, added to iteration 7 after the other agents had run (2026-12-10), with the same
# frozen inputs. Not the author model, so comparable; but it ran in iteration 7 only, so like opus it is never marked
# "missing" where it did not run. Rendered right after codex.
AGENTS = COMPARED[:2] + ["codex-astra"] + COMPARED[2:] + ["opus"]
CODEX_AGENTS = ("codex", "codex-astra")   # model requests come from the Codex session file (codex_session)
LABEL = {"sonnet": "Claude Code + Sonnet 5.5", "codex": "Codex + gpt-6.2-sol",
         "codex-astra": "Codex + gpt-6.2-astra (added after iteration 7, same inputs)", "pi-qwen": "pi + Qwen 3.8 27B",
         "pi-qwen-local": "pi + Qwen 3.8 27B FP8 (local vLLM, 120k context)",
         "pi-deepseek": "pi + DeepSeek v4.1 flash", "opus": "Claude Code + Opus 5.5 (author model, not comparable)"}
# The exposure list each iteration is scored with (--exposure): another iteration's list is refused, and from
# iteration 6 on an exposure list is required whenever --refs is given.
EXPOSURE_FOR = {4: "exposure-1.6.0.tsv", 5: "exposure-1.6.0.tsv", 6: "exposure-1.7.0.tsv", 7: "exposure-1.7.0.tsv"}
# From iteration 7 on, a run's predicate also agrees when it is the alternative this file accepts for that pair (per
# reference version; owner approval 2026-12-10). Iterations 1-6 stay strict; render adds iteration 6 rescored with it.
ACCEPTED_FROM = 7
# 1.7.1 has its own file: the three 1.7.0 rows plus studyTitle -> project name (B6b, owner approval 2026-12-10); the 1.7.0
# file is unchanged and still read for the first like-for-like block.
ACCEPTED = {"1.7.0": "accepted-predicates-1.7.0.tsv", "1.7.1": "accepted-predicates-1.7.1.tsv"}
# The fixed held-out set for like-for-like recall (derive_fixed_heldout), and the reference each iteration's run pairs
# are read under for the like-for-like sections (1.6.1 and 1.7.0 have the same pairs and predicates).
FIXED_HELDOUT = "fixed-heldout-1.7.0.tsv"
FIXED_SPLIT = "split-1.6.0.tsv"
LFL_REF = {5: "1.6.1", 6: "1.7.0"}   # the first like-for-like block: iterations 5 and 6 only
# Iteration 7 is scored against 1.7.1 only, with this split (owner decision 3b, 2026-12-10: 1.7.1 = 1.7.0 minus
# identifier -> tolid). check_reference refuses any other --refs or --split for it. Iterations 1-6 are not touched.
REF_FOR = {7: {"1.7.1": "split-1.7.1.tsv"}}
# The second like-for-like block, against 1.7.1: the fixed held-out set without identifier -> tolid, and where each
# iteration's stored run pairs are read (1.6.1, 1.7.0 and 1.7.1 have the same target inventory).
FIXED_HELDOUT_171 = "fixed-heldout-1.7.1.tsv"
LFL_REF_171 = {5: "1.6.1", 6: "1.7.0", 7: "1.7.1"}
# Iteration 7 additions (owner approval 2026-12-10), reported next to the measures above, never instead of them:
# a strict exposure list (B4c; held-out recall without exposed pairs is reported with both lists) and its fixed set;
# accepted extras (B2a: rule-permitted pairs the reference lacks count as neither hit nor miss in a second precision);
# doubtful reference rows (B8b: recall also without them). collect and rescore add them from MEASURES_FROM on.
MEASURES_FROM = 7
EXPOSURE_STRICT_FOR = {7: "exposure-1.7.1.tsv"}
FIXED_HELDOUT_171_STRICT = "fixed-heldout-1.7.1-strict.tsv"
ACCEPTED_EXTRAS = {"1.7.1": "accepted-extras-1.7.1.tsv"}
DOUBTFUL = {"1.7.1": "doubtful-1.7.1.tsv"}
# Planned attempts per agent (B9a): collect and rescore refuse a higher --attempt. A probe (--probe, owner rule) is one
# attempt of each listed agent, stored under "<N>-probe" and rendered as a probe, never as iteration results.
ATTEMPTS = {7: {"sonnet": 3, "codex": 3, "codex-astra": 3, "opus": 3, "pi-deepseek": 5, "pi-qwen": 5, "pi-qwen-local": 5}}
PROBE = {7: ["sonnet", "pi-deepseek", "pi-qwen", "pi-qwen-local"]}
# Agents left out of an iteration by the owner (2026-12-10: final iteration 7 without Qwen, remote or local). render marks
# their cells and rows "not run ... (owner decision)" instead of "–" or no row, so the gap never reads as a failure.
NOT_RUN = {7: ["pi-qwen", "pi-qwen-local"]}


def not_run(agent, iteration):
    """The render text for an agent the owner left out of an iteration, else None."""
    return f"not run in iteration {iteration} (owner decision)" if agent in NOT_RUN.get(int(iteration), ()) else None
RULINGS = [("sex", "sex"), ("environmentalSystem", "habitat"), ("collector", "collected by"),
           ("dateCollected", "collection date"), ("collectionMethod", "sample collection method")]


def tokens(log):
    t = {"input": 0, "cached_input": 0, "output": 0, "reasoning": 0, "cost_usd": None, "logged": False}
    for line in open(log, encoding="utf-8"):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") == "message_end" and e.get("message", {}).get("role") == "assistant":   # pi
            u = e["message"].get("usage") or {}
            t["logged"] = t["logged"] or "usage" in e["message"]
            t["input"] += u.get("input", 0) + u.get("cacheRead", 0)
            t["cached_input"] += u.get("cacheRead", 0)
            t["output"] += u.get("output", 0)
            t["reasoning"] += u.get("reasoning", 0)
        elif e.get("type") == "turn.completed":                                                  # codex
            u = e.get("usage") or {}
            t["logged"] = t["logged"] or "usage" in e
            t["input"] += u.get("input_tokens", 0)
            t["cached_input"] += u.get("cached_input_tokens", 0)
            t["output"] += u.get("output_tokens", 0)
            t["reasoning"] += u.get("reasoning_output_tokens", 0)
        elif e.get("type") == "result":                                                          # claude
            u = e.get("usage") or {}
            t["logged"] = t["logged"] or "usage" in e or e.get("total_cost_usd") is not None
            t["input"] = u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + \
                u.get("cache_read_input_tokens", 0)
            t["cached_input"] = u.get("cache_read_input_tokens", 0)
            t["output"] = u.get("output_tokens", 0)
            t["reasoning"] = (u.get("output_tokens_details") or {}).get("thinking_tokens", 0)
            t["cost_usd"] = e.get("total_cost_usd")
    return t


def _events(path):
    for line in open(path, encoding="utf-8"):
        try:
            yield json.loads(line)
        except ValueError:
            continue


def requests(path):
    """Model requests in a pi log, a Claude Code stream or session file, or a Codex session file; None if unknown."""
    turn_end, claude_ids, codex = 0, set(), 0
    for e in _events(path):
        typ = e.get("type")
        if typ == "turn_end":
            turn_end += 1
        elif typ == "assistant" and isinstance(e.get("message"), dict) and e["message"].get("id"):
            claude_ids.add(e["message"]["id"])
        elif typ == "event_msg" and (e.get("payload") or {}).get("type") == "token_count" and e["payload"].get("info"):
            codex += 1      # info null = a rate-limit update, not a model request
    return turn_end or len(claude_ids) or codex or None


def codex_session(log):
    """The Codex session file for an exec log, found by its thread id (sub-agent sessions are other files, not counted)."""
    tid = next((e.get("thread_id") for e in _events(log) if e.get("type") == "thread.started"), None)
    home = os.environ.get("CODEX_HOME", os.path.expanduser("~/.codex"))
    hits = sorted(glob.glob(os.path.join(home, "sessions", "**", f"*{tid}*.jsonl"), recursive=True)) if tid else []
    if len(hits) > 1:
        print(f"warning: {len(hits)} Codex session files for thread {tid}; using {hits[0]}", file=sys.stderr)
    return hits[0] if hits else None


def timing(logs, agent, meta):
    if meta:
        m = dict(l.strip().split("=", 1) for l in open(os.path.join(logs, agent + ".meta")) if "=" in l)
        return int(m["end"]) - int(m["start"]), int(m.get("exit", -1))
    import subprocess   # birth time of the log (created by the shell redirect at launch) to its last write
    log = os.path.join(logs, agent + ".jsonl")
    start = int(subprocess.run(["stat", "-c", "%W", log], capture_output=True, text=True).stdout.strip() or 0)
    return int(os.stat(log).st_mtime - start), None


def audit(log):
    calls, outside, risks = 0, set(), set()
    for s in A.calls(log):
        calls += 1
        for m in A.PATH.findall(s):
            if m.startswith(("/home/", "/Users/", "/root")) and not any(k in m for k in ("python", "miniforge", "conda")):
                outside.add(m)
        for m in A.RISK.findall(s):
            risks.add(m.strip())
    return calls, sorted(outside), sorted(risks)


def quality(run_dir):
    tidx, kind = C.target_index()
    ref = C.canon_rows([r for p in C.REF for r in C.read(p)], tidx)
    files = sorted(p for p in glob.glob(os.path.join(run_dir, "**", "*.sssom.tsv"), recursive=True)
                   if "/versions/" not in p)
    got = C.canon_rows([r for p in files for r in C.read(p)], tidx)
    pos = lambda rs: {(r["_s"], r["_o"]): r for r in rs if C.NTF not in (r["_s"], r["_o"])}
    rp, gp = pos(ref), pos(got)
    q = {"files": len(files), "validator_errors": 0}
    for p in files:
        n, _ = C.validate(p)
        q["validator_errors"] += n if n is not None else 1
    for setname in ("checklist", "core"):
        r_ = {k for k in rp if kind.get(k[1]) == setname}
        g_ = {k for k in gp if kind.get(k[1]) == setname}
        both = r_ & g_
        same = {k for k in both if rp[k]["predicate_id"] == gp[k]["predicate_id"]}
        q[setname] = {"ref": len(r_), "run": len(g_), "both": len(both), "same_predicate": len(same),
                      "precision": round(len(both) / len(g_), 3) if g_ else None,
                      "recall": round(len(both) / len(r_), 3) if r_ else None,
                      "predicate_agreement": round(len(same) / len(both), 3) if both else None,
                      "only_run": sorted(f"{s} → {o}" for s, o in g_ - r_)}
    srcs = C.source_names()
    q["sources_decided"] = len({r["_s"] for r in got if r["_s"] in srcs})
    q["targets_decided"] = len({r["_o"] for r in got if kind.get(r["_o"]) == "checklist"})
    q["rulings_exact"] = sum(1 for k in RULINGS if gp.get(k, {}).get("predicate_id") == "skos:exactMatch")
    vts = [len((r.get("value_transformation") or "").strip()) for r in got
           if C.NTF not in (r["_s"], r["_o"]) and kind.get(r["_o"]) == "checklist"]
    q["vt_rows"] = sum(1 for n in vts if n)      # positive checklist rows with a value_transformation
    q["vt_missing"] = sum(1 for n in vts if not n)   # positive checklist rows without one (not counted as length 0)
    q["vt_mean_len"] = round(sum(vts) / q["vt_rows"], 1) if q["vt_rows"] else None
    q["rows_base_ge_090"] = sum(1 for r in gp.values() if (C.f(r.get("base_confidence")) or 0) >= 0.9)
    q["narrow_or_exact_on_carriers"] = sorted(
        f"{s} → {o} ({gp[(s, o)]['predicate_id']})" for s, o in gp
        if s in ("identifier", "alternateIdentifier", "sameAs", "isRelatedTo", "hasPart", "isPartOf")
        and gp[(s, o)]["predicate_id"] in ("skos:narrowMatch", "skos:exactMatch"))
    return q


def run_files(run_dir):
    return sorted(p for p in glob.glob(os.path.join(run_dir, "**", "*.sssom.tsv"), recursive=True)
                  if "/versions/" not in p)


def entry_key(agent, attempt):
    return agent if attempt == 1 else f"{agent}@{attempt}"


def entries(it):
    """(agent, attempt, entry) of one iteration, in AGENTS order then attempt; an entry without attempt is attempt 1."""
    out = []
    for key, e in it.items():
        agent, _, k = key.partition("@")
        if agent in AGENTS:
            out.append((AGENTS.index(agent), int(k) if k else 1, agent, e))
    return [(ag, k, e) for _, k, ag, e in sorted(out, key=lambda x: x[:2])]


def agrees(rp, k, pred, accepted=None):
    """The run's predicate for reference pair k agrees: the reference predicate, or an accepted alternative."""
    return rp[k] == pred or pred in (accepted or {}).get(k, ())


def split_scores(rp, gp, half, exposed=None, accepted=None, exposed_strict=None, extras=None, doubtful=None):
    """rp, gp: {(property, field): predicate} of the reference's and the run's checklist pairs; half: {pair: train|heldout}.
    A run pair not in rp is extra: it counts against precision and is in no half. exposed: {pair: {kind}} (kind pair,
    predicate or transfer; a plain set of pairs means kind pair) for decisions the brief or the skill gives away; when
    given, "heldout_unexposed" scores the heldout pairs without them: recall leaves out pair exposures, agreement
    leaves out pair and predicate exposures; transfer exposures only matter for transfer scores.
    accepted: {pair: {predicate}} alternatives that also count as the same predicate (iteration 7 on).
    Iteration 7 on, each only when given: exposed_strict (as exposed) adds "heldout_unexposed_strict"; extras (pairs the
    rules permit, not in rp) adds "precision_accepted_extras" (shared / (run pairs - listed run pairs)); doubtful
    (reference pairs) adds "recall_without_doubtful"."""
    shared = {k for k in gp if k in rp}
    same = {k for k in shared if agrees(rp, k, gp[k], accepted)}
    ratio = lambda a, b: round(a / b, 3) if b else None
    r = {"pairs": len(gp), "precision": ratio(len(shared), len(gp)), "recall": ratio(len(shared), len(rp)),
         "agreement": ratio(len(same), len(shared)), "n_ref": len(rp)}
    halves = [("train", "train", set(), set()), ("heldout", "heldout", set(), set())]
    if exposed is not None:
        if not isinstance(exposed, dict):
            exposed = {k: {"pair"} for k in exposed}
        no_pair = {k for k, ks in exposed.items() if "pair" in ks}
        no_pred = {k for k, ks in exposed.items() if ks & {"pair", "predicate"}}
        halves.append(("heldout_unexposed", "heldout", no_pair, no_pred))
        r["exposed"] = sorted([s, o, k] for (s, o), ks in exposed.items() for k in ks)
    if exposed_strict is not None:
        halves.append(("heldout_unexposed_strict", "heldout", {k for k, ks in exposed_strict.items() if "pair" in ks},
                       {k for k, ks in exposed_strict.items() if ks & {"pair", "predicate"}}))
        r["exposed_strict"] = sorted([s, o, k] for (s, o), ks in exposed_strict.items() for k in ks)
    if extras is not None:
        n_ext = len((set(gp) & set(extras)) - set(rp))
        r["precision_accepted_extras"] = ratio(len(shared), len(gp) - n_ext)
        r["n_accepted_extras"] = n_ext
    if doubtful is not None:
        keep = set(rp) - set(doubtful)
        r["recall_without_doubtful"] = ratio(len(shared & keep), len(keep))
    for name, h, drop, drop_agree in halves:
        ref_h = {k for k in rp if half.get(k) == h} - drop
        sh = shared & ref_h
        sa = sh - drop_agree
        r[name] = {"recall": ratio(len(sh), len(ref_h)), "agreement": ratio(len(sa & same), len(sa)),
                   "n_ref": len(ref_h), "n_shared": len(sh), "n_agree": len(sa), "n_same": len(sa & same)}
    r["extra_pairs"] = sorted([s, o] for s, o in set(gp) - set(rp))
    return r


def read_exposure(path, half):
    """{pair: {kind}} from an exposure TSV (property, field, kind, reason); ValueError when malformed or a pair is not in
    the split. A pair may be listed once per kind."""
    out, header = {}, False
    for n, line in enumerate(open(path, encoding="utf-8").read().split("\n"), 1):
        if not line or line.startswith("#"):
            continue
        cols = line.split("\t")
        if not header:
            if cols != ["property", "field", "kind", "reason"]:
                raise ValueError(f"exposure {path} line {n}: bad header")
            header = True
            continue
        if len(cols) != 4 or not all(cols) or cols[2] not in ("pair", "predicate", "transfer"):
            raise ValueError(f"exposure {path} line {n}: malformed (kind must be pair, predicate or transfer)")
        if (cols[0], cols[1]) not in half:
            raise ValueError(f"exposure {path} line {n}: pair {cols[0]} -> {cols[1]} is not in the split")
        out.setdefault((cols[0], cols[1]), set()).add(cols[2])
    return out


def read_accepted(path, version):
    """{pair: {also accepted predicate}} from an accepted-predicates TSV (subject_id, object_id, reference_predicate,
    also_accepted, reason); ValueError when malformed, a pair is not a checklist pair of the reference, or the
    reference predicate is not the reference's."""
    tidx, kind = C.target_index(version)
    rp = ref_predicates(version)
    out, header = {}, False
    for n, line in enumerate(open(path, encoding="utf-8").read().split("\n"), 1):
        if not line or line.startswith("#"):
            continue
        cols = line.split("\t")
        if not header:
            if cols != ["subject_id", "object_id", "reference_predicate", "also_accepted", "reason"]:
                raise ValueError(f"accepted {path} line {n}: bad header")
            header = True
            continue
        if len(cols) != 5 or not all(cols):
            raise ValueError(f"accepted {path} line {n}: malformed")
        r = C.canon_rows([{"subject_id": cols[0], "object_id": cols[1]}], tidx)[0]
        k = (r["_s"], r["_o"])
        if rp.get(k) != cols[2]:
            raise ValueError(f"accepted {path} line {n}: {k[0]} -> {k[1]} is {rp.get(k)} in {version}, not {cols[2]}")
        if cols[3] == cols[2]:
            raise ValueError(f"accepted {path} line {n}: the alternative is the reference predicate")
        out.setdefault(k, set()).add(cols[3])
    return out


def accepted_for(iteration):
    """{version: accepted alternatives} for an iteration (ACCEPTED_FROM on), else None."""
    if iteration < ACCEPTED_FROM:
        return None
    return {v: read_accepted(os.path.join(HERE, f), v) for v, f in ACCEPTED.items()}


def read_pair_list(path, version, in_ref):
    """{(property, field)} from a TSV (property, field, reason): accepted extras (in_ref False: no pair of the reference,
    every field a checklist field of its inventory) or doubtful rows (in_ref True: every pair a reference checklist pair).
    ValueError when malformed or on the wrong side of the reference."""
    rp = ref_predicates(version)
    _, kind = C.target_index(version)
    out, header = set(), False
    for n, line in enumerate(open(path, encoding="utf-8").read().split("\n"), 1):
        if not line or line.startswith("#"):
            continue
        cols = line.split("\t")
        if not header:
            if cols != ["property", "field", "reason"]:
                raise ValueError(f"pair list {path} line {n}: bad header")
            header = True
            continue
        if len(cols) != 3 or not all(cols):
            raise ValueError(f"pair list {path} line {n}: malformed")
        k = (cols[0], cols[1])
        if in_ref and k not in rp:
            raise ValueError(f"pair list {path} line {n}: {k[0]} -> {k[1]} is not a checklist pair of {version}")
        if not in_ref and (k in rp or kind.get(k[1]) != "checklist"):
            raise ValueError(f"pair list {path} line {n}: {k[0]} -> {k[1]} is in {version} or not a checklist field")
        out.add(k)
    return out


def measures_for(iteration, refs):
    """{version: {"exposed_strict", "extras", "doubtful"}} for the iteration-7 additions (MEASURES_FROM on), else None.
    refs: load_refs output (the split of each reference checks the strict exposure list)."""
    if iteration < MEASURES_FROM:
        return None
    out = {}
    for v, (_, _, _, half, _) in refs.items():
        m = {}
        if iteration in EXPOSURE_STRICT_FOR:
            m["exposed_strict"] = read_exposure(os.path.join(HERE, EXPOSURE_STRICT_FOR[iteration]), half)
        if v in ACCEPTED_EXTRAS:
            m["extras"] = read_pair_list(os.path.join(HERE, ACCEPTED_EXTRAS[v]), v, in_ref=False)
        if v in DOUBTFUL:
            m["doubtful"] = read_pair_list(os.path.join(HERE, DOUBTFUL[v]), v, in_ref=True)
        out[v] = m
    return out


def ref_predicates(version):
    """{(property, field): predicate} of a reference's positive checklist pairs."""
    tidx, kind = C.target_index(version)
    rp = {}
    for r in C.canon_rows([r for p in C.ref_paths(version) for r in C.read(p)], tidx):
        if C.NTF not in (r["_s"], r["_o"]) and kind.get(r["_o"]) == "checklist":
            rp.setdefault((r["_s"], r["_o"]), r["predicate_id"])
    return rp


def per_ref(arg, versions, what):
    """"FILE" (all versions) or "V=FILE,V=FILE" -> {version: FILE}; ValueError when a version has none."""
    if "=" not in arg:
        return {v: arg for v in versions}
    m = dict(x.split("=", 1) for x in arg.split(",") if x)
    missing = [v for v in versions if v not in m]
    if missing:
        raise ValueError(f"--{what} has no file for reference {', '.join(missing)}")
    return m


def parse_refs(refs, split, exposure):
    versions = [v for v in refs.split(",") if v]
    if not versions:
        raise ValueError("--refs is empty")
    splits = per_ref(split, versions, "split")
    exp = {}
    if exposure:
        if "=" not in exposure:
            raise ValueError("--exposure takes V=FILE per reference")
        exp = dict(x.split("=", 1) for x in exposure.split(",") if x)
    return load_refs(versions, splits, exp)


def load_refs(versions, split_path, exposure=None):
    """{version: (tidx, kind, ref checklist pairs {pair: predicate}, split {pair: half}, exposed pairs or None)};
    split_path: one file or {version: file}; ValueError on any mismatch."""
    refs = {}
    for v in versions:
        if not C.version_exists(v):
            raise ValueError(f"no reference snapshot mapping/versions/{v}/ (with both SSSOM files and inventory)")
        tidx, kind = C.target_index(v)
        rp = ref_predicates(v)
        sp = split_path[v] if isinstance(split_path, dict) else split_path
        try:
            half = M.read_split(sp, rp.keys())
        except ValueError as e:
            raise ValueError(f"split {sp} against {v}: {e}")
        ex = read_exposure((exposure or {})[v], half) if v in (exposure or {}) else None
        refs[v] = (tidx, kind, rp, half, ex)
    return refs


def run_pairs(run_dir, tidx, kind):
    """({(property, field): predicate} of a run's checklist pairs, including unresolved objects "?…"; unresolved)."""
    gp, unresolved = {}, set()
    for r in C.canon_rows([r for p in run_files(run_dir) for r in C.read(p)], tidx):
        if C.NTF in (r["_s"], r["_o"]):
            continue
        if r["_o"].startswith("?"):
            unresolved.add(r["_o"])
        elif kind.get(r["_o"]) != "checklist":
            continue                      # a core-set pair: not part of the checklist split
        gp.setdefault((r["_s"], r["_o"]), r["predicate_id"])
    return gp, unresolved


def score_run(run_dir, refs, accepted=None, measures=None):
    """Scores per reference; accepted: {version: {pair: {predicate}}} (accepted_for); measures: measures_for. Each score
    also keeps the run's checklist pairs ("run_pairs": [property, field, predicate]) for the like-for-like sections."""
    out = {}
    for v, (tidx, kind, rp, half, ex) in refs.items():
        gp, unresolved = run_pairs(run_dir, tidx, kind)
        acc = (accepted or {}).get(v)
        m = (measures or {}).get(v) or {}
        s = split_scores(rp, gp, half, ex, acc, m.get("exposed_strict"), m.get("extras"), m.get("doubtful"))
        s["unresolved"] = sorted(unresolved)
        s["run_pairs"] = sorted([k[0], k[1], p] for k, p in gp.items())
        if acc:
            s["accepted"] = sorted([k[0], k[1], p] for k, ps in acc.items() for p in ps)
        out[v] = s
    return out


def read_meta(path):
    if not os.path.exists(path):
        return {}
    return dict(l.strip().split("=", 1) for l in open(path, encoding="utf-8") if "=" in l)


def status_of(run, logs, agent):
    m = read_meta(os.path.join(run, "RUN.meta"))
    if m.get("status") in ("ok", "failed", "timeout"):
        return m["status"]
    lm = read_meta(os.path.join(logs, agent + ".meta"))
    if lm.get("status") in ("ok", "failed", "timeout"):
        return lm["status"]
    ex = lm.get("exit")
    return "ok" if ex in (None, "0") else "timeout" if ex == "124" else "failed"


def prepare(a):
    """Parsed --refs/--split as load_refs, or None when not given; ValueError for a bad combination. Collecting without
    --refs is a deliberate cost-only collection (status, time, tool calls, tokens; no scores, no exposure check)."""
    check_plan(a)
    if bool(a.refs) != bool(a.split):
        raise ValueError("--refs and --split go together")
    if not a.refs:
        if getattr(a, "exposure", None):
            raise ValueError("--exposure needs --refs and --split")
        return None
    check_reference(a.iteration, a.refs, a.split)
    check_exposure(a.iteration, getattr(a, "exposure", None), [v for v in a.refs.split(",") if v])
    return parse_refs(a.refs, a.split, getattr(a, "exposure", None))


def check_plan(a):
    """ValueError when --attempt is below 1 or exceeds the planned attempts of an agent (ATTEMPTS), or a --probe is not
    one attempt of the probe agents of an iteration in PROBE."""
    it, k, probe = a.iteration, getattr(a, "attempt", 1), getattr(a, "probe", False)
    names = getattr(a, "agents", None)
    if k < 1:
        raise ValueError(f"--attempt counts from 1, not {k}")
    if probe is not False and probe < 1:
        raise ValueError(f"--probe counts from 1, not {probe}")
    if probe:
        if it not in PROBE:
            raise ValueError(f"iteration {it} has no probe")
        if k != 1:
            raise ValueError("a probe is one attempt (--attempt 1)")
        bad = [n for n in (names.split(",") if names else []) if n not in PROBE[it]]
        if bad:
            raise ValueError(f"the iteration-{it} probe runs {', '.join(PROBE[it])} only, not {', '.join(bad)}")
        return
    plan = ATTEMPTS.get(it)
    if plan:
        over = [n for n in (names.split(",") if names else AGENTS) if k > plan.get(n, 0)]
        if over:
            raise ValueError(f"iteration {it} plans {', '.join(f'{n} {plan.get(n, 0)}' for n in over)} attempts, not {k}")


def it_key(a):
    """The benchmark.json key of an iteration, or of its probe ("<N>-probe"; probe P > 1: "<N>-probe-P")."""
    p = getattr(a, "probe", False)
    return str(a.iteration) if not p else f"{a.iteration}-probe" + (f"-{int(p)}" if p > 1 else "")


def check_reference(iteration, refs, split):
    """ValueError when an iteration in REF_FOR is not scored against exactly its references and split files (the same
    files of this folder, not copies)."""
    want = REF_FOR.get(iteration)
    if not want:
        return
    versions = [v for v in refs.split(",") if v]
    if versions != list(want):
        raise ValueError(f"iteration {iteration} is scored against {','.join(want)} only, not {refs}")
    splits = per_ref(split, versions, "split")
    for v, f in want.items():
        if os.path.realpath(splits[v]) != os.path.realpath(os.path.join(HERE, f)):
            raise ValueError(f"iteration {iteration} uses {f} of this folder for {v}, not {splits[v]}")


def check_exposure(iteration, exposure, versions=()):
    """ValueError when --exposure names another iteration's list (EXPOSURE_FOR). From iteration 6 on, every reference in
    --refs needs exactly this repository's list (same file, not a copy or a renamed list) and no other key is allowed."""
    want = EXPOSURE_FOR.get(iteration)
    if not want:
        return
    files = [x.split("=", 1)[-1] for x in (exposure or "").split(",") if x]
    if iteration >= 6:
        if not files:
            raise ValueError(f"iteration {iteration} needs --exposure V={want}")
        if any("=" not in x for x in exposure.split(",") if x):
            raise ValueError("--exposure takes V=FILE per reference")
        m = dict(x.split("=", 1) for x in exposure.split(",") if x)
        unknown = sorted(set(m) - set(versions))
        missing = [v for v in versions if v not in m]
        if unknown or missing:
            raise ValueError(f"iteration {iteration}: --exposure needs one {want} per reference in --refs"
                             + (f"; unknown key(s) {', '.join(unknown)}" if unknown else "")
                             + (f"; missing for {', '.join(missing)}" if missing else ""))
        real = os.path.realpath(os.path.join(HERE, want))
        bad = sorted({f for f in m.values() if os.path.realpath(f) != real})
        if bad:
            raise ValueError(f"iteration {iteration} is scored with {want} of this folder, not {', '.join(bad)}")
        return
    known = set(EXPOSURE_FOR.values())     # another iteration's list is refused; other names (test fixtures) pass
    bad = [f for f in files if os.path.basename(f) in known and os.path.basename(f) != want]
    if bad:
        raise ValueError(f"iteration {iteration} is scored with {want}, not {', '.join(bad)}")


def save(path, data):
    json.dump(data, open(path, "w"), indent=1, ensure_ascii=False)


def selected(a):
    """--agents a,b (default: all AGENTS, or the probe agents with --probe); an unknown name is an error."""
    if not getattr(a, "agents", None):
        return [n for n in AGENTS if n in PROBE[a.iteration]] if getattr(a, "probe", False) else AGENTS
    names = a.agents.split(",")
    bad = [n for n in names if n not in AGENTS]
    if bad:
        raise SystemExit(f"benchmark: unknown agent(s) {', '.join(bad)}; known: {', '.join(AGENTS)}")
    return [n for n in AGENTS if n in names]


def collect(a):
    try:
        refs = prepare(a)
    except (ValueError, OSError) as e:
        print(f"benchmark: {e}", file=sys.stderr)
        return 2
    data = json.load(open(a.json)) if os.path.exists(a.json) else {}
    it = data.setdefault(it_key(a), {})
    for agent in selected(a):
        run = os.path.join(a.runs, agent)
        log = os.path.join(a.logs, agent + ".jsonl")
        key = entry_key(agent, a.attempt)
        if refs and not os.path.isdir(run) and agent in COMPARED and not getattr(a, "probe", False):
            it[key] = {"attempt": a.attempt, "status": "missing"}
            print(agent, "missing", file=sys.stderr)
            continue
        if not os.path.isdir(run) or not os.path.exists(log):
            continue
        secs, rc = timing(a.logs, agent, a.meta)
        calls, outside, risks = audit(log)
        src = codex_session(log) if agent in CODEX_AGENTS else log
        it[key] = {"seconds": secs, "exit": rc, "tool_calls": calls, "outside_paths": outside, "risky": risks,
                   "requests": requests(src) if src else None, "tokens": tokens(log), "quality": quality(run)}
        if refs:
            it[key] = {"attempt": a.attempt, "status": status_of(run, a.logs, agent), **it[key],
                       "by_ref": score_run(run, refs, accepted_for(a.iteration), measures_for(a.iteration, refs))}
        print(agent, "done", file=sys.stderr)
    save(a.json, data)
    return 0


def rescore(a):
    try:
        refs = prepare(a)
        if not refs:
            raise ValueError("--refs and --split are required")
    except (ValueError, OSError) as e:
        print(f"benchmark: {e}", file=sys.stderr)
        return 2
    data = json.load(open(a.json))
    for agent, k, e in entries(data.get(it_key(a), {})):
        run = os.path.join(a.runs, agent)
        if k != a.attempt or agent not in selected(a) or e.get("status") == "missing" or not os.path.isdir(run):
            continue
        e["quality"] = quality(run)
        e["by_ref"] = score_run(run, refs, accepted_for(a.iteration), measures_for(a.iteration, refs))
        print(agent, "rescored", file=sys.stderr)
    save(a.json, data)
    return 0


def add_pairs(a):
    """Add only "run_pairs" to by_ref[--ref] of existing entries (iterations scored before run_pairs were kept); every
    other field stays as it is, so the tables of those iterations do not change."""
    data = json.load(open(a.json))
    tidx, kind = C.target_index(a.ref)
    for agent, k, e in entries(data.get(str(a.iteration), {})):
        run = os.path.join(a.runs, agent)
        if k != a.attempt or e.get("status") == "missing" or not os.path.isdir(run):
            continue
        if a.ref not in e.get("by_ref", {}):
            print(f"benchmark: {agent} attempt {k} has no score against {a.ref}", file=sys.stderr)
            return 2
        gp, _ = run_pairs(run, tidx, kind)
        e["by_ref"][a.ref]["run_pairs"] = sorted([s, o, p] for (s, o), p in gp.items())
        print(agent, "pairs added", file=sys.stderr)
    save(a.json, data)
    return 0


def derive_fixed_heldout(split, exposure_files, keep=None):
    """Held-out pairs of the split that no listed exposure file marks with kind "pair" (the kind recall leaves out);
    keep: only pairs in it (a later reference's pairs, e.g. ref_predicates("1.7.1"))."""
    half = M.read_split(split)
    out = {k for k, h in half.items() if h == "heldout"}
    for f in exposure_files:
        out -= {k for k, ks in read_exposure(f, half).items() if "pair" in ks}
    return out if keep is None else out & set(keep)


def read_fixed_heldout(path):
    out, header = set(), False
    for n, line in enumerate(open(path, encoding="utf-8").read().split("\n"), 1):
        if not line or line.startswith("#"):
            continue
        cols = line.split("\t")
        if not header:
            if cols != ["property", "field"]:
                raise ValueError(f"fixed held-out {path} line {n}: bad header")
            header = True
            continue
        if len(cols) != 2 or not all(cols):
            raise ValueError(f"fixed held-out {path} line {n}: malformed")
        out.add((cols[0], cols[1]))
    return out


def fixed_recall(gp, fixed):
    """(fixed pairs the run found, size of the fixed set); the predicate does not matter for recall."""
    return len(fixed & set(gp)), len(fixed)


def common_agreement(runs_a, runs_b, rp, accepted=None):
    """runs_a, runs_b: the {pair: predicate} of one agent's ok attempts in two iterations. Common pairs: reference pairs
    found in at least one attempt of each iteration. Returns (number of common pairs, (same, shared) summed over the
    attempts of a, the same for b), counting only common pairs."""
    found = lambda runs: {k for gp in runs for k in gp if k in rp}
    common = found(runs_a) & found(runs_b)
    def tally(runs):
        sh = [(k, gp[k]) for gp in runs for k in gp if k in common]
        return sum(1 for k, p in sh if agrees(rp, k, p, accepted)), len(sh)
    return len(common), tally(runs_a), tally(runs_b)


def like_for_like_sections(data, its):
    """Added from iteration 7 on, from the stored run pairs: iteration 6 rescored with the accepted alternatives,
    recall on the fixed never-exposed held-out set (iterations 5 on), predicate agreement on common pairs. First block:
    iterations 5 and 6 against 1.6.1/1.7.0 (as before reference 1.7.1); second block: iterations 5-7 against 1.7.1."""
    first = _lfl_block(
        data, its, LFL_REF, lambda i: LFL_REF[i], "1.7.0", FIXED_HELDOUT, "",
        ["", "### Like-for-like measures (added for iteration 7)", "",
         "From the run pairs kept in `benchmark.json`. Only ok attempts. Iteration 5 is read against 1.6.1, later "
         "iterations against 1.7.0 (the same pairs and predicates). The tables above are unchanged."])
    second = _lfl_block(
        data, its, LFL_REF_171, lambda i: "1.7.1", "1.7.1", FIXED_HELDOUT_171, " (1.7.1)", more=True, intro=
        ["", "### Like-for-like against reference 1.7.1 (added for iteration 7)", "",
         "Iteration 7 is scored against reference 1.7.1 (owner decision 3b): 1.7.0 without identifier -> tolid, 52 "
         "checklist pairs; nothing else changes. To compare on the same reference, iterations 5 and 6 are read "
         "again against 1.7.1, from their stored run pairs (read under 1.6.1 and 1.7.0, which have the same target "
         "fields). Only ok attempts. A run pair identifier -> tolid is now outside the reference. The tables above "
         "are unchanged."])
    return first + (second if first else [])


def _fixed_table(lfl, cols, fixed, title, text):
    out = ["", title, "", text, "",
           "| Agent | Attempt | " + " | ".join(f"it{i}" for i in cols) + " |", "|---|---|" + "---|" * len(cols)]
    frac = lambda a, b: f"{pct(a / b if b else None)} ({a}/{b})"
    for ag in AGENTS:
        byk = {i: dict(lfl[i].get(ag, [])) for i in cols}
        ks = sorted({k for i in cols for k in byk[i]})
        if not ks:
            continue
        for k in ks:
            out.append(f"| {LABEL[ag]} | {k} | " + " | ".join(
                "{}/{}".format(*fixed_recall(byk[i][k], fixed)) if k in byk[i] else not_run(ag, i) or "–" for i in cols)
                + " |")
        sums = []
        for i in cols:
            f = [fixed_recall(gp, fixed) for gp in byk[i].values()]
            sums.append(frac(sum(x for x, _ in f), sum(n for _, n in f)) if f else not_run(ag, i) or "–")
        out.append(f"| {LABEL[ag]} | all ok attempts | " + " | ".join(sums) + " |")
    return out


def _overall_table(lfl, cols, refp, extras, doubtful, fixed, fixed_strict, tag, files):
    """A9/B2a/B8b: precision (strict and with accepted extras), recall (all and without doubtful rows) and both fixed-set
    recalls, pooled over the ok attempts of each agent and iteration."""
    frac = lambda a, b: f"{pct(a / b if b else None)} ({a}/{b})"
    out = ["", f"### Like-for-like{tag}: overall precision and recall", "",
           "How to read this table: each figure is pooled over the ok attempts (counts summed, then divided); the counts "
           "are in brackets. Precision, strict: run pairs in the reference / run pairs. Precision, accepted extras: the "
           f"same with the run pairs listed in `{files[0]}` left out of the denominator (neither hit nor miss). Recall: "
           "run pairs in the reference / (reference pairs × attempts); without doubtful rows: the pairs of "
           f"`{files[1]}` left out. Fixed and fixed, strict: recall on `{files[2]}` and `{files[3]}`. Example: Sonnet, "
           "iteration 5, recall 106/156 = 68 %: its three attempts found 37, 36 and 33 of the 52 pairs.", "",
           "| Agent | Iteration | Ok attempts | Precision, strict | Precision, accepted extras | Recall | "
           "Recall without doubtful rows | Fixed held-out | Fixed held-out, strict |", "|---|---|---|---|---|---|---|---|---|"]
    for ag in AGENTS:
        ran = any(lfl[i].get(ag) for i in cols)
        for i in cols:
            runs = [gp for _, gp in lfl[i].get(ag, [])]
            if not runs:
                if ran and not_run(ag, i):
                    out.append(f"| {LABEL[ag]} | {i} | {not_run(ag, i)} |" + " – |" * 6)
                continue
            rp = refp[i]
            keep = set(rp) - doubtful
            sh = [len(set(gp) & set(rp)) for gp in runs]
            n = [len(gp) for gp in runs]
            ne = [len((set(gp) & extras) - set(rp)) for gp in runs]
            shd = [len(set(gp) & keep) for gp in runs]
            fx = [fixed_recall(gp, fixed) for gp in runs]
            fs = [fixed_recall(gp, fixed_strict) for gp in runs]
            out.append(f"| {LABEL[ag]} | {i} | {len(runs)} | {frac(sum(sh), sum(n))} | "
                       f"{frac(sum(sh), sum(n) - sum(ne))} | {frac(sum(sh), len(rp) * len(runs))} | "
                       f"{frac(sum(shd), len(keep) * len(runs))} | {frac(sum(x for x, _ in fx), sum(y for _, y in fx))} | "
                       f"{frac(sum(x for x, _ in fs), sum(y for _, y in fs))} |")
    return out


def _lfl_block(data, its, src, ref_of, acc_v, fixed_file, tag, intro, more=False):
    """One like-for-like block. src: iteration -> the by_ref version whose run pairs are read (only these iterations);
    ref_of: iteration -> the reference they are scored against; acc_v: the ACCEPTED version; tag: heading suffix.
    more (the 1.7.1 block): also the strict fixed set and the overall table (iteration-7 additions)."""
    lfl = {}                       # iteration -> agent -> [(attempt, {pair: predicate})] of ok attempts with run pairs
    for i in its:
        if int(i) not in src:
            continue
        v = src[int(i)]
        for ag, k, e in entries(data[i]):
            rpairs = (e.get("by_ref", {}).get(v) or {}).get("run_pairs")
            if e.get("status", "ok") == "ok" and rpairs is not None:
                lfl.setdefault(int(i), {}).setdefault(ag, []).append((k, {(s, o): p for s, o, p in rpairs}))
    if not lfl:
        return []
    refp = {i: ref_predicates(ref_of(i)) for i in lfl}
    acc = accepted_for(ACCEPTED_FROM)[acc_v]
    fixed = read_fixed_heldout(os.path.join(HERE, fixed_file))
    frac = lambda a, b: f"{pct(a / b if b else None)} ({a}/{b})"
    out = list(intro)
    if 6 in lfl:
        rp = refp[6]
        out += ["", f"### Like-for-like{tag}: it6, rescored with accepted alternatives", "",
                "Predicate agreement on all shared checklist pairs, strict (as in the tables above) and with "
                f"`{ACCEPTED[acc_v]}` (the rule from iteration {ACCEPTED_FROM} on).", "",
                "| Agent | Attempt | Agreement, strict | Agreement, it6, rescored with accepted alternatives |",
                "|---|---|---|---|"]
        for ag in AGENTS:
            tot = [0, 0, 0]
            for k, gp in lfl[6].get(ag, []):
                sh = [x for x in gp if x in rp]
                strict = sum(1 for x in sh if agrees(rp, x, gp[x]))
                loose = sum(1 for x in sh if agrees(rp, x, gp[x], acc))
                tot = [tot[0] + strict, tot[1] + loose, tot[2] + len(sh)]
                out.append(f"| {LABEL[ag]} | {k} | {frac(strict, len(sh))} | {frac(loose, len(sh))} |")
            if ag in lfl[6]:
                out.append(f"| {LABEL[ag]} | all ok attempts | {frac(tot[0], tot[2])} | {frac(tot[1], tot[2])} |")
    cols = sorted(lfl)
    out += _fixed_table(lfl, cols, fixed, f"### Like-for-like{tag}: fixed never-exposed held-out recall",
                        f"Recall on the {len(fixed)} held-out pairs of `{fixed_file}` (neither list of record, "
                        "`exposure-1.6.0.tsv` or `exposure-1.7.0.tsv`, marks them as pair-exposed), the same pairs in "
                        "every iteration.")
    if more:
        strict = read_fixed_heldout(os.path.join(HERE, FIXED_HELDOUT_171_STRICT))
        out += _fixed_table(lfl, cols, strict, f"### Like-for-like{tag}: fixed never-exposed held-out recall, strict set",
                            f"Recall on the {len(strict)} held-out pairs of `{FIXED_HELDOUT_171_STRICT}`: the set above "
                            f"minus the pairs the strict list `{EXPOSURE_STRICT_FOR[7]}` marks as pair-exposed.")
        out += _overall_table(lfl, cols, refp, read_pair_list(os.path.join(HERE, ACCEPTED_EXTRAS[acc_v]), acc_v, False),
                              read_pair_list(os.path.join(HERE, DOUBTFUL[acc_v]), acc_v, True), fixed, strict, tag,
                              (ACCEPTED_EXTRAS[acc_v], DOUBTFUL[acc_v], fixed_file, FIXED_HELDOUT_171_STRICT))
    for a_, b_ in zip(cols, cols[1:]):
        if b_ != a_ + 1:
            continue
        rule = acc if b_ >= ACCEPTED_FROM else None
        out += ["", f"### Like-for-like{tag}: predicate agreement on common pairs, iterations {a_} and {b_}", "",
                "Common pairs: reference pairs the agent found in at least one ok attempt of each iteration. "
                "Agreement = same predicate / shared, summed over the attempts, on the common pairs only; "
                + ("both iterations with the accepted alternatives." if rule else "strict in both iterations."), "",
                f"| Agent | Common pairs | Agreement it{a_} | Agreement it{b_} |", "|---|---|---|---|"]
        for ag in AGENTS:
            if ag not in lfl[a_] or ag not in lfl[b_]:
                continue
            n, (sa, da), (sb, db) = common_agreement([gp for _, gp in lfl[a_][ag]], [gp for _, gp in lfl[b_][ag]],
                                                     refp[b_], rule)
            out.append(f"| {LABEL[ag]} | {n} | {frac(sa, da)} | {frac(sb, db)} |")
    return out


def probe_sections(data, keys):
    """A probe ("<N>-probe", owner rule): one attempt per listed agent, shown as a probe, never as iteration results."""
    out = []
    for key in keys:
        n, p = int(key.split("-")[0]), key.split("-")[2:]
        ran = {ag for ag, _, _ in entries(data[key])}   # the probe agents of this probe (pi-qwen-local from probe 4 on)
        out += ["", f"### Probe{' ' + p[0] if p else ''}, iteration {n} (not iteration results)", "",
                f"One attempt each of {', '.join(x for x in PROBE.get(n, []) if x in ran)} with the frozen iteration-{n} inputs: a check that "
                "the setup runs, not a result. Not in any mean, comparison or like-for-like table. "
                "Columns as in the overall table, for one run each (no pooling).", "",
                "| Agent | Status | Time | Reference | Pairs | Precision | Precision, accepted extras | Recall | "
                "Recall without doubtful rows | Agreement | Heldout recall without exposed | "
                "Heldout recall without exposed (strict) |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for ag, k, e in entries(data[key]):
            for v, b in sorted(e.get("by_ref", {}).items()):
                h = lambda x: (f"{pct(b[x]['recall'])} ({b[x]['n_shared']}/{b[x]['n_ref']})" if x in b else "–")
                out.append(f"| {LABEL[ag]} | {e.get('status', 'ok')} | {e['seconds'] // 60} min {e['seconds'] % 60:02d} s"
                           f" | {v} | {b['pairs']} | {pct(b['precision'])} | {pct(b.get('precision_accepted_extras'))} | "
                           f"{pct(b['recall'])} | {pct(b.get('recall_without_doubtful'))} | {pct(b['agreement'])} | "
                           f"{h('heldout_unexposed')} | {h('heldout_unexposed_strict')} |")
    return out


def set_requests(a):
    data = json.load(open(a.json))
    r = data[str(a.iteration)][entry_key(a.agent, a.attempt)]
    r["requests"] = requests(a.session)
    save(a.json, data)
    print(a.agent, a.iteration, r["requests"], file=sys.stderr)
    return 0


def pct(x):
    return "–" if x is None else f"{round(100 * x)} %"


def stat(vals, fmt):
    """mean ± sd (min–max); vals without None."""
    vals = [v for v in vals if v is not None]
    if not vals:
        return "–"
    sd = statistics.stdev(vals) if len(vals) > 1 else 0.0
    return f"{fmt(statistics.mean(vals))} ± {fmt(sd)} ({fmt(min(vals))}–{fmt(max(vals))})"


def pct_stat(vals):
    vals = [v for v in vals if v is not None]
    if not vals:
        return "–"
    sd = statistics.stdev(vals) if len(vals) > 1 else 0.0
    p = lambda x: f"{round(100 * x)}"
    return f"{p(statistics.mean(vals))} % ± {p(sd)} ({p(min(vals))}–{p(max(vals))} %)"


def logged(t):
    """True when the log had usage events (tokens() records it); older entries without the flag: any non-zero count."""
    if "logged" in t:
        return bool(t["logged"])
    return bool(t.get("input") or t.get("output"))


def attempt_sections(data, its):
    """Per model and iteration >= 4: one line per attempt, then mean ± sd (min–max) over the ok attempts."""
    out = []
    for i in (i for i in its if int(i) >= 4):
        ents = entries(data[i])
        refs = sorted({v for _, _, e in ents for v in e.get("by_ref", {})})
        for agent in AGENTS:
            rows = [(k, e) for ag, k, e in ents if ag == agent]
            if not rows:
                if not_run(agent, i) and any(ag == agent for j in its if j != i for ag, _, _ in entries(data[j])):
                    out += ["", f"### {LABEL[agent]}, iteration {i}, attempts", "", not_run(agent, i).capitalize() + "."]
                continue
            new = int(i) >= 6          # iteration 6 on: tokens "not logged" when the log has none, value_transformation length
            head = ["Attempt", "Status", "Time", "Tool calls", "Tokens in (cached) / out", "Cost"]
            if new:
                head.append("Mean value_transformation length (chars)")
            for v in refs:
                head += [f"Pairs ({v})", f"Precision ({v})", f"Recall ({v})", f"Agreement ({v})"]
            out += ["", f"### {LABEL[agent]}, iteration {i}, attempts", "",
                    "One line per attempt; the last line is mean ± sd (min–max) over the ok attempts. Precision is strict; "
                    "agreement counts accepted predicates from iteration 7 on. Pooled figures and accepted-extras precision: "
                    "\"Like-for-like (1.7.1): overall precision and recall\".", "",
                    "| " + " | ".join(head) + " |",
                    "|" + "---|" * len(head)]
            ok = []
            for k, e in rows:
                if e.get("status") == "missing":
                    out.append(f"| {k} | missing |" + " – |" * (len(head) - 2))
                    continue
                t = e["tokens"]
                has_cost = t.get("cost_usd") is not None if new else bool(t.get("cost_usd"))   # 1-5 render as before
                cost = f"${t['cost_usd']:.2f}" if has_cost else "n/a"
                tok = f"{t['input'] / 1e6:.2f}M ({t['cached_input'] / 1e6:.2f}M) / {t['output'] / 1e3:.1f}k"
                cells = [str(k), e.get("status", "ok"), f"{e['seconds'] // 60} min {e['seconds'] % 60:02d} s",
                         str(e["tool_calls"]), "not logged" if new and not logged(t) else tok, cost]
                if new:
                    vt = e.get("quality", {}).get("vt_mean_len")
                    cells.append("–" if vt is None else f"{vt:.1f}")
                for v in refs:
                    b = e.get("by_ref", {}).get(v)
                    cells += [str(b["pairs"]), pct(b["precision"]), pct(b["recall"]), pct(b["agreement"])] if b else ["–"] * 4
                out.append("| " + " | ".join(cells) + " |")
                if e.get("status", "ok") == "ok":
                    ok.append(e)
            if ok:
                tk = [e for e in ok if logged(e["tokens"])] if new else ok
                cells = ["mean ± sd (min–max), ok attempts", f"{len(ok)} ok",
                         stat([e["seconds"] / 60 for e in ok], lambda x: f"{x:.1f}") + " min",
                         stat([e["tool_calls"] for e in ok], lambda x: f"{x:.0f}"),
                         ("in " + stat([e["tokens"]["input"] / 1e6 for e in tk], lambda x: f"{x:.2f}") + "M / out "
                          + stat([e["tokens"]["output"] / 1e3 for e in tk], lambda x: f"{x:.1f}") + "k") if tk else "not logged",
                         stat([e["tokens"]["cost_usd"] for e in ok
                               if (e["tokens"].get("cost_usd") is not None if new else e["tokens"].get("cost_usd"))],
                              lambda x: f"${x:.2f}")]
                if new:
                    cells.append(stat([e.get("quality", {}).get("vt_mean_len") for e in ok], lambda x: f"{x:.1f}"))
                for v in refs:
                    bs = [e["by_ref"][v] for e in ok if v in e.get("by_ref", {})]
                    cells += [stat([b["pairs"] for b in bs], lambda x: f"{x:.1f}"),
                              pct_stat([b["precision"] for b in bs]), pct_stat([b["recall"] for b in bs]),
                              pct_stat([b["agreement"] for b in bs])]
                out.append("| " + " | ".join(cells) + " |")
            bad = [e.get("status", "ok") for _, e in rows if e.get("status", "ok") != "ok"]
            out += ["", f"Non-ok attempts: {len(bad)} of {len(rows)}"
                    + (" (" + ", ".join(f"{n} {s}" for s, n in sorted({(s, bad.count(s)) for s in bad})) + ")" if bad else "")
                    + ". The mean line leaves them out."]
    return out


def split_sections(data, its):
    """Recall and predicate agreement on the train and heldout pairs, per agent (and attempt) and reference."""
    out = []
    for i in its:
        ents = [(ag, k, e) for ag, k, e in entries(data[i]) if e.get("by_ref")]
        if not ents:
            continue
        unexp = any("heldout_unexposed" in b for _, _, e in ents for b in e["by_ref"].values())
        strict = any("heldout_unexposed_strict" in b for _, _, e in ents for b in e["by_ref"].values())
        out += ["", f"### Split, iteration {i}", "",
                "Recall = shared pairs / reference pairs of that half; agreement = same predicate / shared pairs. "
                "Pairs the run has but the reference has not count against precision only.", "",
                "| Agent | Attempt | Reference | Train recall | Train agreement | Heldout recall | Heldout agreement |"
                + (" Heldout recall without exposed | Heldout agreement without exposed |" if unexp else "")
                + (" Heldout recall without exposed (strict) | Heldout agreement without exposed (strict) |" if strict else ""),
                "|---|---|---|---|---|---|---|" + ("---|---|" if unexp else "") + ("---|---|" if strict else "")]
        for ag, k, e in ents:
            for v, b in sorted(e["by_ref"].items()):
                cells = []
                for h in ("train", "heldout") + (("heldout_unexposed",) if unexp else ()) + (
                        ("heldout_unexposed_strict",) if strict else ()):
                    if h not in b:
                        cells += ["–", "–"]
                        continue
                    x = b[h]
                    if "n_agree" in x:      # stored counts; archived JSON without them renders as it always did
                        same, den = x["n_same"], x["n_agree"]
                    else:
                        same = round(x["agreement"] * x["n_shared"]) if x["agreement"] is not None else 0
                        den = x["n_shared"]
                    cells += [f"{pct(x['recall'])} ({x['n_shared']}/{x['n_ref']})",
                              f"{pct(x['agreement'])} ({same}/{den})"]
                out.append(f"| {LABEL[ag]} | {k} | {v} | " + " | ".join(cells) + " |")
    return out


READING_GUIDE = [
    "# Benchmark tables", "",
    "Generated by `benchmark.py render` from `benchmark.json`; do not edit. The summary and the meaning of each figure",
    "are in `BENCHMARK.md`.", "",
    "How to read these tables:",
    "- A pair is one source property with one ERC000053 field (e.g. sex -> sex). Only match rows to checklist fields",
    "  count; no-match rows and the ENA core-field set do not; two rows for the same pair count once.",
    "- Precision (strict): run pairs that the reference also has / run pairs. Every other pair counts as wrong, even a",
    "  defensible one. Example: 42 pairs, 36 in the reference: 36/42 = 85.7 %.",
    "- Precision, accepted extras (iteration 7 on): the same, but run pairs listed in accepted-extras-1.7.1.tsv leave",
    "  the count (neither right nor wrong). Example: 3 of the 6 other pairs are listed: 36/39 = 92.3 %.",
    "- Recall: reference pairs the run found / reference pairs. Example: 39 of 52 = 75.0 %.",
    "- Recall without doubtful rows: the same without the 4 pairs of doubtful-1.7.1.tsv. Example: 39 of 48 = 81.3 %.",
    "- Agreement: shared pairs with the same predicate / shared pairs; from iteration 7 on, a predicate listed in",
    "  accepted-predicates-1.7.1.tsv also counts. Example: 33 of 36 = 91.7 %.",
    "- Fixed held-out: reference pairs found among the 15 of fixed-heldout-1.7.1.tsv (strict set: 4 pairs).",
    "- \"mean ± sd (min–max)\": over the ok attempts of one agent. \"Pooled\" or \"all ok attempts\": counts summed over the",
    "  attempts, then divided (e.g. 37 + 36 + 33 of 3 × 52 = 106/156 = 68 %).", ""]


def render(a):
    data = json.load(open(a.json))
    its = sorted((i for i in data if i.isdigit()), key=int)          # probes ("<N>-probe") are rendered apart
    legacy = [i for i in its if int(i) < 4]       # iterations 1-3: one attempt, quality against one reference
    out = list(READING_GUIDE)
    if legacy:
        for agent in AGENTS:
            if not any(agent in data[i] for i in legacy):
                continue
            out += [f"### {LABEL[agent]}", "",
                    "| Iteration | Time | Tool calls | Tokens in (cached) / out | Cost | Checklist pairs | Precision | Recall "
                    "| Predicate agreement | Core rows | Rulings exact | Base ≥ 0.90 | Narrow/exact on carriers | Home paths / risky commands |",
                    "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
            for i in legacy:
                r = data[i].get(agent)
                if not r:
                    continue
                q, t = r["quality"], r["tokens"]
                cost = f"${t['cost_usd']:.2f}" if t.get("cost_usd") else "n/a"
                out.append(
                    f"| {i} | {r['seconds'] // 60} min {r['seconds'] % 60:02d} s | {r['tool_calls']} | "
                    f"{t['input'] / 1e6:.2f}M ({t['cached_input'] / 1e6:.2f}M) / {t['output'] / 1e3:.1f}k | {cost} | "
                    f"{q['checklist']['run']} | {pct(q['checklist']['precision'])} | {pct(q['checklist']['recall'])} | "
                    f"{pct(q['checklist']['predicate_agreement'])} | {q['core']['run']} | {q['rulings_exact']}/5 | "
                    f"{q['rows_base_ge_090']} | {len(q['narrow_or_exact_on_carriers'])} | "
                    f"{len(r['outside_paths'])} / {len(r['risky'])} |")
            out.append("")
        out += ["### Token usage per model and iteration", "",
                "Input = all input tokens sent to the model; uncached + cached = input. Reasoning tokens are part of output "
                "(Claude Code: thinking tokens). Model requests: see the header of `benchmark.py`; n/a where the log is gone.",
                "", "| Agent | Iteration | Model requests | Tool calls | Input, uncached | Input, cached | Input, total | "
                "Output | of which reasoning | Cost |", "|---|---|---|---|---|---|---|---|---|---|"]
        for agent in AGENTS:
            for i in legacy:
                r = data[i].get(agent)
                if not r:
                    continue
                t = r["tokens"]
                n = r.get("requests")
                cost = f"${t['cost_usd']:.2f}" if t.get("cost_usd") else "n/a"
                out.append(f"| {LABEL[agent]} | {i} | {n if n else 'n/a'} | {r['tool_calls']} | "
                           f"{t['input'] - t['cached_input']:,} | {t['cached_input']:,} | {t['input']:,} | {t['output']:,} | "
                           f"{t['reasoning']:,} | {cost} |")
        out.append("")
        last = legacy[-1]
        q0 = next(r["quality"] for _, _, r in entries(data[last]))
        out += [f"### Iteration {last}, all agents", "",
                f"| Agent | Validator errors | Sources decided | ERC000053 fields decided | Checklist pairs (ref {q0['checklist']['ref']}) | In ref | "
                f"Same predicate | Not in ref | Core rows (ref {q0['core']['ref']}) |", "|---|---|---|---|---|---|---|---|---|"]
        for agent in AGENTS:
            r = data[last].get(agent)
            if not r:
                continue
            q = r["quality"]
            out.append(f"| {LABEL[agent]} | {q['validator_errors']} | {q['sources_decided']}/60 | {q['targets_decided']}/42 | "
                       f"{q['checklist']['run']} | {q['checklist']['both']} | {q['checklist']['same_predicate']} | "
                       f"{len(q['checklist']['only_run'])} | {q['core']['run']} |")
    out += attempt_sections(data, its)
    out += split_sections(data, its)
    out += like_for_like_sections(data, its)
    out += probe_sections(data, sorted((i for i in data if "-probe" in i),
                                       key=lambda i: (int(i.split("-")[0]), int((i.split("-")[2:] or [1])[0]))))
    md = "\n".join(out) + "\n"
    if a.out:
        open(a.out, "w", encoding="utf-8").write(md)
    else:
        sys.stdout.write(md)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("collect")
    c.add_argument("--iteration", type=int, required=True)
    c.add_argument("--runs", required=True)
    c.add_argument("--logs", required=True)
    c.add_argument("--meta", action="store_true")
    rs = sub.add_parser("rescore")
    rs.add_argument("--iteration", type=int, required=True)
    rs.add_argument("--runs", required=True)
    r = sub.add_parser("render")
    pa = sub.add_parser("pairs")
    pa.add_argument("--iteration", type=int, required=True)
    pa.add_argument("--attempt", type=int, default=1)
    pa.add_argument("--runs", required=True)
    pa.add_argument("--ref", required=True)
    for p in (c, rs):
        p.add_argument("--attempt", type=int, default=1)
        p.add_argument("--refs", help="comma-separated reference versions, e.g. 1.4.2,1.4.3")
        p.add_argument("--split", help="split.tsv (make_split.py), or V=FILE per reference")
        p.add_argument("--exposure", help="V=FILE per reference: pairs whose decision the brief or skill gives away")
        p.add_argument("--agents", help="comma-separated agents to collect or rescore (default: all); others stay as they are")
        p.add_argument("--probe", nargs="?", type=int, const=1, default=False, metavar="P",
                       help="a probe of the iteration (PROBE): one attempt, kept apart; P > 1 stores probe P apart")
    r.add_argument("--out")
    q = sub.add_parser("requests")
    q.add_argument("--iteration", type=int, required=True)
    q.add_argument("--agent", required=True, choices=AGENTS)
    q.add_argument("--session", required=True)
    q.add_argument("--attempt", type=int, default=1)
    for p in (c, rs, r, q, pa):
        p.add_argument("--json", default="skill-eval/blind-test/benchmark.json")
    a = ap.parse_args(argv)
    return {"collect": collect, "rescore": rescore, "render": render, "requests": set_requests, "pairs": add_pairs}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
