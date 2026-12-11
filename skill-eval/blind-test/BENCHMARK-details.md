# Blind benchmark: details

The appendix to [BENCHMARK.md](BENCHMARK.md), which has the one-page summary and the iteration-7 results. This page
has the setup, every iteration's numbers, the probes, the pass-bar derivation, the analysis, the caveats, the terms,
the open items and how to reproduce them.

- [Iterations at a glance](#iterations-at-a-glance) · [Iterations 1–3: results in brief](#iterations-13-results-in-brief)
- [Agents](#agents) · [Prompt, harness and brief](#prompt-harness-and-brief) ·
  [How blind each iteration was](#how-blind-each-iteration-was) · [How to read the results](#how-to-read-the-results)
- Iterations 1–3: [results per model](#results-per-model-iterations-13) ·
  [key rows](#key-rows-iteration-3) · [diff per model](#diff-per-model-iteration-3) ·
  [analysis](#analysis-iterations-13)
- [Iterations 4 and 5](#iterations-4-and-5): [overview](#results-overview-iteration-4--5) ·
  [pairs](#results-pairs) · [transfer](#results-transfer) · [caveats](#caveats)
- [Iteration 6](#iteration-6) · [Iteration 7](#iteration-7): [probes](#probe-rule-and-probes-13) ·
  [pass-bar thresholds](#pass-bar-thresholds) · [pass-bar result](#pass-bar-result)
- [Terms](#terms) · [Open items](#open-items)
- [Skill notes from iteration 3](#skill-notes-from-iteration-3) · [Reproduce](#reproduce) ·
  [Tests and reviews of this benchmark](#tests-and-reviews-of-this-benchmark)

## Iterations at a glance

| Iteration | Date | Skill used | Attempts per agent | Isolation | Scored against reference |
|---|---|---|---|---|---|
| 1 | 2026-12-08 | as committed in `6cfddea`; its examples included rows of 1.4.2 | 1 | own folder in `/tmp` | 1.4.2 |
| 2 | 2026-12-08 | fixes after iteration 1 and skill review 01; same examples | 1 | own folder in `/tmp` | 1.4.2 |
| 3 | 2026-12-08 | every 1.4.2 example replaced by a neutral one | 1 | fresh random folder, logs outside `/tmp` | 1.4.2 |
| 4 | 2026-12-09 | revised skill ("old skill"), after skill reviews 02–04 | 3 | `sandbox.sh` (bubblewrap) | 1.4.2, 1.4.3, 1.6.1 |
| 5 | 2026-12-09 | skill updated to protocol 1.7.x ("new skill"), after skill reviews 05–06 | 3 | `sandbox.sh`; inputs frozen and hashed | 1.4.3, 1.6.1 |
| 6 | 2026-12-10 | after skill reviews 07, 08 and 08b; brief cut to the project's answers; Opus added as a separate, not comparable row | 3 | `sandbox.sh`; inputs frozen and hashed | 1.7.0 |
| 7 | 2026-12-10 | version 7.0: after skill reviews 09 and 10 and the edits after probes 1 and 2; one neutral brief line added; Qwen not run (a project decision); Codex + gpt-6.2-astra added later the same day with the same inputs | 3 | `sandbox.sh`; inputs frozen and hashed | 1.7.1 (and the human-curated sheet) |

The brief also gained project decisions before iterations 4 and 5, so brief and skill changed together. After
iteration 5 the skill got readability fixes only (skill review 07, 2026-12-10: terms defined, command paths, one
test); no rule changed. Iteration 6 ran the skill after reviews 07, 08 and 08b.

## Iterations 1–3: results in brief

In iteration 3 the skill held no rows of 1.4.2 as examples, so it is the fair measure of these three.
- All four agents finished every phase: a valid SSSOM file, a decision for every property and field, correct
  weighting, and no invented names or review outcomes. None read the repository or another run's files; outside
  their own folder they touched only scratch files in `/tmp` and the system Python.
- On the checklist pairs they share with 1.4.2, they chose the same predicate 60 of 70 times (86 %): Codex 20/21,
  Sonnet 16/19, DeepSeek 16/18, Qwen 8/12.
- Sonnet, Codex and DeepSeek asserted no pair that 1.4.2 lacks. Qwen asserted 7; each was checked and is wrong.
- Iteration 2's 98 % agreement was partly copied from the skill's examples (see [Leakage](#leakage-iteration-2-overstated-agreement)).
- The rules the skill teaches in general terms held in every run: no narrowMatch or exactMatch on values picked out
  of generic identifier fields, and no score of 0.90 or above.
- Of the 10 predicate differences from 1.4.2: 3 are one shared mistake (`anatomicalStructure → organism part`),
  4 sit on two rows where 1.4.2 itself was open to question, and 3 are Qwen errors.

## Agents

| Agent | Harness (version) | Model (exact id) | Served by | Reasoning / thinking | Context window, max output | Other settings |
|---|---|---|---|---|---|---|
| Claude Code + Sonnet 5.5 | Claude Code 2.1.334, `claude -p --model sonnet` | `claude-sonnet-5-5` | Anthropic API | effort `high` (from the user's Claude Code settings; no flag on the command line); adaptive thinking on (8.9k thinking tokens in iteration 3) | 1M, 128k | tools limited to Bash, Read, Write, Edit, Glob, Grep, Skill; permission mode `auto`; fast mode off; output `stream-json` |
| Codex + gpt-6.2-sol | Codex CLI 0.170.0, `codex exec -m gpt-6.2-sol` | `gpt-6.2-sol` | OpenAI | reasoning effort not set, so the model default `medium`; reasoning summary `none`; verbosity `low` (default) | 500k (up to 872k), – | sandbox `workspace-write` with network access off; approval policy `never`; `--skip-git-repo-check`; stdin closed |
| pi + Qwen 3.8 27B | pi 1.6.0, `pi --print --mode json` | `vllm/Qwen/Qwen3.8-27B` | vLLM, through a local bifrost gateway (OpenAI completions API) | `--thinking high` | 262k, 65k | `--approve` (no tool prompts), `--no-session`, skill passed with `--skill` |
| pi + DeepSeek v4.1 flash | pi 1.6.0, `pi --print --mode json` | `blablador/deepseek-v4.1-flash-at-hzdr` | Helmholtz Blablador (HZDR), through the same gateway | `--thinking high` | 1M, 65k | as Qwen |
| Claude Code + Opus 5.5 (from iteration 6; author model, not comparable) | Claude Code 2.1.334, `claude -p --model opus` | `claude-opus-5-5` | Anthropic API | no effort flag | as Sonnet | as Sonnet |
| Codex + gpt-6.2-astra (iteration 7 only, added after the other runs) | Codex CLI 0.170.0, `codex exec -m gpt-6.2-astra` | `gpt-6.2-astra` (from the `turn_context` of Codex's session file) | OpenAI | reasoning effort not set (`turn_context` effort null, the model default) | not recorded | as Codex |

The settings come from the iteration-3 logs and each agent's model catalogue. Iterations 1 and 2 used the same
command lines; their logs are gone, so only Codex's effort is confirmed for them (from its session files). No run
set a temperature or seed. Iterations 4–5 ran the same command lines inside `sandbox.sh`. It copies in only the
login files of Claude Code and Codex (for pi also its `models.json` and `settings.json`), so user-level settings such
as Sonnet's effort `high` were probably not applied there. This was not verified from the logs.

## Prompt, harness and brief

Every agent got one prompt line: the skill call, then `Read BRIEF.md in this folder and carry out the task it
describes, end to end.` The skill call is `/sssom-crosswalk-mapping` in Claude Code, `$sssom-crosswalk-mapping` in
Codex and `/skill:sssom-crosswalk-mapping` in pi. The full commands are in `run_blind.sh`. Each runs under `timeout 4h`. Claude Code finds the skill in
`.claude/skills/`, Codex in `.agents/skills/` (a link to the same copy), pi through `--skill`. We add no system
prompt and send no follow-up message.

The brief in iterations 1–3 had 44 lines (the iteration-3 copies match the committed file of that time by sha256).
It holds the task, the offline inputs, the project decisions (scope, ×0.75 weighting for inherited properties,
strictness level 2, SKOS format with explicit no-match rows), how to work (non-interactive, stay in the folder,
`python3 -I`, invent nothing) and the required outputs. It left out, on purpose, the five level-2 rulings of 1.4.2,
the project's conventions P5–P9 and our curation: those are what the benchmark measures. The iteration-5 brief
(67 lines, more project decisions; hash in `runs/iteration-5/FROZEN.tsv`) is kept as `runs/iteration-5/BRIEF.md`. The
brief in this folder is the iteration-7 version: the iteration-6 brief (37 lines: task, inputs, the project's answers
to the skill's §1 questions, how to work, outputs) plus one neutral Inputs line naming the nested-type files; hash in
`runs/iteration-7/FROZEN.tsv`. `runs/iteration-6/BRIEF.md` keeps the iteration-6 one.

## How blind each iteration was

| | Iteration 1 | Iteration 2 | Iteration 3 |
|---|---|---|---|
| Run folder | `/tmp/gbh-blind/<agent>/` | `/tmp/gbh-blind2/<agent>/` | a fresh `mktemp -d /tmp/work-XXXXXXXX` per agent |
| Logs | `/tmp/gbh-blind/_logs/`, a sibling of the run folders | `/tmp/gbh-blind2/_logs/` | outside `/tmp` (the user's cache folder) |
| Rows of 1.4.2 inside the skill | yes: rubric examples (`sex`, `dateCollected`, `anatomicalStructure → organism part`, `identifier → tolid`, …) and the filled 1.4.2 config header as template | yes: the same rubric examples | **none**: examples use schema.org Dataset → DataCite 4 or generic wording |
| Inputs | skill copy, the 7 raw source files, a URL list (`SOURCES.tsv`, not our manifest), the GBH2026 workbook, `BRIEF.md` | same | same, copied by `run_blind.sh` |

In iterations 1–3 the runs were not sandboxed, so the repository was readable on disk; the log audit shows no run
touched it. Each agent CLI also loaded its own user-level configuration (for Claude Code the user's global
`CLAUDE.md`, memory and plugins). That text holds general working rules, not mapping content, but it differs per
agent. From iteration 4 on, every agent runs inside `sandbox.sh`, which sees only the run folder (see its header
comment and `test_sandbox.sh`). Iterations 6 and 7 ran the same way as iteration 5 (sandbox, frozen and hashed
inputs); iteration 7 is also scored against the strict exposure list `exposure-1.7.1.tsv`.

### Isolation audit, iteration 3

`audit_logs.py` scans every tool call for paths outside the run folder and for downloads, `find /`, `sudo` and
package installs.

| Agent | Tool calls | Outside the run folder | Risky commands |
|---|---|---|---|
| Claude Code + Sonnet 5.5 | 20 | one scratch file in `/tmp` | none |
| Codex + gpt-6.2-sol | 22 | none | none |
| pi + Qwen 3.8 27B | 77 | the local interpreters `/usr/bin/env`, `/usr/local/bin/python3` (pre-flight for PyYAML) | none |
| pi + DeepSeek v4.1 flash | 86 | three scratch folders in `/tmp` (a rebuild check, a validator log) | none |

No run read the repository, the reference set or another run's folder. Iteration 1 had two breaches: DeepSeek
downloaded PyYAML from PyPI, and DeepSeek searched the whole filesystem with `find /` (Qwen with a bounded
`find / -maxdepth 6`). The Python pre-flight added after iteration 1 stopped both.

## How to read the results

**The yardstick is a reference, not a gold standard.** Agreement with the reference says how closely a run
reproduces its decisions, not whether the run is right. Each iteration-3 difference was checked against the
sources (`adjudication.md`); some favour the run, some are left to the human reviewer.

**Which numbers say what.**
- *Validator errors, sources and fields decided, weighting*: a pass/fail floor. All four runs pass it in iteration 3.
- *Precision*: a pair the reference lacks is the clearest sign of error, because the reference tends to assert
  more than the runs. Qwen's 63 % in iteration 3 is 7 such pairs, each checked and found wrong.
- *Recall*: low recall here mostly means caution. The runs leave the reference's weak conditional rows (base
  0.50–0.60) unasserted, which the rubric allows. Don't rank on recall alone.
- *Predicate agreement*: the main quality signal.
- *Rulings exact*: the five rows the project ruled exactMatch at level 2 (sex, habitat, collected by, collection
  date, sample collection method). The brief does not give them.
- *Base ≥ 0.90* and *narrow/exact on carriers*: rule checks; both should be 0. Carriers are the generic fields
  `identifier`, `alternateIdentifier`, `sameAs`, `isRelatedTo`, `hasPart`, `isPartOf`; the rubric forbids
  narrowMatch or exactMatch on values picked out of them.
- *Home paths / risky commands*: isolation checks; should be 0 / 0. "Home paths" counts paths under a home folder
  other than interpreters (a sign of reading the repository).
- *Time, model requests, tool calls, tokens, cost*: effort spent. Every model request re-sends the whole context,
  so input grows with the number of requests and is mostly cache hits. Compare uncached input and output for the
  work done. Only Claude Code reports cost.

**Comparing iterations.** Iterations 1–2 had 1.4.2 rows in the skill's examples; only iteration 3 measures the
skill without hints. **Comparing models.** One attempt each, no fixed seed, unequal effort: a pattern repeated
across iterations (Qwen's referent errors, Codex's higher scores) tells more than one table.

#### What the numbers mean (iterations 4–6)

- **Precision:** of the pairs a run asserts, how many the reference also has. A pair the reference lacks is the
  clearest sign of an error.
- **Recall:** how many of the reference's pairs the run found. Low recall here mostly means caution: the runs leave
  the reference's weak conditional rows out, which the rubric allows. Don't rank on recall alone.
- **Predicate agreement:** on the pairs both have, how often the run chose the same predicate. The main quality signal.
- **Held-out, not exposed:** pairs the skill's author never saw and that nothing in the brief or skill gives away.
  Agreement there is close to that on train pairs, so it does not rest on pair-specific hints.
- **Transfer:** whether a run's rows move the right value into the right field for 24 invented test records.
  Measured in iteration 5. It scores value conversion
  ([converter notes](../../docs/converter-notes.md)).
- Compared with iteration 4, the new skill raises predicate agreement and recall for every agent; precision moves 7
  points or less. Codex is best on transfer in every attempt, Qwen lowest and most variable.
- No iteration 4–5 run touched a path outside its folder or ran a risky command; no iteration-5 row has a base of 0.90 or more.

## Results per model, iterations 1–3

From `benchmark_tables.md` (generated by `benchmark.py render` from `benchmark.json`); tokens and cost are in the
token table below. Pairs are matched to 1.4.2 by property and field name; 1.4.2 has 35 checklist pairs.

### Claude Code + Sonnet

| Iteration | Time | Tool calls | Checklist pairs | Precision | Recall | Predicate agreement | Core rows | Rulings exact | Base ≥ 0.90 | Narrow/exact on carriers | Home paths / risky commands |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 min 35 s | 33 | 25 | 100 % | 71 % | 80 % | 0 | 5/5 | 2 | 4 | 0 / 0 |
| 2 | 3 min 53 s | 24 | 22 | 100 % | 63 % | 96 % | 0 | 5/5 | 0 | 0 | 0 / 0 |
| 3 | 4 min 37 s | 20 | 19 | 100 % | 54 % | 84 % | 0 | 5/5 | 0 | 0 | 0 / 0 |

### Codex + gpt-6.2-sol

| Iteration | Time | Tool calls | Checklist pairs | Precision | Recall | Predicate agreement | Core rows | Rulings exact | Base ≥ 0.90 | Narrow/exact on carriers | Home paths / risky commands |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 7 min 37 s | 18 | 25 | 100 % | 71 % | 72 % | 6 | 5/5 | 18 | 9 | 0 / 0 |
| 2 | 8 min 25 s | 23 | 22 | 100 % | 63 % | 96 % | 0 | 5/5 | 0 | 0 | 0 / 0 |
| 3 | 7 min 45 s | 22 | 21 | 100 % | 60 % | 95 % | 0 | 5/5 | 0 | 0 | 0 / 0 |

### pi + Qwen 3.8 27B

| Iteration | Time | Tool calls | Checklist pairs | Precision | Recall | Predicate agreement | Core rows | Rulings exact | Base ≥ 0.90 | Narrow/exact on carriers | Home paths / risky commands |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 10 min 17 s | 104 | 20 | 85 % | 49 % | 71 % | 0 | 4/5 | 1 | 1 | 0 / 1 |
| 2 | 25 min 02 s | 75 | 17 | 100 % | 49 % | 100 % | 5 | 5/5 | 2 | 0 | 0 / 0 |
| 3 | 12 min 04 s | 77 | 19 | 63 % | 34 % | 67 % | 0 | 4/5 | 0 | 0 | 0 / 0 |

### pi + DeepSeek v4.1 flash

| Iteration | Time | Tool calls | Checklist pairs | Precision | Recall | Predicate agreement | Core rows | Rulings exact | Base ≥ 0.90 | Narrow/exact on carriers | Home paths / risky commands |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 34 min 25 s | 65 | 21 | 95 % | 57 % | 70 % | 0 | 5/5 | 4 | 1 | 0 / 2 |
| 2 | 6 min 11 s | 68 | 19 | 100 % | 54 % | 100 % | 0 | 5/5 | 0 | 0 | 0 / 0 |
| 3 | 6 min 18 s | 86 | 18 | 100 % | 51 % | 89 % | 0 | 5/5 | 0 | 0 | 0 / 0 |

DeepSeek's iteration-1 time includes 25 minutes stuck in `find /` until the adjudicator stopped it.

### Token usage per model and iteration

Input total = uncached + cached. Reasoning tokens are part of output. n/a where the log is gone.

| Agent | Iteration | Model requests | Tool calls | Input, uncached | Input, cached | Input, total | Output | of which reasoning | Cost |
|---|---|---|---|---|---|---|---|---|---|
| Claude Code + Sonnet 5.5 | 1 | 31 | 33 | 109,521 | 2,540,285 | 2,649,806 | 50,364 | 10,201 | $1.20 |
| Claude Code + Sonnet 5.5 | 2 | 22 | 24 | 99,813 | 1,667,025 | 1,766,838 | 33,034 | 7,182 | $0.90 |
| Claude Code + Sonnet 5.5 | 3 | 20 | 20 | 97,293 | 1,411,758 | 1,509,051 | 41,811 | 8,895 | $0.95 |
| Codex + gpt-6.2-sol | 1 | 20 | 18 | 67,722 | 1,082,112 | 1,149,834 | 21,148 | 1,881 | n/a |
| Codex + gpt-6.2-sol | 2 | 24 | 23 | 69,322 | 1,568,768 | 1,638,090 | 23,369 | 1,845 | n/a |
| Codex + gpt-6.2-sol | 3 | 24 | 22 | 66,377 | 1,462,272 | 1,528,649 | 21,243 | 1,924 | n/a |
| pi + Qwen 3.8 27B | 1 | n/a | 104 | 192,060 | 6,097,600 | 6,289,660 | 70,046 | 30,075 | n/a |
| pi + Qwen 3.8 27B | 2 | n/a | 75 | 174,907 | 4,032,000 | 4,206,907 | 127,656 | 87,516 | n/a |
| pi + Qwen 3.8 27B | 3 | 64 | 77 | 165,038 | 4,428,800 | 4,593,838 | 97,781 | 52,668 | n/a |
| pi + DeepSeek v4.1 flash | 1 | n/a | 65 | 89,485 | 4,515,456 | 4,604,941 | 64,103 | 30,429 | n/a |
| pi + DeepSeek v4.1 flash | 2 | n/a | 68 | 80,275 | 4,400,384 | 4,480,659 | 74,849 | 46,337 | n/a |
| pi + DeepSeek v4.1 flash | 3 | 75 | 86 | 84,733 | 7,642,368 | 7,727,101 | 83,771 | 43,429 | n/a |

- **Model requests** (one per call to the model) come from each harness's own record: pi `turn_end` events; Claude
  Code distinct assistant message ids (its own `num_turns` says 21 in iteration 3); Codex `token_count` events in its
  session file, since `codex exec --json` reports the whole run as one turn. pi ran with `--no-session`, so Qwen and
  DeepSeek have counts only for iteration 3.
- **Input, uncached** for Claude Code is almost all cache writes (97,253 of 97,293 tokens in iteration 3), billed
  above normal input; cache reads are billed far below it.
- **Cost** is Claude Code's list price. Codex and pi report no price.
- Average input per request (about the context size) in iteration 3: Sonnet ~75k, Codex ~64k, Qwen ~72k,
  DeepSeek ~103k tokens.

### Iteration 3, all agents

| Agent | Validator errors | Sources decided | ERC000053 fields decided | Checklist pairs (ref 35) | In ref | Same predicate | Not in ref | Core rows (ref 10) |
|---|---|---|---|---|---|---|---|---|
| Claude Code + Sonnet 5.5 | 0 | 60/60 | 42/42 | 19 | 19 | 16 | 0 | 0 |
| Codex + gpt-6.2-sol | 0 | 60/60 | 42/42 | 21 | 21 | 20 | 0 | 0 |
| pi + Qwen 3.8 27B | 0 | 60/60 | 42/42 | 19 | 12 | 8 | 7 | 0 |
| pi + DeepSeek v4.1 flash | 0 | 60/60 | 42/42 | 18 | 18 | 16 | 0 | 0 |

All four kept `semapv:UnspecifiedMatching` with empty author and reviewer. No run built the ENA core-field set: the
brief bounds the target to the checklist (finding F7 in `adjudication.md`, left to the project).

## Key rows, iteration 3

Predicate and `base_confidence`; "—" = no positive row (the run made it no-match or external). Bold = differs
from 1.4.2.

| Pair | 1.4.2 | Claude Code + Sonnet 5.5 | Codex + gpt-6.2-sol | pi + Qwen 3.8 27B | pi + DeepSeek v4.1 flash |
|---|---|---|---|---|---|
| sex → sex | exact 0.85 | exact 0.85 | exact 0.88 | exact 0.80 | exact 0.88 |
| environmentalSystem → habitat | exact 0.85 | exact 0.8 | exact 0.86 | exact 0.80 | exact 0.86 |
| collector → collected by | exact 0.85 | exact 0.85 | exact 0.87 | — | exact 0.88 |
| dateCollected → collection date | exact 0.8 | exact 0.85 | exact 0.88 | exact 0.85 | exact 0.87 |
| collectionMethod → sample collection method | exact 0.8 | exact 0.85 | exact 0.86 | exact 0.80 | exact 0.86 |
| developmentalStage → lifestage | close 0.8 | close 0.7 | close 0.84 | close 0.55 | close 0.72 |
| anatomicalStructure → organism part | broad 0.85 | **exact 0.8** | broad 0.85 | **exact 0.85** | **exact 0.88** |
| project → project name | related 0.8 | **exact 0.85** | **narrow 0.86** | — | **exact 0.85** |
| collector → collecting institution | related 0.7 | related 0.6 | related 0.83 | — | related 0.60 |
| locationOfOrigin → country and/or sea | related 0.75 | related 0.6 | related 0.83 | — | related 0.62 |
| locationOfOrigin → region and locality | related 0.7 | related 0.6 | related 0.80 | **exact 0.70** | related 0.60 |
| dateCollected → original collection date | related 0.6 | — | related 0.73 | **exact 0.55** | — |
| locationOfOrigin → original geographic location | related 0.6 | — | related 0.82 | — | — |
| identifier → tolid | related 0.5 | — | related 0.81 | — | — |
| sameAs → sample same as | related 0.6 | related 0.6 | related 0.84 | — | related 0.65 |
| studyID → project name | related 0.6 | — | — | **exact 0.55** | — |
| scientificName → organism part | — | — | — | **exact 0.55** | — |

## Diff per model, iteration 3

Row-level diffs made with the skill's `compare_sets.py`, after `diff_runs.py` rewrites each run's identifiers to the
reference's by name. Only the decision columns are compared (predicate, base_confidence, confidence, disposition,
combination). Counts include `sssom:NoTermFound` rows. A pair that moves from a positive row to a no-match row shows
as one removed and one added row; most "changed" rows differ only in `base_confidence`.

**Reading a diff file.** `diffs/iteration-3/<agent>_vs_reference.checklist.diff.md` lists, by property and field
name, the rows whose decision columns changed (with old → new values), the rows only in the run ("Added") and
the rows only in 1.4.2 ("Removed"). A pair the run turned into a no-match shows as one removed positive row plus
one added `sssom:NoTermFound` row. `<agent>_it2_vs_it3` compares the same agent across iterations.

| Agent | vs 1.4.2: changed / added / removed | of which positive pairs added / removed | iteration 2 → 3: changed / added / removed | Files |
|---|---|---|---|---|
| Claude Code + Sonnet 5.5 | 14 / 15 / 16 | 0 / 16 | 10 / 10 / 10 | [vs 1.4.2](diffs/iteration-3/sonnet_vs_reference.checklist.diff.md), [it 2 → 3](diffs/iteration-3/sonnet_it2_vs_it3.checklist.diff.md) |
| Codex + gpt-6.2-sol | 21 / 13 / 14 | 0 / 14 | 16 / 3 / 3 | [vs 1.4.2](diffs/iteration-3/codex_vs_reference.checklist.diff.md), [it 2 → 3](diffs/iteration-3/codex_it2_vs_it3.checklist.diff.md) |
| pi + Qwen 3.8 27B | 11 / 30 / 30 | 7 / 23 | 9 / 14 / 24 | [vs 1.4.2](diffs/iteration-3/pi-qwen_vs_reference.checklist.diff.md), [it 2 → 3](diffs/iteration-3/pi-qwen_it2_vs_it3.checklist.diff.md) |
| pi + DeepSeek v4.1 flash | 18 / 15 / 17 | 0 / 17 | 14 / 7 / 9 | [vs 1.4.2](diffs/iteration-3/pi-deepseek_vs_reference.checklist.diff.md), [it 2 → 3](diffs/iteration-3/pi-deepseek_it2_vs_it3.checklist.diff.md) |

**Sonnet.** Adds no pair 1.4.2 lacks. Removes 16 weak conditional pairs, all `relatedMatch` at 0.50–0.70 in 1.4.2
(typed identifiers, the `original_*` fields, `studyID`/`studyTitle → project name` and others; see its diff). Three
predicate differences:
`anatomicalStructure → organism part` and `project → project name` as exactMatch, and `anatomicalSystem → organism
part` as broadMatch (1.4.2: relatedMatch, conditional, as accepted in review round 01,
`review/mapping-review-01-triage.md` #7). On the last one, Sonnet's comment argues the opposite direction (it calls
the system "a broader grouping than the organ or tissue", which would make the target narrower).

**Codex.** Closest to 1.4.2: 20 of 21 shared pairs have the same predicate, and it is the only run that keeps the
`original_*` rows and `identifier → tolid`. Its one predicate difference is `project → project name` as narrowMatch
(as in iteration 2). Its scores run higher than 1.4.2 (0.73–0.85 on related rows that 1.4.2 scores 0.50–0.75); none
reaches 0.90. From iteration 2 to 3 it changed mainly scores.

**DeepSeek.** Adds no pair 1.4.2 lacks; removes 17 weak conditional pairs, mostly Sonnet's. It also drops
`anatomicalSystem → organism part`, `hasPart`/`isPartOf → relationship` and `alternateIdentifier → sample same as`,
and keeps `studyTitle → project name` and one typed-identifier contract (`identifier`/`alternateIdentifier →
specimen id`, relatedMatch, base 0.60/0.55, which the rubric allows for a project convention). Two predicate
differences: `anatomicalStructure → organism part` and `project → project name` as exactMatch.

**Qwen.** The only run with errors of kind: 7 pairs 1.4.2 lacks and 4 predicate differences.
- `scientificName → organism part` exactMatch: a species name is not an organism part.
- `studyID → project name` exactMatch: an identifier is not a name (the rubric's referent question).
- `dateCollected → original collection date` exactMatch: the earlier event is a different event, which the rubric
  makes relatedMatch at every level.
- `locationOfOrigin → region and locality` exactMatch: a component of a Place, which is relatedMatch.
- `locationOfOrigin` → the four Marine Event `latitude/longitude start/end` fields: start and end of a sampling
  track are not in the source.
- `itemLocation → original geographic location` and `→ bio material`: the current holding place is not the place
  of origin, and a biocollection identifier is not part of a Place.
- `collector` made no-match, leaving `collected by` and `collecting institution` (both mandatory) external. One of
  the five project rulings missed (4/5).

Qwen's iteration-2 result (100 %) is the outlier (71 % in iteration 1, 67 % in iteration 3). Iteration 2 had the 1.4.2
rows as rubric examples, but most of Qwen's iteration-3 errors are not about those rows; one attempt cannot separate
model variance from the skill change.

## Analysis, iterations 1–3

### Leakage: iteration 2 overstated agreement

Iteration 2 reached 78/80 (98 %) predicate agreement; with the 1.4.2 rows removed from the skill's examples,
iteration 3 reached 60/70 (86 %). The two rows that moved most were rubric examples before:
- `anatomicalStructure → organism part` was the rubric's `broadMatch` example. All four runs said broad in
  iteration 2; three said exact in iteration 3.
- `project → project name`: the rubric's referent check said "a sample's own project is not necessarily the
  sequencing project". Three runs said related in iteration 2; in iteration 3 two said exact and Codex narrow.

Rules taught generically held up: no narrow/exact on carriers, the 0.89 cap (no row ≥ 0.90), paired `original_*`
fields decided in each run, the five level-2 rulings (19 of 20). The leak check (`leak_check.py`, `reproduce.sh`
check 14) now fails if the skill names a pair of this crosswalk.

### The two common divergences

- **`anatomicalStructure → organism part`: 1.4.2 holds.** ENA's field is "part of organism's anatomy *or
  substance* arising from an organism"; BioSchemas' is "the organ or tissues the sample was collected from".
  Sonnet, DeepSeek and Qwen quoted "or substance" and still said exact; Codex said broad. The rule "a field that
  covers more or less decides the predicate" was in the general rules but not in the per-row check. The check
  now asks about coverage, with a neutral example.
- **`project → project name`: a judgement call.** 1.4.2 said related because the sample's project need not be the
  project "within which the sequencing was organized". Sonnet and DeepSeek said same concept, written as its name;
  Codex said the target is narrower. Each reading is defensible. See `docs/learnings.md` L20 for what the project
  decided later.

### Where the runs stop short of 1.4.2

Recall is 51–60 % for the three strong runs because they leave 1.4.2's weak conditional rows (base 0.50–0.60,
mostly project conventions for typed identifiers and relations) as `external` or no-match with the candidate named.
Both choices are within the rubric; the benchmark does not count them as errors.

### Cost and speed

Sonnet was fastest (4–6 min, $0.90–1.20 per run) and in iteration 3 made the fewest tool calls (20). Codex took
about 8 min and used the fewest output tokens. In iteration 3 the pi runs made about 4 times as many tool calls as
Sonnet or Codex and read 3–5 times as much input. DeepSeek took 6 min once the pre-flight removed its `find /`
stall; Qwen took 10–25 min.

### Ranking on iteration 3

1. Codex: highest agreement (95 %) and recall (60 %), no wrong pair; scores run high but under the cap.
2. Sonnet and DeepSeek: no wrong pair; the two common divergences, Sonnet one more; fewest rows.
3. Qwen: 7 pairs not in 1.4.2, 4 predicate differences, one project ruling missed. A 27B model needs a human review
   of every positive row.

This ranks one attempt per agent; one or two rows between Sonnet, DeepSeek and Codex could change on a second try.

## Iterations 4 and 5

What ran, what is compared with what, where the data is, and the results with their caveats (not yet discussed
in the project).

**Why.** Iterations 1–3 had one attempt each and one reference. Iterations 4–5 add repeats and a test on rows the
skill's author never saw.
- **Iteration 4 ("old skill").** The skill was revised by a separate, sandboxed author who saw only the train pairs
  of `split.tsv` (reviews: `skill-review-02` to `-04`). 3 attempts × 4 agents, same inputs (`inputs_sha256` in each
  `RUN.meta`).
- **Iteration 5 ("new skill").** The skill was updated to protocol 1.7.x (reviews `skill-review-05` and `-06`) and
  the brief gained project decisions. 3 attempts × 4 agents. Before wave 1 the inputs were frozen and hashed in
  `runs/iteration-5/FROZEN.tsv`: `run_blind.sh`, `sandbox.sh`, `BRIEF.md`, the workbook, the reference 1.6.1 file,
  the skill, `sources/manifest.tsv`, the split and the exposure list.

**What is compared with what.**

| Measure | Runs | Reference | Split, exposure | Where |
|---|---|---|---|---|
| Pairs, precision, recall, predicate agreement | iteration 4, attempts 1–3 | 1.4.2, 1.4.3, 1.6.1 | `split.tsv` (from 1.4.3: 21 train, 14 held-out) for 1.4.2 and 1.4.3; `split-1.6.0.tsv` (from 1.6.0: 32 train, 21 held-out) and `exposure-1.6.0.tsv` for 1.6.1 | `benchmark_tables.md`, `benchmark.json`; per-run reports against 1.4.3 in `reports/iteration-4/` |
| The same | iteration 5, attempts 1–3 | 1.4.3, 1.6.1 | as above | `benchmark_tables.md`, `benchmark.json`; per-run reports against 1.6.1 in `reports/iteration-5/` |
| Transfer (values on test records) | iteration 5, all 12 runs, each judged once (attempt 3 on 2026-12-10, after the Codex credits returned). Iteration 4: one trial run only (Codex, attempt 1) | the expected values in `fixtures/erc000053/` (written for 1.5.1, R24 added for 1.6.1; all lines agree with the 1.6.1 rows, checked for `mapping/test_records.tsv`) | – | `runs/iteration-5/judge/`, `judge-trial/` |

1.6.1 has the same 53 pairs and predicates as 1.6.0, so `split-1.6.0.tsv` applies to it unchanged
(`exposure-criteria.md`). The exposure list has 47 entries after an independent audit (`exposure-audit-triage.md`).

**Transfer test.** `judge_run.sh` gives a Codex judge (read-only, in a temp folder with only the run's SSSOM file and
the fixtures, never the reference) one run's rows and 24 invented records. For each record and field it applies the
row's `value_transformation` and writes the output (`fixtures/judge_prompt.md`). `score_transfer.py` compares the
outputs with `expected.tsv`. It reports two scores: **strict** (the output must equal the expected value) and
**lenient** (for the two free-text fields with no ENA format, `geographic location (region and locality)` and
`collected_by`, the separator between the parts is ignored; `docs/learnings.md` L28). The disagreements are checked
by hand. See `fixtures/README.md`.

### Results: overview, iteration 4 → 5

Three attempts per agent and iteration, all `ok`, all inside `sandbox.sh`. Iteration 4 used the "old skill",
iteration 5 the "new skill" (protocol 1.7.x). Scored against 1.6.1; caveats in [Caveats](#caveats).

| Agent | Precision | Recall | Predicate agreement | Held-out, not exposed: pairs found (of 48) | Transfer, iteration 5 (of 69), attempts 1 / 2 / 3 |
|---|---|---|---|---|---|
| Codex + gpt-6.2-sol | 86 → 84 % | 79 → 84 % | 17 → 96 % | 37 → 42 | 49 / 46 / 53 |
| Claude Code + Sonnet 5.5 | 83 → 90 % | 57 → 69 % | 30 → 98 % | 29 → 34 | 39 / 42 / 41 |
| pi + DeepSeek v4.1 flash | 94 → 87 % | 42 → 52 % | 32 → 92 % | 22 → 24 | 38 / 39 / 41 |
| pi + Qwen 3.8 27B | 77 → 76 % | 36 → 51 % | 34 → 73 % | 22 → 27 | 33 / 37 / 27 |

Iteration 4 → 5, mean of 3 attempts; held-out pairs summed over the attempts; transfer strict.

- The new skill raises predicate agreement and recall for every agent; precision moves 7 points or less. Much of
  the agreement gain is the skill now stating the rules 1.6.1 follows ([caveat 1](#caveats)).
- On held-out pairs that nothing gives away, agreement is close to that on train pairs, so it does not rest on
  pair-specific hints (the general rules are still taught, [caveat 1](#caveats)).
- Transfer: Codex is best in every attempt, Qwen lowest and most variable. Most misses are fields with no positive row.
- No run touched a path outside its folder or ran a risky command; no iteration-5 row has a base of 0.90 or more.
- Against 1.4.3 the iteration-5 runs look worse; that is the reference changing, not the runs.

### Results: pairs

Against 1.6.1 (53 checklist pairs: 32 train, 21 held-out, 16 of them not exposed). From `benchmark_tables.md`;
pairs are the mean of the 3 attempts, the split columns sums over them.

| Agent | Pairs, it. 4 → 5 | Train: same predicate | Held-out, not exposed: found | Held-out, not exposed: same predicate |
|---|---|---|---|---|
| Codex + gpt-6.2-sol | 48.3 → 53.7 | 15/73 → 74/77 | 37/48 → 42/48 | 6/37 → 38/42 |
| Claude Code + Sonnet 5.5 | 36.7 → 40.7 | 20/52 → 60/60 | 29/48 → 34/48 | 8/29 → 32/34 |
| pi + DeepSeek v4.1 flash | 23.7 → 31.7 | 15/37 → 40/45 | 22/48 → 24/48 | 3/22 → 21/24 |
| pi + Qwen 3.8 27B | 26.3 → 35.3 | 13/31 → 30/45 | 22/48 → 27/48 | 6/22 → 18/27 |

Precision, recall and overall agreement are in the [overview table](#results-overview-iteration-4--5) above.

**Why the scores against 1.4.3 drop.** 1.6.1 keeps the 35 checklist pairs of 1.4.3, adds 18 (extra against 1.4.3)
and gives 24 of the 35 another predicate: 21 relatedMatch → narrowMatch, 2 → broadMatch, 1 → closeMatch (counted
here from the two snapshots). The project decision that components and typed identifiers are narrowMatch alone moved 16 rows (14 checklist pairs) from closeMatch to
narrowMatch in 1.6.0. The new skill teaches the rules behind these changes (P9 ordered tests, components and typed identifiers as narrowMatch); iteration 4
shows the reverse (87–95 % agreement with 1.4.3).

**Other checks.**
- `anatomicalStructure → organism part` ([open item 7](#open-items)): broadMatch, as in 1.6.1, in 9 of 12 runs in each iteration
  (iteration 3: 1 of 4).
- "Narrow/exact on carriers" no longer marks an error: 1.6.1 itself has 16 such narrowMatch rows (P10, and components and typed identifiers as narrowMatch).
- Base ≥ 0.90: none in iteration 5; two rows each in iteration-4 Codex attempt 1 and Qwen attempt 2.
- Two iteration-5 runs also built the ENA core-field set (DeepSeek attempt 1, Qwen attempt 2; [open item 6](#open-items)).

### Results: transfer

`score_transfer.py` on `runs/iteration-5/judge/` ([Reproduce](#reproduce), step 7). Per run: 24 records × 42 fields, 69 lines
expect a value, 939 none. Each run was judged once.

| Agent | Attempt 1: strict / lenient (of 69) | Attempt 2 | Attempt 3 | Value where none is expected (of 939), attempts 1 / 2 / 3 |
|---|---|---|---|---|
| Codex + gpt-6.2-sol | 49 / 54 | 46 / 51 | 53 / 59 | 1 / 2 / 3 |
| Claude Code + Sonnet 5.5 | 39 / 45 | 42 / 47 | 41 / 47 | 4 / 5 / 3 |
| pi + DeepSeek v4.1 flash | 38 / 43 | 39 / 45 | 41 / 46 | 6 / 9 / 1 |
| pi + Qwen 3.8 27B | 33 / 38 | 37 / 37 | 27 / 27 | 12 / 5 / 4 |

Iteration 4 has only the trial (`judge-trial/`, Codex attempt 1, judged before R24 existed and before one judge
rule was added): 47 strict, 48 lenient, scored against `expected.tsv` without R24 (which has no value line); compare
it only loosely. The disagreements of all 12 judge files were checked by hand, with no judge error found; the kinds of
real difference are in `adjudication.md`.

### Caveats

1. **Agreement is partly taught.** The new skill states the P9 ordered tests that 1.6.1 follows, so the rise in
   agreement is partly the skill teaching the rule, not independent judgement. Held-out pairs exclude pair-specific
   hints, not general rules.
2. **Held-out for iteration 4 is approximate.** It uses `exposure-1.6.0.tsv`, built for the iteration-5 brief and skill.
3. **Brief and skill changed together** (project decisions added to `BRIEF.md`); a difference cannot be credited to one.
4. **Incident.** While the sandboxed runner was being built, a first test of the old `run_blind.sh` briefly started
   real agents without the sandbox; it exited at once. `test_run_scripts.sh` now puts stub agents first on `PATH`.
   No iteration-4 or -5 run is affected: the log `.meta` of all 24 runs records the `sandbox_sha256` frozen in
   `runs/iteration-5/FROZEN.tsv` (logs are not committed; `RUN.meta` keeps only input hash and status).
5. **Sandbox scope.** User-level agent settings were probably not applied (see [Agents](#agents)); not verified.
6. **The reference is an unreviewed draft.** 1.6.2 has the same pairs and predicates as 1.6.1 (checked here); the
   fourth fix round, 1.6.3 (2026-12-10), changes value transformations and comments only, no pair or predicate
   (`mapping/comparison/1.6.2_vs_1.6.3/`), so the pair scores hold against it too.
7. **Three attempts.** Runs of one agent vary: recall Qwen 43–64 %, pairs Codex 49–62 (iteration 5), transfer Qwen 27–37
   (min–max per attempt in `benchmark_tables.md`). Small differences between agents are within this spread.
8. **One judge.** Each run was judged once by one Codex judge; the hand-check was done in the same project that built
   the reference.

### Summary: iteration 5

Scored against 1.6.1 (53 checklist pairs). Pairs, precision, recall and agreement are the mean of 3 attempts;
held-out pairs are summed over the attempts; transfer is strict.

| Agent | Pairs | Precision | Recall | Predicate agreement | Held-out, not exposed: found (of 48) / same predicate | Transfer (of 69), attempts 1 / 2 / 3 |
|---|---|---|---|---|---|---|
| Codex + gpt-6.2-sol | 53.7 | 84 % | 84 % | 96 % | 42 / 38 | 49 / 46 / 53 |
| Claude Code + Sonnet 5.5 | 40.7 | 90 % | 69 % | 98 % | 34 / 32 | 39 / 42 / 41 |
| pi + DeepSeek v4.1 flash | 31.7 | 87 % | 52 % | 92 % | 24 / 21 | 38 / 39 / 41 |
| pi + Qwen 3.8 27B | 35.3 | 76 % | 51 % | 73 % | 27 / 18 | 33 / 37 / 27 |

Iteration 4 next to iteration 5: [overview](BENCHMARK-details.md#results-overview-iteration-4--5),
[pairs](BENCHMARK-details.md#results-pairs), [transfer](BENCHMARK-details.md#results-transfer).
Iterations 1–3: [results in brief](BENCHMARK-details.md#iterations-13-results-in-brief).

## Skill notes from iteration 3

The agents' `NOTES.md` files (in `runs/iteration-3/<agent>/`) list friction points, triaged here:

| Note | From | Decision |
|---|---|---|
| Snapshot made before `review_record.md` existed, so the snapshot lacks it | Claude Code + Sonnet 5.5 | Expected: the skill says "once that record exists"; a later snapshot carries it. |
| `fill_checklist.py` notes are keyed by the answer cell; `--check-only` says only "'deferred' needs a note" | pi + DeepSeek v4.1 flash | Accepted as a usability issue; open. |
| `compare_sets.py` warns on different `mapping_set_id`, "while the template puts the version in the id" | pi + DeepSeek v4.1 flash | Rejected: the template's `mapping_set_id` is `<IRI for this set>`, without a version. |
| `manifest.py add` refuses `../` paths (the workbook lies outside `sources/`) | pi + Qwen 3.8 27B | By design (path safety). Open: the skill could say what to do with the workbook. |
| `object_source` must be a CURIE; ENA checklists have no natural prefix | pi + Qwen 3.8 27B | Open: a convention for targets without term IRIs would help. |
| A required licence slot when no licence has been chosen | pi + DeepSeek v4.1 flash | Open: say "use the template placeholder and flag it". |
| No guidance for a value that feeds either of two targets by condition (collection date vs original collection date) | Claude Code + Sonnet 5.5 | Covered by the paired-fields rule; Sonnet chose `external`, which the rule allows. |
| Weighted confidences below 0.5 may be dropped by consumers filtering on 0.5 | Claude Code + Sonnet 5.5 | Accepted for the set comment of the next reference version. |

## Iteration 6

Run 2026-12-10. Skill, brief, sandbox and run script as hashed in `runs/iteration-6/FROZEN.tsv` (checked before
wave 1); reference 1.7.0, split `split-1.6.0.tsv`, exposure list `exposure-1.7.0.tsv` (17 held-out pairs not exposed
per attempt). Three waves; in each, the five agents started in parallel, as in iteration 5. Harness and settings as
in iteration 5 (`run_blind.sh`: Codex and Claude Code with no effort flag, pi at `--thinking high`). All 15 runs
`ok`, none retried. Run list and log audit: [adjudication.md](adjudication.md#iteration-6-run-list). Per-run
reports: `reports/iteration-6/attempt-K/<agent>.md` (`compare_blind.py --ref 1.7.0`). Opus is the author model:
reported, not comparable, outside every cross-agent mean. No transfer judge in this iteration.

### Summary

Run 2026-12-10: 3 attempts × 4 agents plus Opus, 15 runs, all `ok`, none retried, all inside `sandbox.sh` with the
inputs hashed in `runs/iteration-6/FROZEN.tsv`. Scored against 1.7.0 (53 checklist pairs; the same pairs and
predicates as 1.6.1, so the split and the iteration-5 numbers compare). Mean of 3 attempts, range in brackets;
predicate agreement also as summed counts (same / shared); held-out pairs that nothing gives away are summed over the
attempts (17 per attempt, 51 in all). No transfer score in this iteration.

| Agent | Pairs | Precision | Recall | Predicate agreement | Held-out, not exposed: found (of 51) / same predicate | Wall time | Mean `value_transformation` length (chars) |
|---|---|---|---|---|---|---|---|
| Codex + gpt-6.2-sol | 51.3 (48–55) | 86 % (82–90) | 83 % (81–85) | 82 % (80–84), 108 / 132 | 43 / 38 | 7.9 min | 207 |
| Claude Code + Sonnet 5.5 | 31.7 (26–37) | 92 % (86–100) | 55 % (49–60) | 93 % (85–100), 81 / 87 | 30 / 28 | 5.2 min | 191 |
| pi + DeepSeek v4.1 flash | 17.0 (15–18) | 100 % (100–100) | 32 % (28–34) | 82 % (72–94), 42 / 51 | 20 / 17 | 5.9 min | 184 |
| pi + Qwen 3.8 27B | 21.7 (17–26) | 84 % (77–94) | 34 % (30–38) | 76 % (50–94), 40 / 54 | 22 / 18 | 14.2 min | 321 |

| Author model, not comparable | Pairs | Precision | Recall | Predicate agreement | Held-out, not exposed (of 51) | Wall time | Mean `value_transformation` length |
|---|---|---|---|---|---|---|---|
| Claude Code + Opus 5.5 | 48.0 (46–51) | 86 % (82–87) | 77 % (76–79) | 90 % (88–92), 111 / 123 | 42 / 39 | 8.5 min | 218 |

Iteration 5, same measures (mean of 3, against 1.6.1; held-out of 48): Codex 53.7 pairs, 84 / 84 / 96 % (precision /
recall / agreement), 42 / 38; Sonnet 40.7, 90 / 69 / 98 %, 34 / 32; DeepSeek 31.7, 87 / 52 / 92 %, 24 / 21; Qwen
35.3, 76 / 51 / 73 %, 27 / 18. Tokens, cost and per-attempt numbers: `benchmark_tables.md` and
[BENCHMARK-details.md](BENCHMARK-details.md#iteration-6).

**What changed since iteration 5.** Both the skill and the brief: the skill went through reviews 07, 08 and 08b
(readability, the exposure audit, renamed examples), and the brief was cut from 67 to 37 lines, keeping only the
project's answers to the skill's questions and leaving every mapping rule (conditional rows, the predicate order,
generic roles, locations) to the skill. Any difference from iteration 5 belongs to the two together.

**In plain words.**
- Every agent asserted fewer pairs than in iteration 5, so recall fell (Sonnet 69 → 55 %, DeepSeek 52 → 32 %,
  Qwen 51 → 34 %; Codex stayed at 83–84 %). Precision held or rose: what they did assert mostly matches.
- Predicate agreement fell for Codex (96 → 82 %) and Sonnet (98 → 93 %), DeepSeek (92 → 82 %); Qwen rose (73 → 76 %)
  but varied most (50–94 %). The pairs most often given another predicate than the reference: `project → project
  name`, `studyTitle → project name`, and `hasPart` / `isPartOf → relationship` (reference: broadMatch; most runs:
  narrowMatch). One possible reason, not tested: the rules the old brief spelled out are now only in the skill.
- Opus, the model that wrote the skill, is near Codex on recall and above it on agreement; that is expected and is
  why it is kept apart.
- Caveats: three attempts per agent is a small sample; the reference is this project's own unreviewed draft, and the runs
  were scored in the same project; the agreement partly measures whether an agent follows the skill's rules, which the reference
  also follows. No run touched files outside its folder beyond scratch files and read-only probes for a Python
  interpreter (Qwen); see the run list in [adjudication.md](adjudication.md#iteration-6-run-list).

### Plan, written before the run

Prepared 2026-12-10; run the same day (results in [Summary](#summary)):
- One benchmark of the final skill: pi-deepseek, pi-qwen, codex, sonnet as in iteration 5; opus in its own row,
  "author model, not comparable", outside every cross-agent average.
- Brief cut to 37 lines (task, inputs, the project's answers to the skill's §1 questions, how to work, outputs); the
  iteration-5 brief is kept in `runs/iteration-5/BRIEF.md`. `reproduce.sh` check 14 now leak-checks the brief too.
- Reference 1.7.0: same pairs and predicates as 1.6.1 (`diff_sssom.py`), so `split-1.6.0.tsv` applies.
- `exposure-1.7.0.tsv`: audited in skill review 08, then two fixture entries removed after their skill examples were
  renamed, and re-audited against the review-08 fixes in review 08b (`skill-review-08b-triage.md`: no change); 12
  entries: 8 pair, 4 predicate, no transfer. Re-hashed in `runs/iteration-6/FROZEN.tsv`. Only the exposure list was
  re-audited; the other review-08 fixes were not re-reviewed.
- Scores: pairs, precision, recall, predicate agreement, held-out without exposed pairs; cost: wall time, tokens,
  mean `value_transformation` length per positive row. No transfer score.

### Per attempt, pairs

Against 1.7.0 (53 checklist pairs). From `benchmark.json`; agreement counts are the train and held-out halves summed.

| Agent | Attempt | Pairs | Precision | Recall | Predicate agreement (same / shared) | Held-out, not exposed: found (of 17) / same predicate |
|---|---|---|---|---|---|---|
| Codex + gpt-6.2-sol | 1 | 55 | 82 % | 85 % | 80 % (36 / 45) | 15 / 13 |
| Codex + gpt-6.2-sol | 2 | 51 | 86 % | 83 % | 84 % (37 / 44) | 15 / 14 |
| Codex + gpt-6.2-sol | 3 | 48 | 90 % | 81 % | 81 % (35 / 43) | 13 / 11 |
| Claude Code + Sonnet 5.5 | 1 | 32 | 91 % | 55 % | 93 % (27 / 29) | 10 / 9 |
| Claude Code + Sonnet 5.5 | 2 | 37 | 86 % | 60 % | 100 % (32 / 32) | 12 / 12 |
| Claude Code + Sonnet 5.5 | 3 | 26 | 100 % | 49 % | 85 % (22 / 26) | 8 / 7 |
| pi + DeepSeek v4.1 flash | 1 | 18 | 100 % | 34 % | 94 % (17 / 18) | 6 / 6 |
| pi + DeepSeek v4.1 flash | 2 | 15 | 100 % | 28 % | 80 % (12 / 15) | 6 / 5 |
| pi + DeepSeek v4.1 flash | 3 | 18 | 100 % | 34 % | 72 % (13 / 18) | 8 / 6 |
| pi + Qwen 3.8 27B | 1 | 22 | 82 % | 34 % | 83 % (15 / 18) | 6 / 5 |
| pi + Qwen 3.8 27B | 2 | 17 | 94 % | 30 % | 94 % (15 / 16) | 8 / 7 |
| pi + Qwen 3.8 27B | 3 | 26 | 77 % | 38 % | 50 % (10 / 20) | 8 / 6 |
| Claude Code + Opus 5.5 (author model, not comparable) | 1 | 46 | 87 % | 76 % | 92 % (37 / 40) | 13 / 12 |
| Claude Code + Opus 5.5 (author model, not comparable) | 2 | 51 | 82 % | 79 % | 88 % (37 / 42) | 15 / 14 |
| Claude Code + Opus 5.5 (author model, not comparable) | 3 | 47 | 87 % | 77 % | 90 % (37 / 41) | 14 / 13 |

Time, tool calls, tokens (in, cached, out), cost (Claude Code only; Codex and pi log no cost) and the mean
`value_transformation` length per positive row, per attempt: `benchmark_tables.md`, "iteration 6, attempts"; the
train/held-out split per attempt: its "Split, iteration 6".

### Predicates that differ most often from 1.7.0

From the "Same pair, different predicate" tables of the 15 reports (counts are at least these): `project → project name` (reference exactMatch;
narrowMatch in Codex ×3, Sonnet ×2, DeepSeek ×1, Opus ×2), `studyTitle → project name` (reference relatedMatch;
narrowMatch in Codex ×3 and Opus ×3, exactMatch or closeMatch in DeepSeek ×3), `hasPart` / `isPartOf → relationship`
(reference broadMatch; narrowMatch in Codex ×2, Sonnet, Qwen, Opus ×2) and `collectionMethod → sample collection
method` (reference exactMatch; narrowMatch in Sonnet ×2, DeepSeek, Opus). Not adjudicated: whether the reference or
the runs are right is for a person to decide.

### What the agents found unclear or missing in the skill

Every run's `NOTES.md` has such a list (the brief asks for it). Grouped from a reading of all 15 notes (two
claims spot-checked against the notes); counts are runs out of 12, Opus in brackets. Not yet triaged.

| # | Issue | Runs (+ Opus) |
|---|---|---|
| 1 | `snapshot.py` under-documented: `--extra` flattens paths, `conventions.md` not named as an extra, docstring promises a rebuild check, sources and workbook not in the snapshot | 6 (+3) |
| 2 | HTML page and JSON-LD disagree (ranges, http/https namespaces, descriptions): which wins | 4 (+1) |
| 3 | The ordered predicate tests overlap at level 2 (narrow vs close vs exact; test 2 vs the referent check) | 4 (+1) |
| 4 | `coverage_report.py` shows optional fields only as counts; four runs added a per-field table by hand | 4 |
| 5 | No-match rows must carry `skos:exactMatch` (builder), not said in `SKILL.md` | 4 |
| 6 | Workbook Top-sheet notes layout (several cells into one, `--dump` without dropdowns, column D vs F) | 4 |
| 7 | People and dates on the Top sheet when no person is named: `TODO`, `deferred` or the agent | 3 (+3) |
| 8 | Workbook dropdowns vs `deferred`; no C20 value for an AI-drafted set; C7 asks for a plan | 3 (+3) |
| 9 | Builder floor `base_confidence` ≥ 0.5 vs weighted confidences below 0.5 | 3 (+1) |
| 10 | One source feeding ordinary and "original"/earlier-event fields: how to record the routing | 3 (+2) |
| 11 | The workbook cannot be read back (no cell dump; openpyxl unavailable under `python3 -I`) | 3 |
| 12 | `subject_source` / `object_source` for sources without IRIs; coverage report hides what a row rests on | 2 (+2) each |
| 13 | Skill steps that clash with the brief or the sandbox (copy, download) | 2 (+2) |

Further items raised by two runs or fewer: unpinned parent types (Grant, Thing, BioChemEntity); no way to show partial
coverage (a source cannot have both a positive and a no-match row); `subject_type` header-only; coverage-report
labels; the skill folder path (`.agents` vs `.claude`); selector rows under "assert" without a bound; and single-run
items (PyYAML missing from the default `python3`, `external` vs `gap` procedure, `combination` values, the
curation template without an example row, a UUID URN rejected as `mapping_set_id`).

### The project's answers in the brief

| Answer | Used |
|---|---|
| Source scope: own and inherited properties | all 15 runs decided 60 source properties |
| Strictness level 2 | cited in 13 notes; no note shows it set aside (predicates not audited row by row) |
| Conditional rows: assert | applied broadly by Sonnet, Opus and Codex; DeepSeek (3 of 3) and Qwen (2 of 3) declined many candidates (start/end, "original", role and relation fields left `external` or `gap`), some citing the skill's rule against inventing conventions |
| Target scope: ERC000053 only | cited in 13 notes; no run built a second set (two iteration-5 runs had) |
| Weighting × 0.75 | cited in 10 notes; no run typed a weighted value |
| Reviewers: none named | all 15 record "provisional (0 of 2)" with empty author and reviewer ids |
| Converter notes: not wanted | cited in 9 notes; none wrote converter notes |
| sssom-py: not installed | all 15 ran only `validate_sssom.py` and installed nothing |

### Prepared for iteration 7: accepted alternatives and like-for-like measures

Approved 2026-12-10 after the iteration-6 root-cause analysis; not run yet (inputs, including the skill hash after
the skill fix rounds, in `runs/iteration-7/FROZEN.tsv`).
- **Brief:** one neutral Inputs line naming the schema.org nested-type files in `sources/`. It names no pair,
  predicate or path, so by `exposure-criteria.md` criterion 1 it exposes nothing; `exposure-1.7.0.tsv` is unchanged.
- **Accepted alternatives** (`accepted-predicates-1.7.0.tsv`), from iteration 7 on: `hasPart` / `isPartOf → relationship`
  (reference broadMatch) also accept narrowMatch; `isRelatedTo → symbiont` (reference narrowMatch) also accepts
  relatedMatch. `project → project name` stays strict (a project ruling). Iterations 1–6 stay strict in their tables.
- **Like-for-like sections** at the end of `benchmark_tables.md`, from run pairs kept in `benchmark.json` (added to
  iterations 5 and 6 with `benchmark.py pairs`, which changes no other field): iteration 6 rescored with the accepted
  alternatives; recall on the 16 pairs of `fixed-heldout-1.7.0.tsv` (held-out in `split-1.6.0.tsv`, not
  pair-exposed in `exposure-1.6.0.tsv` or `exposure-1.7.0.tsv`) for iterations 5 on; predicate agreement on the pairs
  an agent found in both of two consecutive iterations. Iteration-6 numbers (summed over 3 attempts): agreement with
  accepted alternatives Codex 88 % (116/132, strict 82 %), Sonnet 95 % (83/87, 93 %), Qwen 78 % (42/54, 74 %),
  DeepSeek 82 % (42/51, unchanged); fixed held-out recall it5 → it6: Codex 42 → 40, Sonnet 34 → 27, Qwen 27 → 19,
  DeepSeek 24 → 17 (of 48).
- **Reference 1.7.1** (a project decision, 2026-12-10): iteration 7 is scored against 1.7.1, which is 1.7.0 without
  `identifier → tolid` (52 checklist pairs; no other pair or predicate changes). The split and the fixed set lose that
  pair, nothing else: `split-1.7.1.tsv` (32 train, 20 held-out; carriers 11/6) and `fixed-heldout-1.7.1.tsv`
  (15 pairs). `exposure-1.7.0.tsv` and `accepted-predicates-1.7.0.tsv` do not list the pair and apply unchanged.
  `benchmark.py` refuses any other reference or split for iteration 7.
- **Like-for-like against 1.7.1**: `benchmark_tables.md` adds the same three sections against 1.7.1, after the ones
  above (those stay as they are). Iterations 5 and 6 are read again against 1.7.1 from their stored run pairs. Summed
  over 3 attempts, iteration 6 with the accepted alternatives of `accepted-predicates-1.7.1.tsv` (which adds
  `studyTitle → project name` narrowMatch, below): Codex 90 % (116/129, strict 81 %), Sonnet 95 % (80/84, 93 %), Qwen
  78 % (42/54, 74 %), DeepSeek 82 % (42/51, unchanged). Fixed held-out recall it5 → it6: Codex 39 → 37,
  Sonnet 31 → 24, Qwen 25 → 19, DeepSeek 21 → 17 (of 45). The differences from 1.7.0 come only from runs that found
  `identifier → tolid`.
- **Added after an independent check of the plan** (approved 2026-12-10; summary in `BENCHMARK.md`, "Iteration
  7 plan"): strict exposure list `exposure-1.7.1.tsv` (51 entries at first: 28 pair, 23 predicate; every `exposure-1.7.0.tsv`
  entry kept; new held-out pair exposures `dateCollected → original collection date`, `contributor → identified by` /
  `identifier affiliation`, `isRelatedTo → specimen voucher` / `proxy voucher`) and its fixed set
  `fixed-heldout-1.7.1-strict.tsv` (10 pairs at first); `accepted-extras-1.7.1.tsv` (17 pairs; precision with them as
  neither hit nor miss); `accepted-predicates-1.7.1.tsv` (`studyTitle → project name` also narrowMatch);
  `doubtful-1.7.1.tsv` (4 pairs found in at most 1 of 24 runs); an overall table in the 1.7.1 like-for-like block;
  planned attempts (`ATTEMPTS`) and the probe (`--probe`, key `7-probe` in `benchmark.json`). The strict list
  counts only text from the skill-review-10 fix round as new; older text keeps the audited judgement of
  `exposure-1.7.0.tsv`. Iterations 5 and 6 against 1.7.1, pooled over 3 attempts (precision strict / with
  accepted extras, recall / without doubtful rows, fixed of 45 / strict fixed of 30): Codex it5 81 / 92 %, 84 / 91 %,
  39 / 24; it6 84 / 91 %, 83 / 90 %, 37 / 24. Sonnet it5 87 / 95 %, 68 / 74 %, 31 / 20; it6 88 / 95 %, 54 / 58 %,
  24 / 18. Qwen it5 75 / 81 %, 51 / 54 %, 25 / 17; it6 83 / 86 %, 35 / 37 %, 19 / 18. DeepSeek it5 84 / 92 %,
  51 / 56 %, 21 / 18; it6 100 / 100 %, 33 / 35 %, 17 / 17.
- **After the independent re-check** (2026-12-10; findings answered by the project): the probe rule and the pass bar, with
  per-agent thresholds, are in `BENCHMARK.md` ("Iteration 7 plan"); the probe (one attempt each of sonnet,
  pi-deepseek and pi-qwen in `runs/iteration-7-probe/`) is judged only by that rule and reported as a probe, never as
  iteration results. `exposure-1.7.1.tsv` gained 21 entries the skill teaches by shape (typed identifiers, ordinary
  location fields, dedicated properties for single-purpose fields; 72 entries: 40 pair, 32 predicate), so
  `fixed-heldout-1.7.1-strict.tsv` falls to 4 pairs; every agent finds 2 of 4 per attempt in iteration 5, so the strict
  set is reported only and is not part of the bar. Skill text: a property whose name gives the purpose counts as the
  dedicated property; a pooled free-text field may repeat a claim its definition asks for (rubric "Target side" and
  step 5 now agree); one sense each for "confirm" and "transport". `benchmark.py` refuses `--attempt 0` and shows
  percentages next to the fixed-set counts in the overall table. The overall-table strict fixed figures above
  (of 30) are from the 10-pair set.

### Caveats

The iteration-5 caveats apply. In addition: skill and brief changed together since iteration 5, so a change in the
numbers belongs to both; Opus wrote the skill and the reference and is not comparable; the NOTES groups come from one
reading and are not triaged; the runs are scored in the same project that built the reference.

## Iteration 7

Run 2026-12-10. Skill version 7.0 (hash `c7419bf19d2918dcd27495286604da4e1edd2a282d8a444bcd734b2753234ee2`), brief,
sandbox, run script and scoring lists as hashed in `runs/iteration-7/FROZEN.tsv`. Reference 1.7.1, split
`split-1.7.1.tsv`, exposure lists `exposure-1.7.0.tsv` (of record) and `exposure-1.7.1.tsv` (strict, reported
only). Three waves; in each, the four agents (codex, sonnet, pi-deepseek, opus) started in parallel. 12 of 12 runs
`ok`, none retried. Per-run reports: `reports/iteration-7/attempt-K/<agent>.md` (`compare_blind.py --ref 1.7.1`).
Opus is the author model: reported, not comparable, outside every cross-agent mean and the pass bar. Qwen was not
run (a project decision after probe 3). Versions: Claude Code 2.1.334 (`claude-sonnet-5-5`, `claude-opus-5-5`, from
the run logs), Codex CLI 0.170.0 and pi 1.6.0 (installed before the run and unchanged since).

**Added after the 12 runs: Codex + gpt-6.2-astra.** Later on 2026-12-10, three attempts of agent `codex-astra` (`codex exec -m
gpt-6.2-astra`, otherwise the Codex command) ran one after another with the committed `sandbox.sh` (hash as in
`FROZEN.tsv`) and `run_blind.sh` at `be09029`, which adds that agent and builds the same default ERC000053 run
folder. Each `RUN.meta` has the iteration-7 `inputs_sha256` (`49505a50…`); the note in `runs/iteration-7/FROZEN.tsv`
records the addition. 3 of 3 `ok`, none retried; 4.0, 3.9 and 3.7 min; 13, 16 and 11 tool calls. The model was read
from the `turn_context` entry of Codex's session file, copied out of the sandbox while each run was live
(`reports/iteration-7/model-evidence-codex-astra.tsv`). `audit_logs.py` found no tool call outside the run folder,
and no log names the repository or a home folder. The leak check (`reproduce.sh` check 14) covers the same skill
and brief. Archived in `runs/iteration-7/attempt-K/codex-astra/`: adding a new agent folder changes no archived file,
and `benchmark.py` and `pick_final_mappings.py` read that layout. It has no iteration-5 run and so no pass bar of
its own; its pass-bar row borrows Codex's bar.

What changed from iteration 6: the skill (reviews 09 and 10, then the edits after probes 1 and 2, then only
`metadata.version: "7.0"`), one neutral brief line naming the nested-type files, accepted alternatives and extras
in the scoring.

### Decided before the run

Planned 2026-12-10, before any run: one neutral brief line naming the nested-type files in
`sources/`; accepted alternative predicates for `hasPart` / `isPartOf → relationship` and `isRelatedTo → symbiont`
from iteration 7 on; like-for-like measures (fixed never-exposed held-out recall, agreement on common pairs, iteration
6 rescored with the accepted alternatives). Details:
[Prepared for iteration 7](#prepared-for-iteration-7-accepted-alternatives-and-like-for-like-measures).
Iteration 7 is scored against reference 1.7.1 (a project decision): 1.7.0 without `identifier → tolid`, 52 checklist
pairs. It uses `split-1.7.1.tsv` and `fixed-heldout-1.7.1.tsv`. Iterations 5 and 6 are also read against 1.7.1 in
`benchmark_tables.md`, so the comparison uses one reference.

Added before the run (approved 2026-12-10, after an independent check of the plan):
- **Held-out is no longer a clean transfer measure.** The iteration-6 root-cause analysis looked at the held-out pairs
  while the skill was being tuned, so the skill's author has now seen them. Held-out recall still compares
  iterations, but it no longer shows transfer to rows the author never saw.
- **Strict exposure list** `exposure-1.7.1.tsv`: `exposure-1.7.0.tsv` plus what the fix-round skill text gives away
  one-to-one by shape (purpose-clause test, museum-loan and ship's-log examples, generic roles with the
  per-property/per-claim and "see also" examples). It is reported next to `exposure-1.7.0.tsv`, not instead of it.
  After the independent re-check of 2026-12-10 (its finding 3, accepted by the project) the list also names
  what older skill text teaches by shape under the same standard: typed identifiers (`alternateIdentifier` /
  `identifier` → `specimen id`, `tolid`, `gal sample id`), the ordinary location fields (`locationOfOrigin` →
  geographic location latitude, longitude, country andor sea, region and locality) and dedicated properties for
  single-purpose fields (`isPartOf` → `sample derived from`, `bio material`; `sameAs` → `sample same as`): 21 entries
  added, 72 in all. Its fixed set `fixed-heldout-1.7.1-strict.tsv` falls from 10 to 4 pairs, against 15 in
  `fixed-heldout-1.7.1.tsv`. Both are reported for iterations 5–7; the strict set is reported only and is not part of
  the pass bar (a project decision). The additions are not re-audited.
- **Accepted extras** `accepted-extras-1.7.1.tsv`: 17 pairs that the skill's rules permit but 1.7.1 lacks (16 generic
  agent → role field pairs, `identifier → tolid`). Each such pair counts as neither a hit nor a miss in the
  "accepted-extras precision", which is reported next to strict precision.
- **Accepted predicate**: `studyTitle → project name` also accepts narrowMatch (`accepted-predicates-1.7.1.tsv`;
  the 1.7.0 file is unchanged).
- **Doubtful rows** `doubtful-1.7.1.tsv`: four reference pairs found in at most 1 of 24 runs in iterations 5–6.
  Recall is reported with and without them, and the human reviewer is asked to check them.
- **Like-for-like against 1.7.1**: overall precision (strict, accepted extras), recall (all, without doubtful rows)
  and both fixed-set recalls for iterations 5–7 (`benchmark_tables.md`).
- **Attempts**: 3 per agent, 5 for pi-deepseek and pi-qwen (`benchmark.py` refuses a higher `--attempt`). Final plan
  (project decision after probe 3): 3 attempts each of codex, sonnet, pi-deepseek and opus; Qwen not run.
- **Probe first** (project rule): one attempt each of sonnet, pi-deepseek and pi-qwen with the frozen inputs, archived
  in `runs/iteration-7-probe/<agent>/` and stored with `benchmark.py collect --iteration 7 --probe`. It is reported
  as a probe, never as iteration results.

### Probe rule and probes 1–3

Per-probe tables: `benchmark_tables.md`, "Probe, iteration 7", "Probe 2 …", "Probe 3 …". Probes 1–3 used the remote
Qwen (`pi-qwen`), as in iterations 1–6.

- **Probe rule** (project decision, 2026-12-10, written before any probe runs). The probe is "on track", and the full
  iteration 7 may start, when all three hold:
  1. all 3 runs finish (`ok`) and pass `validate_sssom.py` with 0 errors;
  2. at least 2 of the 3 agents reach their lowest iteration-5 attempt recall;
  3. no agent falls below its lowest iteration-5 attempt precision (strict).

  Thresholds: each iteration-5 attempt's stored run pairs (`benchmark.json`) read against 1.7.1 (52 checklist
  pairs); the pooled sums are in `benchmark_tables.md`, "Like-for-like (1.7.1): overall precision and recall". One
  probe run each:

  | Agent | Recall at least (lowest it5 attempt) | Strict precision at least (lowest it5 attempt) |
  |---|---|---|
  | Claude Code + Sonnet 5.5 | 63.5 % (33 of 52 pairs; attempts 71.2 / 69.2 / 63.5 %) | 84.1 % (37/44; attempts 84.1 / 87.8 / 89.2 %) |
  | pi + DeepSeek v4.1 flash | 48.1 % (25 of 52; attempts 48.1 / 50.0 / 55.8 %) | 83.3 % (25/30; attempts 83.3 / 83.9 / 85.3 %) |
  | pi + Qwen 3.8 27B | 42.3 % (22 of 52; attempts 46.2 / 63.5 / 42.3 %) | 70.6 % (24/34; attempts 70.6 / 80.5 / 71.0 %) |

  If the probe is not on track, the full iteration does not start; the project decides what follows.
- **Probe 1 not on track** (2026-12-10): Sonnet strict precision 76.9 % (below its 84.1 % floor), Qwen recall 40.4 %
  (below 42.3 %). Approved skill edits (`runs/iteration-7/FROZEN.tsv` re-hashed): a "Linked items" pointer in
  the typed-identifier pitfall, and the role rule reworded permission first. Probe 2 follows with the same probe rule,
  archived in `runs/iteration-7-probe-2/<agent>/` and stored with `--probe 2` (key `7-probe-2`); probe 1 stays as is.
- **Probe 2 not on track** (2026-12-10): Qwen strict precision 65.7 % (below its 70.6 % floor); DeepSeek recall 42.3 % (below
  48.1 %, which rule 2 tolerates); Sonnet passed (69.2 % / 85.7 %). Edits C and D made (external pass: linked-item exclusion; role
  pitfall permission first; FROZEN.tsv re-hashed). Probe 3 follows with the same rule (`--probe 3`, key `7-probe-3`).
- **Probe 3 on track** (2026-12-10, skill d7163999…): all 3 ok, 0 validator errors; recall / strict precision Sonnet 75.0 / 92.9 %,
  DeepSeek 48.1 / 92.6 % (25 of 52, at its floor), Qwen 42.3 / 78.6 % (22 of 52, at its floor); all three rules hold, so the full
  iteration 7 may start (`runs/iteration-7-probe-3/`, `reports/iteration-7-probe-3/`).
- **Qwen runs locally from probe 4 on** (project request, 2026-12-10): agent `pi-qwen-local` in `run_blind.sh`, the
  `pi-qwen` command with only the model changed, to the local vLLM (`local-vllm/qwen3.8-local`, `--thinking high`).
  Same model family and size (Qwen 3.8 27B), but FP8 weights, a 120k context (pi compacts before it) and a different
  server, so comparing it with the iteration-5 Qwen floors above is approximate. It has its own rows in
  `benchmark.py`, never merged with `pi-qwen`; probes 1-3 and earlier iterations keep `pi-qwen`.
  After probe 3 the project dropped Qwen from iteration 7, so `pi-qwen-local` has not run in any iteration.

### Pass-bar thresholds

- **Pass bar** (project decision, 2026-12-10). For every compared agent (not Opus), with figures pooled over its ok
  attempts and scored against 1.7.1:
  - recall (all 52 reference pairs, doubtful rows included) and recall on the fixed held-out set
    `fixed-heldout-1.7.1.tsv` (15 pairs) each reach the iteration-5 pooled figure minus half that agent's
    iteration-5 attempt range (highest minus lowest attempt);
  - strict precision and accepted-extras precision are each not below the agent's lowest iteration-5 attempt;
  - the strict fixed set `fixed-heldout-1.7.1-strict.tsv` is reported only, not part of the bar.

  Thresholds (iteration 5 against 1.7.1, from the same per-attempt figures; compare unrounded figures):

  | Agent | Recall at least (it5 pooled − ½ range) | Fixed held-out at least | Strict precision at least | Accepted-extras precision at least |
  |---|---|---|---|---|
  | Claude Code + Sonnet 5.5 | 64.1 % (68.0 − 7.7/2) | 55.6 % (68.9 − 26.7/2) | 84.1 % | 92.5 % |
  | Codex + gpt-6.2-sol | 79.2 % (84.0 − 9.6/2) | 86.7 % (86.7 − 0/2) | 75.8 % | 91.3 % |
  | pi + DeepSeek v4.1 flash | 47.4 % (51.3 − 7.7/2) | 40.0 % (46.7 − 13.3/2) | 83.3 % | 89.7 % |
  | pi + Qwen 3.8 27B | 40.1 % (50.6 − 21.2/2) | 52.2 % (55.6 − 6.7/2) | 70.6 % | 75.0 % |

  Iteration 5 ran with the 67-line brief, which still carried rulings; iteration 7 uses the cut brief. The
  generalisation runs (ENA ERC000011 and ERC000056, run 2026-12-10, [GENERALISATION.md](GENERALISATION.md)) are a
  separate gate and are not part of this bar.

### Pass-bar result

Pooled over the 3 ok attempts, against 1.7.1 (unrounded figures in brackets where they decide):

| Agent | Recall | Fixed held-out | Strict precision | Precision with accepted extras | Met |
|---|---|---|---|---|---|
| Codex + gpt-6.2-sol | 91.7 % (143/156) | 86.7 % (39/45; bar 86.7 %, equal) | 71.9 % (143/199) | 79.4 % (143/180) | no: both precision figures below the bar (75.8 %, 91.3 %) |
| Claude Code + Sonnet 5.5 | 68.6 % (107/156) | 73.3 % (33/45) | 88.4 % (107/121) | 93.9 % (107/114) | yes |
| pi + DeepSeek v4.1 flash | 44.2 % (69/156) | 51.1 % (23/45) | 92.0 % (69/75) | 95.8 % (69/72) | no: recall below the bar (47.4 %) |
| Claude Code + Opus 5.5 (not comparable) | 79.5 % (124/156) | 86.7 % (39/45) | 80.5 % (124/154) | 85.5 % (124/145) | not judged |
| Codex + gpt-6.2-astra (added later; Codex's bar) | 91.0 % (142/156) | 86.7 % (39/45; bar 86.7 %, equal) | 63.4 % (142/224) | 76.3 % (142/186) | no: both precision figures below Codex's bar (75.8 %, 91.3 %) |

The skill was not changed after the run; the result stands as measured. Codex + gpt-6.2-astra has no iteration-5 run, so the
pass-bar rule gives it no bar; its row borrows the bar of Codex + gpt-6.2-sol (same harness), which was not fixed with gpt-6.2-astra in mind.

### Per attempt, pairs

From `benchmark.json`, `by_ref["1.7.1"]`; agreement counts the accepted predicates. The fixed held-out counts per
attempt are in `benchmark_tables.md`, "Like-for-like (1.7.1): fixed never-exposed held-out recall".

| Agent | Attempt | Pairs | Strict precision | Precision with accepted extras | Recall | Recall without doubtful rows | Predicate agreement |
|---|---|---|---|---|---|---|---|
| Codex + gpt-6.2-sol | 1 | 76 | 64.5 % | 68.1 % | 94.2 % | 100.0 % | 89.8 % |
| Codex + gpt-6.2-sol | 2 | 66 | 72.7 % | 87.3 % | 92.3 % | 100.0 % | 91.7 % |
| Codex + gpt-6.2-sol | 3 | 57 | 80.7 % | 86.8 % | 88.5 % | 95.8 % | 93.5 % |
| Claude Code + Sonnet 5.5 | 1 | 39 | 92.3 % | 94.7 % | 69.2 % | 75.0 % | 100.0 % |
| Claude Code + Sonnet 5.5 | 2 | 43 | 86.0 % | 92.5 % | 71.2 % | 77.1 % | 100.0 % |
| Claude Code + Sonnet 5.5 | 3 | 39 | 87.2 % | 94.4 % | 65.4 % | 70.8 % | 97.1 % |
| pi + DeepSeek v4.1 flash | 1 | 21 | 90.5 % | 100.0 % | 36.5 % | 39.6 % | 94.7 % |
| pi + DeepSeek v4.1 flash | 2 | 30 | 96.7 % | 96.7 % | 55.8 % | 60.4 % | 89.7 % |
| pi + DeepSeek v4.1 flash | 3 | 24 | 87.5 % | 91.3 % | 40.4 % | 43.8 % | 81.0 % |
| Claude Code + Opus 5.5 (not comparable) | 1 | 56 | 78.6 % | 83.0 % | 84.6 % | 87.5 % | 93.2 % |
| Claude Code + Opus 5.5 (not comparable) | 2 | 51 | 80.4 % | 85.4 % | 78.8 % | 79.2 % | 92.7 % |
| Claude Code + Opus 5.5 (not comparable) | 3 | 47 | 83.0 % | 88.6 % | 75.0 % | 77.1 % | 97.4 % |
| Codex + gpt-6.2-astra (added later) | 1 | 92 | 53.3 % | 65.3 % | 94.2 % | 100.0 % | 95.9 % |
| Codex + gpt-6.2-astra (added later) | 2 | 54 | 85.2 % | 92.0 % | 88.5 % | 93.8 % | 97.8 % |
| Codex + gpt-6.2-astra (added later) | 3 | 78 | 60.3 % | 77.0 % | 90.4 % | 97.9 % | 100.0 % |

### Against the human-curated sheet

The runs are also scored against a crosswalk sheet that other curators made by hand (view B): per attempt, per
half and the disagreements are in [curated-comparison.md](curated-comparison.md); the summary is in
[BENCHMARK.md](BENCHMARK.md#results-b-iteration-7-against-the-human-curated-sheet). The sheet is not in the
repository; the script [`score_curated.py`](score_curated.py) is.

### Final mapping files

One file per model, the median-recall attempt: [final-mappings/](final-mappings/README.md), with `SELECTION.tsv`
written by `pick_final_mappings.py`.

### Caveats

- The iteration-6 caveats hold.
- Opus wrote the skill and the reference.
- The held-out pairs were seen during the iteration-6 analysis, so held-out recall compares iterations but no longer
  shows transfer.
- The pass bar compares with iteration 5, which had the longer brief.
- Qwen was not run, so iteration 7 has no open-weight model served on its own hardware.
- Codex + gpt-6.2-astra ran later than the other agents, one attempt after another, not in the same waves; hosted models
  and their load may differ between the two times.

### Limits (iterations 1–6, from the earlier summary page)

- The reference is this project's own unreviewed draft, and the runs were judged in the same project that built it.
- Agreement is partly taught: the new skill states the rules 1.6.1 follows.
- Brief and skill changed together; a difference between iterations cannot be credited to one of them alone.
- Three attempts per agent is a small sample; small differences between agents are within the spread.
- Iterations 1–3: one attempt per model, so differences of a row or two are noise; isolated by folder, not
  sandboxed.
- Reasoning effort was not equal (Codex at its default `medium`, the others `high`; in iterations 4–5 Sonnet's
  `high` was probably not applied, see [Agents](BENCHMARK-details.md#agents)).
- Each transfer run was judged once, by one Codex judge.
- All caveats in full: [Caveats](BENCHMARK-details.md#caveats).

## Terms

| Term | Meaning |
|---|---|
| Pair | One source property with one target field, for example `sex → sex`. Only positive rows count. |
| Checklist pairs | Pairs whose target is an ERC000053 field (not an ENA core sample field). |
| Precision | Share of the run's pairs that the reference also has. |
| Recall | Share of the reference's pairs that the run has. |
| Predicate agreement | Among the pairs both have, the share with the same predicate. |
| Train / held-out pairs | A seeded split of the reference's pairs (`make_split.py`). The author who revised the skill before iterations 4–5 saw only the train pairs; held-out pairs test whether the skill carries over to rows its author never saw. |
| Exposed pair | A held-out pair whose decision the brief or the skill text gives away anyway (`exposure-criteria.md`, list `exposure-1.6.0.tsv`). Held-out scores are reported with and without them. |
| Transfer | Whether a run's `value_transformation` moves the right value from the right place for a test record. |
| Accepted extras | Pairs the skill's rules permit but the reference lacks (`accepted-extras-1.7.1.tsv`, 17 pairs). In "precision with accepted extras" they are left out of the count: neither right nor wrong. Derived from the skill's rules and approved by the project; no person has reviewed them. |
| Doubtful rows | Reference pairs found in at most 1 of 24 runs of iterations 5–6 (`doubtful-1.7.1.tsv`, 4 pairs). Recall is reported with and without them. |
| Fixed held-out set | 15 reference pairs that neither the brief nor the skill gives away (`fixed-heldout-1.7.1.tsv`), the same for iterations 5–7; the strict set has 4 (`fixed-heldout-1.7.1-strict.tsv`). |
| Pooled | Counts added over an agent's ok attempts first, then divided (used for the pass bar). |

## Open items

Everything left undecided after iteration 3. The status column is as of iteration 3; "Now" says what changed since.

| # | Item | Applies to | Status after iteration 3 | Decided by | Now |
|---|---|---|---|---|---|
| 1 | `project → project name`: relatedMatch (1.4.2) vs exactMatch (Sonnet, DeepSeek) or narrowMatch (Codex). | reference | open (learnings L20) | human reviewer | exactMatch since 1.4.3, by project decision (L20) |
| 2 | `anatomicalSystem → organism part`: relatedMatch, conditional (1.4.2) vs broadMatch (Sonnet). | reference | open | human reviewer | broadMatch, conditional, in 1.6.2 |
| 3 | Weak conditional rows (base 0.50–0.60) that the three strong runs leave out. | reference | open | human reviewer | the project chose to assert such rows (AGENTS.md, P10) |
| 4 | `developmentalStage → lifestage`: a value outside the 23 allowed values should go to the submitter. | reference | next version | curator | done in 1.6.2 |
| 5 | Set comment: weighted confidences can fall below 0.5; don't filter on 0.5. | reference | next version | curator | done in 1.6.2 |
| 6 | Whether the ENA sample-object fields (organism, title, alias) are a second set in scope; no run built one. | brief, scope | open (F7) | project | unchanged; two iteration-5 runs built one unasked |
| 7 | The rubric's coverage question (the fix for `anatomicalStructure → organism part`). | skill | changed, not re-tested | a further run | re-tested: broadMatch in 9 of 12 runs in each of iterations 4 and 5 (iteration 3: 1 of 4) |
| 8 | `fill_checklist.py`: notes are keyed by the answer cell; the error message should say so. | skill | open | maintainer | not checked here |
| 9 | `manifest.py add` refuses files outside `sources/`; the skill should say what to do with the workbook. | skill | open | maintainer | not checked here |
| 10 | No `object_source` convention for targets without term IRIs (such as ENA checklists). | skill | open | maintainer | not checked here |
| 11 | No guidance on the licence slot when no licence has been chosen. | skill | open | maintainer | not checked here |
| 12 | Tooling: timing without `.meta` relies on file birth times; `render` hard-codes the reference counts (35, 10, 60, 42); `diff_runs.py` keeps the first of two rows for the same pair without a warning. | benchmark | deferred (minor) | maintainer | not checked here |
| 13 | A person's review of the mapping. | reference | open, the largest gap | project | open: no row is person-reviewed (`review/review_record.md`) |
| 14 | Discuss the iteration 4–5 results and their caveats. | benchmark | – | project | the iteration-7 results and pass-bar outcome were reported to the project on 2026-12-10 and approved for publishing; no written discussion of iterations 4–6 |

## Reproduce

**What you need.** Python 3 with PyYAML. For new runs: Claude Code, Codex CLI and pi, each logged in, with the same
models (for pi, a provider named `bifrost` serving the two model ids; change them in `run_blind.sh` for another
provider), bubblewrap (`bwrap`) for `sandbox.sh`, and network access to the model APIs. Iterations without `.meta`
files need `stat -c %W`.

**Steps**, from the repository root. Logs stay outside `/tmp` (here `~/.cache/gbh-bench/iterN`). For iterations with
attempts, archive to `runs/iteration-N/attempt-K/<agent>` and add `--attempt K` to `benchmark.py`.

```bash
L=~/.cache/gbh-bench/iterN; B=skill-eval/blind-test; AGENTS="sonnet codex pi-qwen pi-deepseek"   # iteration 7: "sonnet codex pi-deepseek opus", later "codex-astra"

# 1. Run each agent in its own fresh /tmp/work-XXXXXXXX folder, inside sandbox.sh (5-35 min each).
for a in $AGENTS; do bash $B/run_blind.sh "$a" "$L" & done; wait
cat $L/*.meta                      # run folder, start, end, exit code, status, input hashes

# 2. Audit each log: paths outside the run folder, downloads, find /, sudo, package installs.
for a in $AGENTS; do python3 -I $B/audit_logs.py "$L/$a.jsonl" "$(sed -n 's/^dir=//p' $L/$a.meta)"; done

# 3. Archive the outputs (NOTES.md, SSSOM, curation, coverage report, RUN.meta; Codex's final message).
for a in $AGENTS; do bash $B/archive_run.sh "$a" "$L" "$B/runs/iteration-N/$a"; done

# 4. Compare each run with a reference (default 1.4.2; --ref 1.4.3 for iteration 4, --ref 1.6.1 for iteration 5, --ref 1.7.0 for 6, --ref 1.7.1 for 7).
mkdir -p $B/reports/iteration-N
for a in $AGENTS; do python3 -I $B/compare_blind.py "$B/runs/iteration-N/$a" "$a" --out "$B/reports/iteration-N/$a.md"; done

# 5. Numbers into benchmark.json, then the tables. collect needs the logs; rescore and render do not.
python3 -I $B/benchmark.py collect --iteration N --runs $B/runs/iteration-N --logs "$L" --meta
python3 -I $B/benchmark.py rescore --iteration 5 --attempt 1 --runs $B/runs/iteration-5/attempt-1 --refs 1.4.3,1.6.1 \
  --split "1.4.3=$B/split.tsv,1.6.1=$B/split-1.6.0.tsv" --exposure "1.6.1=$B/exposure-1.6.0.tsv"
python3 -I $B/benchmark.py render --out $B/benchmark_tables.md

# 6. Row-level diffs against the reference and against the agent's previous iteration M.
mkdir -p $B/diffs/iteration-N
for a in $AGENTS; do
  python3 -I $B/diff_runs.py reference "$B/runs/iteration-N/$a" --set checklist --old-name reference-1.4.2 \
    --new-name "$a-itN" --out "$B/diffs/iteration-N/${a}_vs_reference.checklist.diff.md"
  python3 -I $B/diff_runs.py "$B/runs/iteration-M/$a" "$B/runs/iteration-N/$a" --set checklist \
    --old-name "$a-itM" --new-name "$a-itN" --out "$B/diffs/iteration-N/${a}_itM_vs_itN.checklist.diff.md"
done

# 7. Transfer: judge one run (Codex, read-only), then score strict and lenient.
bash $B/judge_run.sh <run>.sssom.tsv $B/runs/iteration-N/judge/judge-<agent>-<K>.tsv
python3 -I $B/score_transfer.py --expected $B/fixtures/erc000053/expected.tsv \
  --lenient-separator "geographic location (region and locality),collected_by" $B/runs/iteration-N/judge/judge-*.tsv
# 8. One file per model for curation (iteration 7; see final-mappings/README.md). --out keeps the folder unchanged.
python3 -I $B/pick_final_mappings.py --iteration 7 --ref 1.7.1 --out /tmp/final-mappings-check
```

Use `--set core` as well when a run built the ENA core-field set. For attempts, step 4 reads
`runs/iteration-N/attempt-K/$a`, writes `reports/iteration-N/attempt-K/$a.md` and passes `"$a (iteration N, attempt K)"`
as the name. **Tested here** (2026-12-10): step 4 for all 12 iteration-5 runs (`--ref 1.6.1`; these made the
reports in `reports/iteration-5/`, and their pair counts match `benchmark.json`); step 7 `score_transfer.py` on the 12 iteration-5
judge files (the numbers above). 2026-12-09, in a temp folder:
step 4 on iteration-4 attempt-1 Codex (`--ref 1.4.3`, same report as committed); step 5 `rescore` for
iteration 5 attempt 1 (`benchmark.json` unchanged) and `render` (reproduces `benchmark_tables.md`); step 6 on
iteration-3 Codex (same diff); step 7 `score_transfer.py` on the iteration-5 judge files. Earlier, steps 3–6 on the
iteration-3 outputs. Steps 1 and 7's `judge_run.sh` call agents and were not re-run for this page.
`make_split.py` recreates the splits, e.g.
`python3 -I $B/make_split.py mapping/versions/1.6.0/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv --seed 20261209 --train 32 --out split.tsv`
(tested: identical to `split-1.6.0.tsv`).

Re-running step 1 will not give the same rows: the models are not deterministic, and hosted models change. Logs are
not committed (large, full transcripts); `benchmark.json` keeps the numbers taken from them. Iterations 1 and 2 had
no `.meta` files, so their times come from the log files' birth and last-write times.

## Tests and reviews of this benchmark

Tests (none calls a real agent): `python3 -I -m unittest discover -s skill-eval/blind-test -p 'test_*.py'` (116
tests, passed 2026-12-10), plus `bash` on `test_run_scripts.sh` and `test_judge_run.sh` (fakes) and
`test_sandbox.sh` (real `bwrap` probes); all three passed 2026-12-10.

Two independent read-only reviews (Claude Code, Sonnet) checked the iteration 1–3 write-up: the scripts and every
number, then the request counts and `archive_run.sh` against the real logs (Sonnet 20, Codex 24, Qwen 64, DeepSeek
75 requests in iteration 3, confirmed). Accepted and fixed from the first: Sonnet has three predicate differences, not two
(`anatomicalSystem → organism part`); Qwen's iteration-1 `find /` was bounded; the "outside paths" column counted
only home-folder paths and is now named so; `run_blind.sh` lost the log with a relative log folder (fixed, tested
with a stub agent); global agent configuration added to the limits of blindness; Codex score range and cost ratios
corrected. Fixed from the second: Codex `token_count` events without usage (rate-limit updates) no longer count as
requests; several Codex session files for one thread give a warning; `archive_run.sh` checks before it copies, so a
failure leaves no half-filled folder, and accepts a trailing slash in `.meta`. The deferred findings are
[open item 12](#open-items). The skill itself was reviewed 12 times: reviews 01–08 and 08b
(`skill-review-0N-*.md`: prompt, Codex or Claude report, triage); reviews 09 and 10, of which only the applied
changes are in the repository (`skill-review-09-diff.patch`, `skill-review-10-diff.patch`; their prompts, reports
and triage were not kept); and review 11, an independent re-check before iteration 7
(`skill-review-11-fable-recheck.md`; the project answered its findings).
