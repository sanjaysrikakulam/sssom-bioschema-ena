# skill-eval/blind-test/

A benchmark of the skill: four coding agents (Claude Code with Sonnet, Codex, and pi with two open models) each built the whole crosswalk
"blind", from the skill, the raw sources and a one-page brief. Each result is compared with this project's mapping. Read `BENCHMARK.md` first; it has the summary, the limits and the open items.

- `BRIEF.md`: the task given to every agent.
- `BENCHMARK.md`, `benchmark_tables.md`, `benchmark.json`: results and tables. Rebuilt by `benchmark.py`.
- `adjudication.md`: our judgement of each difference from the reference.
- `run_blind.sh`, `archive_run.sh`: start a run, and archive it (the steps are in `BENCHMARK.md`).
- `audit_logs.py`, `compare_blind.py`, `diff_runs.py`, `test_benchmark.py`: checking and comparison scripts and their test.
- `skill-review-01-*`: prompt, report and triage of a review of the skill after round 1.
- `runs/`, `reports/`, `diffs/`: archived runs, one report per run, row-level differences.

See also: [runs/](runs/README.md), [reports/](reports/README.md), [diffs/](diffs/README.md), [../README.md](../README.md)
