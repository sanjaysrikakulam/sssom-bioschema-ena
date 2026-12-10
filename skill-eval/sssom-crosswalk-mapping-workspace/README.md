# skill-eval/sssom-crosswalk-mapping-workspace/

## What this folder is
The workspace of the first, small test of the skill: map 10 BioSchemas properties to a different ENA checklist
(ERC000011), once **with** the skill and once **without** it, to see if the skill helps. It is a historical record
of one early test, with one run per setup, not a result about the current skill.

## What's inside
| Entry | What it is | How to read it / what to expect |
|---|---|---|
| `evals/evals.json` | The test definition: the prompt given to the agent and what to check. | Text (JSON). Read the `prompt` field. |
| `inputs/` | The source files for the test (the BioSchemas page, the BioSample and Sample JSON-LD files, the ENA ERC000011 XML, the workbook, the narrative guide) and `SHA256SUMS`, the fingerprints that prove they are unchanged. | Data: read as text, never run. |
| `iteration-1/` | The one round of the test. | See below. |
| `iteration-1/benchmark.md`, `benchmark.json` | Summary of the test: pass rate, time and tokens, with the skill and without it. | Open `benchmark.md`. It rests on one run per setup. |
| `iteration-1/review.html` | A page to browse the runs. | Open in a browser. |
| `iteration-1/eval-1-bioschemas-to-erc000011/` | The runs: `with_skill/run-1/` and `without_skill/run-1/`, plus `eval_metadata.json`. | Inside a run folder: `outputs/` (what the agent produced, with a `NOTES.md`; the with-skill run uses the skill's folders, the other run its own file names), `grading.json` (each check, passed or not, with evidence) and `timing.json`. Do not edit. |

## Start here
1. Read `iteration-1/benchmark.md`.
2. Open `grading.json` of each run to see which checks passed.
3. The grading rules are in `../grading/grade_eval1.py`.

## See also
[grading/](../grading/README.md), [blind-test/BENCHMARK.md](../blind-test/BENCHMARK.md), [skill-eval/](../README.md)
