# skill-eval/blind-test/runs/

## What this folder is
The archived output of the blind runs: what each agent wrote, copied after the run. **Do not edit them**: the
reports, diffs and scores are generated from them. The skill changed between iterations, so iterations are not
repeats of one test (see the iteration table in `../BENCHMARK.md`).

| Folder | Layout |
|---|---|
| `iteration-1/` to `iteration-3/` | One folder per agent (`sonnet`, `codex`, `pi-deepseek`, `pi-qwen`); one attempt each. |
| `iteration-4/` to `iteration-7/` | `attempt-1/` to `attempt-3/`, each with one folder per agent (from iteration 6 also `opus`; iteration 7 without `pi-qwen`, and with `codex-astra`, added later with the same inputs). |
| `iteration-5/FROZEN.tsv` | sha256 of every input iteration 5 ran with (scripts, brief, skill files). |
| `iteration-5/BRIEF.md` | The brief iteration 5 ran with (its sha256 is the `BRIEF.md` line of `FROZEN.tsv`). |
| `iteration-6/FROZEN.tsv` | sha256 of every input iteration 6 ran with. |
| `iteration-6/BRIEF.md` | The brief iteration 6 ran with (its sha256 is the `BRIEF.md` line of `FROZEN.tsv`). |
| `iteration-7/FROZEN.tsv` | sha256 of the inputs prepared for iteration 7: skill, brief, manifest, reference 1.7.1, split, both exposure lists, both fixed sets, accepted predicates and extras, doubtful rows; the skill line is version 7.0, the one all 12 runs used; a comment line records the 3 `codex-astra` runs added later with the same inputs hash. |
| `iteration-7-probe/`, `-probe-2/`, `-probe-3/` | The three probes before iteration 7: one attempt each of sonnet, pi-deepseek and pi-qwen with the inputs of `iteration-7/FROZEN.tsv`, one folder per agent. A probe, not iteration results; judged by the probe rule in `../BENCHMARK.md`. |
| `generalisation-ERC000011/`, `generalisation-ERC000056/` | The generalisation test (`../GENERALISATION.md`): `BRIEF.md` (the brief with the accession changed), `FROZEN.tsv`, and one folder per agent (`sonnet`, `codex`, `codex-astra`, `pi-deepseek`, `opus-high`). One attempt each. |
| `iteration-5/judge/` | Transfer-judge output: `judge-<agent>-<attempt>.tsv`, one line per test record and field (see `../fixtures/README.md`). |

## What's inside (in each agent folder)
Agents chose their own file names. Look for these by pattern:

| File | What it is | How to read it |
|---|---|---|
| `*.sssom.tsv` | The mapping the agent built. | Open in a spreadsheet; lines starting with `#` are the header. Some runs have a second file for the ENA core fields. |
| `curation*.tsv` | The agent's decisions, from which the `.sssom.tsv` was built. | Look at `subject_id`, `predicate_id`, `object_id`, `comment`. |
| `coverage_report*.md` | The agent's own report on what it covered. | The agent's claim, not checked. |
| `NOTES.md` | The agent's notes: what it did and what is open. | Its numbers are the agent's own. |
| `final-message.md` | The agent's last message (Codex runs only). | Text. |
| `RUN.meta` | Iterations 4–7 and the probes: `status` (ok, failed, timeout) and `inputs_sha256`, the hash of the frozen inputs. | All runs of one iteration have the same hash. |

## Start here
1. Open `iteration-3/sonnet/NOTES.md`, then its `.sssom.tsv`.
2. Read `../reports/iteration-3/sonnet.md` to see how it compares with the reference.

## See also
[reports/](../reports/README.md), [BENCHMARK.md](../BENCHMARK.md), [fixtures/](../fixtures/README.md)
