# skill-eval/blind-test/judge-trial/

A trial of the transfer judge (`../judge_run.sh`, see `../fixtures/README.md`) before it was used on iteration 5.

| File | What it is |
|---|---|
| `judge-codex-it4a1.tsv` | The judge's output for `../runs/iteration-4/attempt-1/codex` (the old skill), run on 2026-12-09: 966 lines, 0 unscorable. |

All 24 disagreements and every 5th value agreement were checked by hand. One judge rule was added afterwards: pooled
values compare order-free. The trial covered 23 records × 42 fields; the fixtures have changed
since (now 24 records, 1,008 lines in `../fixtures/erc000053/expected.tsv`), so this file is not comparable line by
line with the iteration-5 judge output.
