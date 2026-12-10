#!/usr/bin/env python3
"""Pick one final SSSOM file per agent from a blind-test iteration and copy it into final-mappings/.

Rule: among the agent's ok attempts, take the attempt with the median recall against the reference. With an odd
number of ok attempts, every attempt whose recall equals the median recall is a candidate; with an even number, the
two middle attempts are. Among the candidates, the higher strict precision wins; then the lower attempt number.
The numbers are read from benchmark.json (by_ref[<ref>]: "recall", "precision"); nothing is recomputed here.

Run from the repository root:
  python3 -I skill-eval/blind-test/pick_final_mappings.py --iteration 7 --ref 1.7.1 [--dry-run] [--force]
  options: --json PATH (default skill-eval/blind-test/benchmark.json), --runs DIR (default
  skill-eval/blind-test/runs/iteration-<N>), --out DIR (default skill-eval/blind-test/final-mappings),
  --agents a,b (default: every agent in that iteration).

Per agent it copies the run's checklist file to <out>/<agent>.sssom.tsv and, if the run built one, the core-field
file (a *.sssom.tsv with "core" in its name) to <out>/<agent>.core.sssom.tsv. It writes <out>/SELECTION.tsv with
the attempt chosen, the figures it was chosen on, the source path and the sha256 of each copy. Run files are data:
they are copied, never executed. Exit status: 0 ok, 1 error (a found error stops before anything is copied).
Tested 2026-12-10 on iteration 6 (--ref 1.7.0, into /tmp), probe 3 (--dry-run) and iteration 7 (--ref 1.7.1, into /tmp:
the same attempts and byte-identical files as final-mappings/); tie and even-count cases by hand.
"""
import argparse
import glob
import hashlib
import json
import os
import shutil
import sys

B = os.path.join("skill-eval", "blind-test")


def attempts(data, iteration, ref):
    """{agent: [(attempt, recall, precision, extras_precision, ok_count)]} for the ok attempts of one iteration."""
    if iteration not in data:
        raise SystemExit(f"pick: no iteration {iteration!r} in benchmark.json (keys: {', '.join(data)})")
    out = {}
    for key, e in data[iteration].items():
        agent = key.split("@")[0]
        if e.get("status", "ok") != "ok":
            continue
        r = e.get("by_ref", {}).get(ref)
        if not r or r.get("recall") is None or r.get("precision") is None:
            raise SystemExit(f"pick: {key} has no recall/precision against {ref}; score it first (benchmark.py)")
        out.setdefault(agent, []).append((int(e.get("attempt", 1)), r["recall"], r["precision"],
                                          r.get("precision_accepted_extras")))
    return out


def pick(rows):
    """The chosen (attempt, recall, precision, extras) from one agent's ok attempts (see the module docstring)."""
    s = sorted(rows, key=lambda t: t[1])
    n = len(s)
    if n % 2:
        med = s[n // 2][1]
        cand = [t for t in s if t[1] == med]
    else:
        cand = s[n // 2 - 1: n // 2 + 1]
    return sorted(cand, key=lambda t: (-t[2], t[0]))[0]


def run_files(run_dir):
    """(checklist file, core file or None) of one archived run; error unless exactly one checklist file."""
    files = sorted(p for p in glob.glob(os.path.join(run_dir, "**", "*.sssom.tsv"), recursive=True)
                   if "/versions/" not in p)
    core = [p for p in files if "core" in os.path.basename(p).lower()]
    main = [p for p in files if p not in core]
    if len(main) != 1 or len(core) > 1:
        raise SystemExit(f"pick: {run_dir}: expected 1 checklist and at most 1 core *.sssom.tsv, found "
                         f"{len(main)} and {len(core)}; choose by hand")
    return main[0], (core[0] if core else None)


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--iteration", required=True, help="benchmark.json key, e.g. 7")
    ap.add_argument("--ref", required=True, help="reference version the figures are read against, e.g. 1.7.1")
    ap.add_argument("--json", default=os.path.join(B, "benchmark.json"))
    ap.add_argument("--runs", default=None, help="default: skill-eval/blind-test/runs/iteration-<N>")
    ap.add_argument("--out", default=os.path.join(B, "final-mappings"))
    ap.add_argument("--agents", default=None, help="comma-separated; default: all agents of the iteration")
    ap.add_argument("--dry-run", action="store_true", help="print the choice, copy nothing")
    ap.add_argument("--force", action="store_true", help="overwrite existing copies in --out")
    a = ap.parse_args(argv)
    runs = a.runs or os.path.join(B, "runs", f"iteration-{a.iteration}")
    with open(a.json) as f:
        data = json.load(f)
    per = attempts(data, a.iteration, a.ref)
    names = a.agents.split(",") if a.agents else list(per)
    missing = [n for n in names if n not in per]
    if missing:
        raise SystemExit(f"pick: no ok attempt for {', '.join(missing)} in iteration {a.iteration}")

    plan = []
    for agent in names:
        att, rec, prec, ext = pick(per[agent])
        src = os.path.join(runs, f"attempt-{att}", agent)
        if not os.path.isdir(src):
            src = os.path.join(runs, agent)            # iterations without attempt folders
        main_f, core_f = run_files(src)
        plan.append((agent, att, len(per[agent]), rec, prec, ext, main_f, core_f))

    head = ["agent", "attempt", "ok_attempts", "recall", "precision_strict", "precision_accepted_extras",
            "source", "file", "sha256"]
    lines = ["\t".join(head)]
    copies = []
    for agent, att, n, rec, prec, ext, main_f, core_f in plan:
        for src, dst in [(main_f, f"{agent}.sssom.tsv")] + ([(core_f, f"{agent}.core.sssom.tsv")] if core_f else []):
            copies.append((src, os.path.join(a.out, dst)))
            lines.append("\t".join([agent, str(att), str(n), f"{rec:.3f}", f"{prec:.3f}",
                                    "" if ext is None else f"{ext:.3f}", src, dst, sha(src)]))
    print("\n".join(lines))
    if a.dry_run:
        return 0
    clash = [d for _, d in copies if os.path.exists(d)]
    if clash and not a.force:
        raise SystemExit(f"pick: {', '.join(clash)} exist; use --force to overwrite")
    os.makedirs(a.out, exist_ok=True)
    for src, dst in copies:
        shutil.copyfile(src, dst)
    with open(os.path.join(a.out, "SELECTION.tsv"), "w") as f:
        f.write(f"# iteration {a.iteration}, figures against reference {a.ref} from {a.json}; "
                "rule: median recall, then higher strict precision, then lower attempt\n")
        f.write("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
