# skill-eval/blind-test/reports/

## What this folder is
One report per blind run, comparing the run with a reference mapping set (a draft, not a gold standard).
Generated from `../runs/` by `compare_blind.py`; do not edit them.

| Folder | Runs | Reference |
|---|---|---|
| `iteration-1/` to `iteration-3/` | one per agent: `sonnet.md`, `codex.md`, `pi-deepseek.md`, `pi-qwen.md` | 1.4.2 |
| `iteration-4/attempt-1/` to `attempt-3/` | the same four names per attempt | 1.4.3 (`--ref 1.4.3`) |
| `iteration-5/attempt-1/` to `attempt-3/` | the same four names per attempt | 1.6.1 (`--ref 1.6.1`) |
| `iteration-6/attempt-1/` to `attempt-3/` | the same four names plus `opus.md` | 1.7.0 (`--ref 1.7.0`) |
| `iteration-7/attempt-1/` to `attempt-3/` | `sonnet.md`, `codex.md`, `pi-deepseek.md`, `opus.md` (Qwen not run); `codex-astra.md`, added later with the same inputs | 1.7.1 (`--ref 1.7.1`) |
| `iteration-7/model-evidence-codex-astra.tsv` | The model of each Codex + gpt-6.2-astra attempt, read from Codex's session file | – |
| `iteration-7-probe/`, `-probe-2/`, `-probe-3/` | `sonnet.md`, `pi-deepseek.md`, `pi-qwen.md`: probes, not iteration results | 1.7.1 (`--ref 1.7.1`) |
| `generalisation/` | `checklist-field-counts.tsv` (the ENA checklists and their field counts, 2026-12-10), `summary-ERC000011.md`, `summary-ERC000056.md` (made by `generalisation_summary.py`) | none (no reference exists) |

Iteration 4 is also scored against 1.6.1 in `../benchmark_tables.md`; use those numbers to compare it with
iteration 5.

## What's inside (each report)
| Section | What it is | How to read it |
|---|---|---|
| Files and validation | The run's files, row counts and the SSSOM validator result. | "0 errors" means the format is right, not the mapping. |
| Coverage | How many source properties and target fields have at least one row. | Compare with 60 and 42 (all of them). |
| Positive rows | Mappings per predicate (for example `skos:exactMatch`), reference against run, then the pairs: in both, and with the same predicate. A pair is one source property with one target field. | "Same predicate" divided by "in both" is the predicate agreement. |
| Same pair, different predicate | Pairs both sides map, with a different relation. | Per pair: the reference's predicate, base score and disposition, then the run's. |
| Only in the reference / only in the run | Pairs one side maps and the other does not. | Only in the reference: the run left it unmapped. A difference is not always an error of the run. |
| Owner decisions applied | Checks of rules from the brief: the ×0.75 weighting, no row below 0.5, no-match rows, every row has a transformation and a comment. | "All correct" or 0 is what you want. |

## Start here
1. Open `iteration-3/` and one agent's report; read the pair table under "Positive rows" first.
2. See `../BENCHMARK.md` for all agents together.

## See also
[runs/](../runs/README.md), [diffs/](../diffs/README.md), [BENCHMARK.md](../BENCHMARK.md), [adjudication.md](../adjudication.md)
