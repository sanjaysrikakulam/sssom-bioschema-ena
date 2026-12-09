# skill-eval/blind-test/runs/

## What this folder is
The archived output of the blind runs: one folder per round (`iteration-1`, `iteration-2`, `iteration-3`), and in
each, one folder per agent (`sonnet`, `codex`, `pi-deepseek`, `pi-qwen`). These are archives of what each agent
wrote. **Do not edit them**: the reports and diffs are generated from them. One attempt per agent and round exists, and the skill changed between rounds, so rounds are not repeats of one test.

## What's inside (in each agent folder)
Agents chose their own file names, so names differ. Look for these by pattern:
| File | What it is | How to read it / what to expect |
|---|---|---|
| `*.sssom.tsv` | The mapping the agent built. | Open in a spreadsheet (lines starting with `#` are header metadata). One row per mapping, as in `../../../mapping/`. Some runs have a second file for the extra "core" fields. |
| `curation*.tsv` | The agent's curation table: its decisions, from which the `.sssom.tsv` was built. | Look at `subject_id`, `predicate_id`, `object_id`, `comment`. |
| `coverage_report*.md` | The agent's own report on what it covered. | Text. The agent's own claim, not checked. |
| `NOTES.md` | The agent's notes on what it did and what is left open. | Read for a quick view of its result. Its numbers are the agent's own. |
| `final-message.md` | The agent's last message (only some Codex runs). | Text. |

## Start here
1. Open `iteration-3/sonnet/NOTES.md`.
2. Open its `.sssom.tsv` in a spreadsheet.
3. Read the matching report in `../reports/iteration-3/sonnet.md` to see how it compares with the reference.

## See also
[reports/](../reports/README.md), [BENCHMARK.md](../BENCHMARK.md)
