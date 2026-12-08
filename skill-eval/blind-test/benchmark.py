#!/usr/bin/env python3
"""Benchmark the blind runs: cost and quality per agent and iteration, against the reference set 1.4.2.

Quality comes from the archived outputs (runs/iteration-N/<agent>/), cost from the agent logs (not archived; they
are large). The logs are read once and the numbers kept in benchmark.json, so the tables can be re-rendered
without them.

CLI (from the repository root):
  benchmark.py collect --iteration N --runs DIR --logs DIR [--meta] [--json skill-eval/blind-test/benchmark.json]
  benchmark.py render  [--json …] [--out skill-eval/blind-test/benchmark_tables.md]
  benchmark.py requests --iteration N --agent A --session FILE   (backfill the model-request count from a Claude Code
                                                                   or Codex session file, for iterations whose logs are gone)
Model requests: one per call to the model. pi: `turn_end` events; Claude Code: distinct assistant message ids;
Codex: `token_count` events in its session file (~/.codex/sessions, found by the log's thread id; the exec log
itself has only one turn per prompt).
--meta: timings come from <logs>/<agent>.meta (run_blind.sh); otherwise from the log files' times
(birth time of <agent>.jsonl, created at launch, to its last write).
"""
import argparse, glob, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_logs as A  # noqa: E402
import compare_blind as C  # noqa: E402

AGENTS = ["sonnet", "codex", "pi-qwen", "pi-deepseek"]
LABEL = {"sonnet": "Claude Code + Sonnet", "codex": "Codex + gpt-6.2-sol", "pi-qwen": "pi + Qwen 3.8 27B",
         "pi-deepseek": "pi + DeepSeek v4.1 flash"}
RULINGS = [("sex", "sex"), ("environmentalSystem", "habitat"), ("collector", "collected by"),
           ("dateCollected", "collection date"), ("collectionMethod", "sample collection method")]


def tokens(log):
    t = {"input": 0, "cached_input": 0, "output": 0, "reasoning": 0, "cost_usd": None}
    for line in open(log, encoding="utf-8"):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") == "message_end" and e.get("message", {}).get("role") == "assistant":   # pi
            u = e["message"].get("usage") or {}
            t["input"] += u.get("input", 0) + u.get("cacheRead", 0)
            t["cached_input"] += u.get("cacheRead", 0)
            t["output"] += u.get("output", 0)
            t["reasoning"] += u.get("reasoning", 0)
        elif e.get("type") == "turn.completed":                                                  # codex
            u = e.get("usage") or {}
            t["input"] += u.get("input_tokens", 0)
            t["cached_input"] += u.get("cached_input_tokens", 0)
            t["output"] += u.get("output_tokens", 0)
            t["reasoning"] += u.get("reasoning_output_tokens", 0)
        elif e.get("type") == "result":                                                          # claude
            u = e.get("usage") or {}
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
    q["rows_base_ge_090"] = sum(1 for r in gp.values() if (C.f(r.get("base_confidence")) or 0) >= 0.9)
    q["narrow_or_exact_on_carriers"] = sorted(
        f"{s} → {o} ({gp[(s, o)]['predicate_id']})" for s, o in gp
        if s in ("identifier", "alternateIdentifier", "sameAs", "isRelatedTo", "hasPart", "isPartOf")
        and gp[(s, o)]["predicate_id"] in ("skos:narrowMatch", "skos:exactMatch"))
    return q


def collect(a):
    data = json.load(open(a.json)) if os.path.exists(a.json) else {}
    it = data.setdefault(str(a.iteration), {})
    for agent in AGENTS:
        run = os.path.join(a.runs, agent)
        log = os.path.join(a.logs, agent + ".jsonl")
        if not os.path.isdir(run) or not os.path.exists(log):
            continue
        secs, rc = timing(a.logs, agent, a.meta)
        calls, outside, risks = audit(log)
        src = codex_session(log) if agent == "codex" else log
        it[agent] = {"seconds": secs, "exit": rc, "tool_calls": calls, "outside_paths": outside, "risky": risks,
                     "requests": requests(src) if src else None, "tokens": tokens(log), "quality": quality(run)}
        print(agent, "done", file=sys.stderr)
    json.dump(data, open(a.json, "w"), indent=1, ensure_ascii=False)


def set_requests(a):
    data = json.load(open(a.json))
    r = data[str(a.iteration)][a.agent]
    r["requests"] = requests(a.session)
    json.dump(data, open(a.json, "w"), indent=1, ensure_ascii=False)
    print(a.agent, a.iteration, r["requests"], file=sys.stderr)


def pct(x):
    return "–" if x is None else f"{round(100 * x)} %"


def render(a):
    data = json.load(open(a.json))
    its = sorted(data, key=int)
    out = []
    for agent in AGENTS:
        out += [f"### {LABEL[agent]}", "",
                "| Iteration | Time | Tool calls | Tokens in (cached) / out | Cost | Checklist pairs | Precision | Recall "
                "| Predicate agreement | Core rows | Rulings exact | Base ≥ 0.90 | Narrow/exact on carriers | Home paths / risky commands |",
                "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for i in its:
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
        for i in its:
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
    last = its[-1]
    out += [f"### Iteration {last}, all agents", "",
            "| Agent | Validator errors | Sources decided | ERC000053 fields decided | Checklist pairs (ref 35) | In ref | "
            "Same predicate | Not in ref | Core rows (ref 10) |", "|---|---|---|---|---|---|---|---|---|"]
    for agent in AGENTS:
        r = data[last].get(agent)
        if not r:
            continue
        q = r["quality"]
        out.append(f"| {LABEL[agent]} | {q['validator_errors']} | {q['sources_decided']}/60 | {q['targets_decided']}/42 | "
                   f"{q['checklist']['run']} | {q['checklist']['both']} | {q['checklist']['same_predicate']} | "
                   f"{len(q['checklist']['only_run'])} | {q['core']['run']} |")
    md = "\n".join(out) + "\n"
    if a.out:
        open(a.out, "w", encoding="utf-8").write(md)
    else:
        sys.stdout.write(md)


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("collect")
    c.add_argument("--iteration", type=int, required=True)
    c.add_argument("--runs", required=True)
    c.add_argument("--logs", required=True)
    c.add_argument("--meta", action="store_true")
    r = sub.add_parser("render")
    for p in (c, r):
        p.add_argument("--json", default="skill-eval/blind-test/benchmark.json")
    r.add_argument("--out")
    q = sub.add_parser("requests")
    q.add_argument("--iteration", type=int, required=True)
    q.add_argument("--agent", required=True, choices=AGENTS)
    q.add_argument("--session", required=True)
    q.add_argument("--json", default="skill-eval/blind-test/benchmark.json")
    a = ap.parse_args(argv)
    {"collect": collect, "render": render, "requests": set_requests}[a.cmd](a)


if __name__ == "__main__":
    main()
