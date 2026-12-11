# skill-eval/

## What this folder is
Tests of the skill `sssom-crosswalk-mapping` (the instructions and scripts in `.claude/skills/` that a coding agent
follows to build a mapping). The question: does an agent that has only the skill produce a good mapping?

## What's inside
| Folder | What it is | How to read it |
|---|---|---|
| `blind-test/` | The main benchmark. Up to four agents each rebuild the ERC000053 mapping blind (iteration 7: Codex + gpt-6.2-sol, Claude Code + Sonnet 5.5 and pi + DeepSeek v4.1 flash, plus the author model Claude Code + Opus 5.5 in its own row; Codex + gpt-6.2-astra added later with the same inputs) (from the skill and a brief, without seeing ours), in rounds called "iterations"; the skill changed between them. Each result is compared with one of this project's mapping sets (which one per iteration: `BENCHMARK.md`). A reference set is a yardstick, not a gold standard. | Start with `BENCHMARK.md`. Iterations 1–7 ran; the iteration-7 results (skill 7.0) and the pass-bar outcome were reported to the project on 2026-12-10. |
| `sssom-crosswalk-mapping-workspace/` | An earlier, smaller test: 10 BioSchemas properties mapped to a different checklist (ERC000011), once with the skill and once without. | History of one early test, not a result about the current skill. |
| `grading/` | The script that graded that earlier test. | Not used for the blind benchmark. |

## The early with/without test

One test task, run in Claude Code with claude-opus-5-5: 10 BioSchemas properties mapped to the ENA
default checklist ERC000011, once with the skill and once without it. Eleven automatic checks covered SSSOM
validity, honest provenance, explicit no-match rows, no overclaimed `exactMatch`, stated conditions, a coverage
report, a provisional review record and valid workbook answers.

| Run | Checks passed | Time | Tokens |
|---|---|---|---|
| With the skill | 11 of 11 | about 457 s | about 111k |
| Without the skill | 7 of 11 | about 419 s | about 102k |

- One task and one run each, with checks written by the skill's author: a smoke test, not a benchmark.
- The skill changed after this run (review fixes, then the strictness levels of protocol 1.4), and this test was not
  repeated; the blind benchmark was.
- The "no overclaimed `exactMatch`" check encodes strictness level 3 (the strictest predicate rules; see
  [docs/glossary.md](../docs/glossary.md#5-terms), "Strictness level"), the skill's default when nobody can be asked;
  it would not hold at level 2.
- Outputs and grades: `sssom-crosswalk-mapping-workspace/iteration-1/review.html` (a static page; open it in a
  browser).

## Start here
1. `blind-test/BENCHMARK.md`, section "Results (A): iteration 7 against reference 1.7.1".
2. `blind-test/final-mappings/`: one iteration-7 mapping file per model, for curation.
3. The earlier test last, only for the history.

## See also
[blind-test/README.md](blind-test/README.md), [grading/README.md](grading/README.md), [sssom-crosswalk-mapping-workspace/README.md](sssom-crosswalk-mapping-workspace/README.md), [project README](../README.md)
