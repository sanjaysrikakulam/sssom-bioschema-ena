# skill-eval/blind-test/diffs/

## What this folder is
Row-by-row differences made by `diff_runs.py`, for iteration 3 only (iterations 4–7 have none). Only the
decision columns are compared (predicate, base confidence, confidence, disposition, combination), because agents
word comments differently. Generated; do not edit.

## What's inside (`iteration-3/`, one file of each kind per agent)
| File | What it is | How to read it |
|---|---|---|
| `<agent>_vs_reference.checklist.diff.md` | That agent's iteration-3 run against this project's set 1.4.2 (the reference), checklist set only. | Read the counts at the top (changed, added, removed rows), then each changed row with the reference (old) and run (new) value. |
| `<agent>_it2_vs_it3.checklist.diff.md` | The same agent, iteration 2 against iteration 3. | What the agent changed after the skill was improved. |

`<agent>` is `sonnet`, `codex`, `pi-deepseek` or `pi-qwen`. "Added" means the run has the row and the reference
does not; "removed" the reverse. The reference is an unreviewed draft, so a difference does not always mean the run is wrong.

## Start here
1. Open one `_vs_reference` file and read the counts.
2. Look at a few changed rows; `../adjudication.md` judges the main ones.

## See also
[reports/](../reports/README.md), [BENCHMARK.md](../BENCHMARK.md), [adjudication.md](../adjudication.md)
