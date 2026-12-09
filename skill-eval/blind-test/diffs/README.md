# skill-eval/blind-test/diffs/

## What this folder is
Row-by-row differences between runs, made by `diff_runs.py`. Only the latest round (`iteration-3`) is here. Only
the decision columns are compared (predicate, base confidence, confidence, disposition, combination), because
agents word the long comments differently. Generated; do not edit.

## What's inside (folder `iteration-3/`, files by pattern, one per agent)
| File | What it is | How to read it / what to expect |
|---|---|---|
| `<agent>_vs_reference.checklist.diff.md` | That agent's run against this project's mapping set 1.4.2 (the reference), checklist set only. | Read the counts at the top ("Changed rows, Added rows, Removed rows"), then each changed row with old (reference) and new (agent) value. |
| `<agent>_it2_vs_it3.checklist.diff.md` | The same agent, round 2 against round 3. | Shows what the agent changed after the skill was improved. |

`<agent>` is `sonnet`, `codex`, `pi-deepseek` or `pi-qwen`. "Added" means the run has the pair and the reference does not; "removed" the reverse.
The reference is an AI draft, not verified truth, so a difference does not always mean the run is wrong.

## Start here
1. Open one `_vs_reference` file and read the counts.
2. Look at a few changed rows.
3. See `../adjudication.md` for our judgement of the main differences.

## See also
[reports/](../reports/README.md), [BENCHMARK.md](../BENCHMARK.md), [adjudication.md](../adjudication.md)
