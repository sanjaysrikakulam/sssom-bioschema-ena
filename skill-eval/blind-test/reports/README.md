# skill-eval/blind-test/reports/

## What this folder is
One report per run, in folders `iteration-1` to `iteration-3`, named after the agent: `sonnet.md`, `codex.md`,
`pi-deepseek.md`, `pi-qwen.md`. They compare each run with this project's mapping set 1.4.2 (the reference, an AI
draft, not a gold standard). They are **generated** from `../runs/` by `compare_blind.py`; do not edit them.

## What's inside (each report)
| Section | What it is | How to read it |
|---|---|---|
| Files and validation | The run's files, row counts, and the result of the SSSOM validator. | "0 errors" only means the file format is correct, not that the mapping is right. |
| Coverage | How many source properties and target fields have at least one row. | Compare with 60 and 42 (all of them; the reference covers all). |
| Positive rows | A table of mappings per predicate (for example `skos:exactMatch`), reference against the run, then a table of pairs: in both, and with the same predicate. A pair is one source property with one target field. | A predicate says how two terms relate. "same predicate" divided by "in both" is the agreement. One attempt per model, so a row or two is noise. |
| Same pair, different predicate | Pairs both sides map, but with a different relation. | One table row per pair: the reference's predicate, base score and disposition, then the run's. |
| Only in the reference / Only in `<agent>` | Pairs that one side maps and the other does not. | A pair only in the reference means the run left it unmapped. A difference does not always mean the run is wrong. |
| Owner decisions applied | Checks of rules from the brief: the 0.75 weighting, no row below 0.5, no-match rows, every row has a transformation and a comment. | Counts; "all correct" or 0 is what you want. |

## Start here
1. Open `iteration-3/` (the final round) and one agent's report.
2. Read the pair table under "Positive rows" first.
3. See `../BENCHMARK.md` for all agents together.

## See also
[runs/](../runs/README.md), [diffs/](../diffs/README.md), [BENCHMARK.md](../BENCHMARK.md), [adjudication.md](../adjudication.md)
