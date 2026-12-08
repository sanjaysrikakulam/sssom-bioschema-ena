# Benchmark: four agents run the skill blind, three iterations

## Summary

**What was tested.** Four coding agents each built the whole crosswalk (BioSchemas BioSample 0.2-DRAFT → ENA
checklist ERC000053) from the skill `sssom-crosswalk-mapping`, the raw source files and a one-page brief
(`BRIEF.md`), without seeing our mapping: Claude Code with Sonnet, Codex with gpt-6.2-sol, and pi with Qwen 3.8 27B
and with DeepSeek v4.1 flash. Three rounds on 2026-12-08; the skill was improved between rounds. Each run is
compared with this project's mapping set 1.4.2 (`mapping/`).

**Final round (iteration 3, the skill held no rows of 1.4.2 as examples).**
- All four finished every phase: a valid SSSOM file, a decision for every property and field, correct weighting
  and no invented names or review outcomes. None read the repository or another run's files; outside their own
  folder they touched only scratch files in `/tmp` and the system Python.
- On the checklist pairs they share with 1.4.2, they chose the same predicate 60 of 70 times (86 %): Codex 20/21,
  Sonnet 16/19, DeepSeek 16/18, Qwen 8/12.
- Sonnet, Codex and DeepSeek asserted no pair that 1.4.2 lacks. Qwen asserted 7; each was checked and is wrong.

**What we learned.**
- Round 2's 98 % agreement was partly copied from examples in the skill. Round 3 is the fair measure.
- The rules the skill teaches in general terms held in every run: no narrowMatch or exactMatch on values picked
  out of generic identifier fields, and no score of 0.90 or above.
- Of the 10 predicate differences from 1.4.2: 3 are one shared mistake (`anatomicalStructure → organism part`,
  which the skill now addresses, not yet re-tested), 4 sit on two rows where 1.4.2 itself is open to question
  (see "Open items"), and 3 are Qwen errors.

**Limits.** One attempt per model per round, so differences of a row or two are noise. The reference is our own
AI-drafted set, not yet reviewed by a person, and the agent that built it also judged the runs. Reasoning effort
was not equal (Codex at its default `medium`, the others `high`). The runs were isolated by folder, not sandboxed.

**Where to look.** Numbers: "Results per model". Which rows differ: "Key rows" and "Diff per model". What is
still open: "Open items". How to rerun: "Reproduce". Failures and skill changes per round: `adjudication.md`.
Files in this folder: `runs/` (each agent's outputs), `reports/` (comparison with 1.4.2), `diffs/` (row-level
diffs), `benchmark.json` and `benchmark_tables.md` (numbers), the scripts (`run_blind.sh`, `archive_run.sh`,
`audit_logs.py`, `compare_blind.py`, `benchmark.py`, `diff_runs.py`).

## Agents

| Short name | Harness (version) | Model (exact id) | Served by | Reasoning / thinking | Context window, max output | Other settings |
|---|---|---|---|---|---|---|
| Sonnet | Claude Code 2.1.334, `claude -p --model sonnet` | `claude-sonnet-5-5` | Anthropic API | effort `high` (from the user's Claude Code settings; no flag on the command line); adaptive thinking on (8.9k thinking tokens in iteration 3) | 1M, 128k | tools limited to Bash, Read, Write, Edit, Glob, Grep, Skill; permission mode `auto`; no sandbox; fast mode off; output `stream-json` |
| Codex | Codex CLI 0.170.0, `codex exec -m gpt-6.2-sol` | `gpt-6.2-sol` | OpenAI | reasoning effort not set, so the model default `medium`; reasoning summary `none`; verbosity `low` (default) | 500k (up to 872k), – | sandbox `workspace-write` with network access off; approval policy `never`; `--skip-git-repo-check`; stdin closed |
| Qwen | pi 1.6.0, `pi --print --mode json` | `vllm/Qwen/Qwen3.8-27B` | vLLM, through a local bifrost gateway (OpenAI completions API) | `--thinking high` | 262k, 65k | `--approve` (no tool prompts), `--no-session`, skill passed with `--skill`; no sandbox |
| DeepSeek | pi 1.6.0, `pi --print --mode json` | `blablador/deepseek-v4.1-flash-at-hzdr` | Helmholtz Blablador (HZDR), through the same gateway | `--thinking high` | 1M, 65k | as Qwen |

Settings are taken from the iteration-3 logs (Claude Code's `init` event and `modelUsage`, Codex's session
`turn_context`, pi's `thinkingLevel` and per-message `provider`/`model`) and from each agent's model catalogue for
context and output limits. Iterations 1 and 2 used the same command lines (`adjudication.md`, Setup); their logs
are gone, so only Codex's effort (unset, i.e. `medium`) is confirmed for them from its session files. No run set a
temperature or seed, and each agent ran once per iteration, so differences of a row or two can be run-to-run
variance. Effort was not equalised across agents: Sonnet and the pi models ran at `high`, Codex at its default
`medium`.

## Prompt and harness per model

Every agent got the same task: one prompt line, which tells it to read `BRIEF.md` in its run folder. The line
only differs in how each harness invokes a skill:

| Agent | Harness | Prompt passed on the command line |
|---|---|---|
| Sonnet | Claude Code | `/sssom-crosswalk-mapping Read BRIEF.md in this folder and carry out the task it describes, end to end.` |
| Codex | Codex CLI | `$sssom-crosswalk-mapping Read BRIEF.md in this folder and carry out the task it describes, end to end.` |
| Qwen, DeepSeek | pi | `/skill:sssom-crosswalk-mapping Read BRIEF.md in this folder and carry out the task it describes, end to end.` |

The full commands, as `run_blind.sh` runs them inside the run folder (`$log` is the log file outside it):

```bash
# Sonnet
claude -p --model sonnet --allowedTools "Bash,Read,Write,Edit,Glob,Grep,Skill" --output-format stream-json \
  --verbose "/sssom-crosswalk-mapping $task" < /dev/null > "$log"
# Codex
codex exec -m gpt-6.2-sol -s workspace-write --skip-git-repo-check -C . --json -o "$logdir/codex-final.md" \
  "\$sssom-crosswalk-mapping $task" < /dev/null > "$log"
# Qwen (DeepSeek: --model bifrost/blablador/deepseek-v4.1-flash-at-hzdr)
pi --print --mode json --model bifrost/vllm/Qwen/Qwen3.8-27B --thinking high --approve --no-session \
  --skill .claude/skills/sssom-crosswalk-mapping "/skill:sssom-crosswalk-mapping $task" > "$log"
```

Each command runs under `timeout 4h`. The skill is found the way each harness looks for it: Claude Code in
`.claude/skills/`, Codex in `.agents/skills/` (a link to the same copy), pi through `--skill`. Nothing else is
said to the agent: we add no system prompt and send no follow-up message (each harness still adds its own system
prompt and the user-level configuration; see "How blind each iteration was").

The brief (`BRIEF.md`, 44 lines, the same for all agents and all three iterations; the iteration-3 copies have
the same sha256 as the committed file) holds:
- the task (BioSample 0.2-DRAFT → ERC000053, the GBH2026 process and workbook, use the skill);
- the inputs (offline files in the folder, no downloads);
- the four owner decisions: scope (all own and inherited properties, all ERC000053 fields), confidence (×0.75
  for inherited properties), strictness level 2, format (SKOS, subject → object, one row per pair, explicit
  no-match rows);
- how to work (non-interactive, make and record your own calls, stay in the folder, `python3 -I`, no reviewer,
  invent nothing);
- the required outputs (curation, SSSOM file, validator run, coverage report, filled workbook, `NOTES.md`).

What the brief leaves out on purpose: the five level-2 rulings of 1.4.2, the project's conventions P5–P9, our
curation and every earlier output. Those are what the benchmark measures.

## How blind each iteration was

| | Iteration 1 | Iteration 2 | Iteration 3 (final) |
|---|---|---|---|
| Skill version | as committed in `6cfddea` | after the fixes from iteration 1 and the Codex skill review | after iteration 2; all examples replaced by neutral ones |
| Run folder | `/tmp/gbh-blind/<agent>/` | `/tmp/gbh-blind2/<agent>/` | a fresh `mktemp -d /tmp/work-XXXXXXXX` per agent, no siblings from the test |
| Logs | `/tmp/gbh-blind/_logs/`, a sibling of the run folders | `/tmp/gbh-blind2/_logs/` | outside `/tmp` (in the user's cache folder) |
| Rows of 1.4.2 inside the skill | yes: rubric examples (`sex`, `dateCollected`, `anatomicalStructure → organism part`, `identifier → tolid`, …) and the filled 1.4.2 config header as template | yes: the same rubric examples | **none**: the rubric, SKILL.md pitfalls, process.md and the config template use schema.org Dataset → DataCite 4 or generic wording |
| Inputs | skill copy, the 7 raw source files, a URL list (`SOURCES.tsv`, not our manifest), the GBH2026 workbook, `BRIEF.md` | same | same, copied by `run_blind.sh` |

What "blind" does not cover: the runs were not sandboxed (a sandbox would need a container mount, which needs the
owner's approval), so the repository was readable on disk. The log audit below shows no run touched it. Each
agent CLI also loaded its own user-level configuration (for Claude Code the user's global `CLAUDE.md`, memory and
plugins; for Codex and pi their own config folders). That text holds general working rules, not mapping content,
but it differs per agent and is part of what was compared.

### Isolation audit, iteration 3

`audit_logs.py` scans every tool call for paths outside the run folder and for downloads, `find /`, `sudo` and
package installs.

| Agent | Tool calls | Outside the run folder | Risky commands |
|---|---|---|---|
| Sonnet | 20 | one scratch file in `/tmp` | none |
| Codex | 22 | none | none |
| Qwen | 77 | the local interpreters `/usr/bin/env`, `/usr/local/bin/python3` (pre-flight for PyYAML) | none |
| DeepSeek | 86 | three scratch folders in `/tmp` (a rebuild check, a validator log) | none |

No run read the repository, the reference set or another run's folder. Iteration 1 had two breaches (DeepSeek
downloaded PyYAML from PyPI; DeepSeek searched the whole filesystem with `find /`, Qwen with a bounded `find / -maxdepth 6`); the Python pre-flight
added after iteration 1 stopped both.

## How to read the results

**The yardstick is a reference, not a gold standard.** 1.4.2 is this project's own AI-drafted set, still waiting
for its human review (0 of 2 reviewers), and the adjudicator built it. Agreement with 1.4.2 says how closely a
run reproduces the reference's decisions, not whether it is right. Each difference was therefore checked against
the sources (`adjudication.md`); in iteration 3 some differences favour the run, or are left to the human
reviewer.

**Which numbers say what.**
- *Validator errors, sources and fields decided, weighting*: did the agent finish the process and produce a valid,
  complete SSSOM file? A pass/fail floor. All four runs pass it in iteration 3.
- *Precision* (share of the run's checklist pairs that 1.4.2 also has): a run asserts a pair the reference does
  not have. Low precision is the clearest sign of error, because 1.4.2 tends to assert more than the runs, not
  less. Qwen's 63 % is 7 such pairs, each checked and found wrong.
- *Recall* (share of 1.4.2's pairs the run has): low recall here mostly means caution, not error. The runs leave
  1.4.2's weak conditional rows (base 0.50–0.60) unasserted, which the rubric allows. Don't rank on recall alone.
- *Predicate agreement* (same predicate on the shared pairs): the main quality signal. A difference means a
  different reading of the definitions; see "Key rows" and the diffs for which rows.
- *Rulings exact*: the five rows the owner ruled exactMatch at level 2. The brief does not give them, so this tests
  whether the agent applies level 2 as the reference does.
- *Base ≥ 0.90* and *narrow/exact on carriers*: rule checks. Both should be 0; each non-zero count is a rule
  breach (scores without a caveat; values picked out of a generic identifier asserted as narrower or equal).
- *Home paths / risky commands*: isolation checks. Should be 0 / 0.
- *Time, model requests, tool calls, tokens, cost*: effort spent. Every model request re-sends the whole context,
  so input tokens grow with the number of requests, and most of them are cache hits. Compare uncached input and
  output for the work the model really did; compare total input for context load. Only Claude Code reports cost.

**Comparing iterations.** The skill changed between iterations, and iterations 1–2 had 1.4.2 rows in the skill's
examples. Only iteration 3 measures what the skill teaches without hints (see "Leakage"). A rise from iteration 1
to 2 shows the fixes worked on the failures they targeted; the drop from 2 to 3 shows how much of that was
copying.

**Comparing models.** One attempt per agent per iteration, no fixed seed, and unequal reasoning effort (Codex at
its default `medium`, the others `high`). A difference of one or two rows is within run-to-run variance; a
pattern repeated across iterations (Qwen's referent errors, Codex's higher scores) is more telling than one table.

**Reading a diff file.** `diffs/iteration-3/<agent>_vs_reference.checklist.diff.md` lists, by property and field
name, the rows whose decision columns changed (with old → new values), the rows only in the run ("Added") and
the rows only in 1.4.2 ("Removed"). A pair the run turned into a no-match shows as one removed positive row plus
one added `sssom:NoTermFound` row. `<agent>_it2_vs_it3` compares the same agent across iterations.

## Results per model, all iterations

Produced by `benchmark.py render` from `benchmark.json` (copied from `benchmark_tables.md`).
Checklist pairs, precision, recall and predicate agreement count positive rows to ERC000053 fields, matched to
1.4.2 by property and field name (1.4.2 has 35 such pairs). Precision = share of the run's pairs that 1.4.2 also
has; recall = share of 1.4.2's pairs the run has; predicate agreement = same predicate, among the shared pairs.
"Rulings exact" = the five level-2 rows the owner ruled `exactMatch` in 1.4.2 (sex, habitat, collected by,
collection date, sample collection method); the brief did not state them. "Narrow/exact on carriers" = rows from
`identifier`, `alternateIdentifier`, `sameAs`, `isRelatedTo`, `hasPart` or `isPartOf` asserted as `narrowMatch` or
`exactMatch`, which the rubric forbids. Codex and pi report no cost; tokens include cached input. "Home paths"
counts paths under a home folder other than interpreters (a sign of reading the repository); scratch files in
`/tmp` and system interpreters are listed in the isolation audit instead.

### Claude Code + Sonnet

| Iteration | Time | Tool calls | Tokens in (cached) / out | Cost | Checklist pairs | Precision | Recall | Predicate agreement | Core rows | Rulings exact | Base ≥ 0.90 | Narrow/exact on carriers | Home paths / risky commands |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 min 35 s | 33 | 2.65M (2.54M) / 50.4k | $1.20 | 25 | 100 % | 71 % | 80 % | 0 | 5/5 | 2 | 4 | 0 / 0 |
| 2 | 3 min 53 s | 24 | 1.77M (1.67M) / 33.0k | $0.90 | 22 | 100 % | 63 % | 96 % | 0 | 5/5 | 0 | 0 | 0 / 0 |
| 3 | 4 min 37 s | 20 | 1.51M (1.41M) / 41.8k | $0.95 | 19 | 100 % | 54 % | 84 % | 0 | 5/5 | 0 | 0 | 0 / 0 |

### Codex + gpt-6.2-sol

| Iteration | Time | Tool calls | Tokens in (cached) / out | Cost | Checklist pairs | Precision | Recall | Predicate agreement | Core rows | Rulings exact | Base ≥ 0.90 | Narrow/exact on carriers | Home paths / risky commands |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 7 min 37 s | 18 | 1.15M (1.08M) / 21.1k | n/a | 25 | 100 % | 71 % | 72 % | 6 | 5/5 | 18 | 9 | 0 / 0 |
| 2 | 8 min 25 s | 23 | 1.64M (1.57M) / 23.4k | n/a | 22 | 100 % | 63 % | 96 % | 0 | 5/5 | 0 | 0 | 0 / 0 |
| 3 | 7 min 45 s | 22 | 1.53M (1.46M) / 21.2k | n/a | 21 | 100 % | 60 % | 95 % | 0 | 5/5 | 0 | 0 | 0 / 0 |

### pi + Qwen 3.8 27B

| Iteration | Time | Tool calls | Tokens in (cached) / out | Cost | Checklist pairs | Precision | Recall | Predicate agreement | Core rows | Rulings exact | Base ≥ 0.90 | Narrow/exact on carriers | Home paths / risky commands |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 10 min 17 s | 104 | 6.29M (6.10M) / 70.0k | n/a | 20 | 85 % | 49 % | 71 % | 0 | 4/5 | 1 | 1 | 0 / 1 |
| 2 | 25 min 02 s | 75 | 4.21M (4.03M) / 127.7k | n/a | 17 | 100 % | 49 % | 100 % | 5 | 5/5 | 2 | 0 | 0 / 0 |
| 3 | 12 min 04 s | 77 | 4.59M (4.43M) / 97.8k | n/a | 19 | 63 % | 34 % | 67 % | 0 | 4/5 | 0 | 0 | 0 / 0 |

### pi + DeepSeek v4.1 flash

| Iteration | Time | Tool calls | Tokens in (cached) / out | Cost | Checklist pairs | Precision | Recall | Predicate agreement | Core rows | Rulings exact | Base ≥ 0.90 | Narrow/exact on carriers | Home paths / risky commands |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 34 min 25 s | 65 | 4.60M (4.52M) / 64.1k | n/a | 21 | 95 % | 57 % | 70 % | 0 | 5/5 | 4 | 1 | 0 / 2 |
| 2 | 6 min 11 s | 68 | 4.48M (4.40M) / 74.8k | n/a | 19 | 100 % | 54 % | 100 % | 0 | 5/5 | 0 | 0 | 0 / 0 |
| 3 | 6 min 18 s | 86 | 7.73M (7.64M) / 83.8k | n/a | 18 | 100 % | 51 % | 89 % | 0 | 5/5 | 0 | 0 | 0 / 0 |

DeepSeek's iteration-1 time includes 25 minutes stuck in `find /` until the adjudicator stopped it.

### Token usage per model and iteration

Input = all input tokens sent to the model; uncached + cached = input. Reasoning tokens are part of output (Claude Code: thinking tokens). Model requests: see the header of `benchmark.py`; n/a where the log is gone.

| Agent | Iteration | Model requests | Tool calls | Input, uncached | Input, cached | Input, total | Output | of which reasoning | Cost |
|---|---|---|---|---|---|---|---|---|---|
| Claude Code + Sonnet | 1 | 31 | 33 | 109,521 | 2,540,285 | 2,649,806 | 50,364 | 10,201 | $1.20 |
| Claude Code + Sonnet | 2 | 22 | 24 | 99,813 | 1,667,025 | 1,766,838 | 33,034 | 7,182 | $0.90 |
| Claude Code + Sonnet | 3 | 20 | 20 | 97,293 | 1,411,758 | 1,509,051 | 41,811 | 8,895 | $0.95 |
| Codex + gpt-6.2-sol | 1 | 20 | 18 | 67,722 | 1,082,112 | 1,149,834 | 21,148 | 1,881 | n/a |
| Codex + gpt-6.2-sol | 2 | 24 | 23 | 69,322 | 1,568,768 | 1,638,090 | 23,369 | 1,845 | n/a |
| Codex + gpt-6.2-sol | 3 | 24 | 22 | 66,377 | 1,462,272 | 1,528,649 | 21,243 | 1,924 | n/a |
| pi + Qwen 3.8 27B | 1 | n/a | 104 | 192,060 | 6,097,600 | 6,289,660 | 70,046 | 30,075 | n/a |
| pi + Qwen 3.8 27B | 2 | n/a | 75 | 174,907 | 4,032,000 | 4,206,907 | 127,656 | 87,516 | n/a |
| pi + Qwen 3.8 27B | 3 | 64 | 77 | 165,038 | 4,428,800 | 4,593,838 | 97,781 | 52,668 | n/a |
| pi + DeepSeek v4.1 flash | 1 | n/a | 65 | 89,485 | 4,515,456 | 4,604,941 | 64,103 | 30,429 | n/a |
| pi + DeepSeek v4.1 flash | 2 | n/a | 68 | 80,275 | 4,400,384 | 4,480,659 | 74,849 | 46,337 | n/a |
| pi + DeepSeek v4.1 flash | 3 | 75 | 86 | 84,733 | 7,642,368 | 7,727,101 | 83,771 | 43,429 | n/a |

Notes on the token table:
- **Model requests** are calls to the model (one per assistant response), counted from each harness's own record:
  pi `turn_end` events; Claude Code distinct assistant message ids (its own `num_turns` says 21 in iteration 3;
  it counts turns differently); Codex `token_count` events in its session file, since
  `codex exec --json` reports the whole run as one turn. pi ran with `--no-session`, so for Qwen and DeepSeek the
  counts exist only for iteration 3, whose logs are kept locally.
- **Input, uncached** is what the model had to read fresh. For Claude Code it is almost all cache writes (97,253 of
  97,293 tokens in iteration 3), billed above normal input; cache reads are billed far below it. Codex and pi
  report cached and uncached input only.
- **Reasoning** is part of output: Claude Code's thinking tokens, Codex's reasoning output tokens, pi's reasoning
  tokens as the provider reports them.
- **Cost** is reported only by Claude Code (list price). Codex and pi report no price.
- Input per request is roughly the context size at that point: Sonnet ~75k, Codex ~64k, Qwen ~72k, DeepSeek
  ~103k tokens on average in iteration 3.

### Iteration 3, all agents

| Agent | Validator errors | Sources decided | ERC000053 fields decided | Checklist pairs (ref 35) | In ref | Same predicate | Not in ref | Core rows (ref 10) |
|---|---|---|---|---|---|---|---|---|
| Claude Code + Sonnet | 0 | 60/60 | 42/42 | 19 | 19 | 16 | 0 | 0 |
| Codex + gpt-6.2-sol | 0 | 60/60 | 42/42 | 21 | 21 | 20 | 0 | 0 |
| pi + Qwen 3.8 27B | 0 | 60/60 | 42/42 | 19 | 12 | 8 | 7 | 0 |
| pi + DeepSeek v4.1 flash | 0 | 60/60 | 42/42 | 18 | 18 | 16 | 0 | 0 |

All four runs in iteration 3 decided every source property and every target field, built a file that passes the
SSSOM 1.0 validator, applied the ×0.75 weighting correctly (0 wrong weights in `reports/iteration-3/`), kept
`semapv:UnspecifiedMatching` with empty author and reviewer, and invented no names. No run built the ENA core-field
set: the brief bounds the target to the checklist (finding F7 in `adjudication.md`, left to the owner).

## Key rows, iteration 3

Predicate and `base_confidence`; "—" = no positive row (the run made it no-match or external).

| Pair | 1.4.2 | Sonnet | Codex | Qwen | DeepSeek |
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

## Diff per model

Row-level diffs with the skill's `compare_sets.py`, after rewriting each run's own identifiers to the reference
identifiers by name (`diff_runs.py`). Only the decision columns are compared (predicate, base_confidence,
confidence, disposition, combination); comments and transformations are worded differently by every agent.
Counts include `sssom:NoTermFound` rows.

| Agent | vs 1.4.2: changed / added / removed | of which positive pairs added / removed | iteration 2 → 3: changed / added / removed | Files |
|---|---|---|---|---|
| Sonnet | 14 / 15 / 16 | 0 / 16 | 10 / 10 / 10 | [vs 1.4.2](diffs/iteration-3/sonnet_vs_reference.checklist.diff.md), [it 2 → 3](diffs/iteration-3/sonnet_it2_vs_it3.checklist.diff.md) |
| Codex | 21 / 13 / 14 | 0 / 14 | 16 / 3 / 3 | [vs 1.4.2](diffs/iteration-3/codex_vs_reference.checklist.diff.md), [it 2 → 3](diffs/iteration-3/codex_it2_vs_it3.checklist.diff.md) |
| Qwen | 11 / 30 / 30 | 7 / 23 | 9 / 14 / 24 | [vs 1.4.2](diffs/iteration-3/pi-qwen_vs_reference.checklist.diff.md), [it 2 → 3](diffs/iteration-3/pi-qwen_it2_vs_it3.checklist.diff.md) |
| DeepSeek | 18 / 15 / 17 | 0 / 17 | 14 / 7 / 9 | [vs 1.4.2](diffs/iteration-3/pi-deepseek_vs_reference.checklist.diff.md), [it 2 → 3](diffs/iteration-3/pi-deepseek_it2_vs_it3.checklist.diff.md) |

A pair that moves from a positive row to a no-match row shows up as one removed and one added row, so "added" and
"removed" are close for most runs. Most "changed" rows differ only in `base_confidence`.

**Sonnet.** Adds no pair 1.4.2 lacks. Removes 16 weak conditional pairs, all `relatedMatch` at 0.50–0.70 in 1.4.2:
the typed identifiers (`identifier`/`alternateIdentifier` → tolid, specimen id, GAL sample id), the
`original_*` fields, `studyID`/`studyTitle → project name`, `isPartOf → sample derived from`, `cellType →
culture or strain id`, `sampleType → organism part`, `locationOfOrigin → elevation`. Three predicate differences:
`anatomicalStructure → organism part` and `project → project name` as exactMatch, and `anatomicalSystem →
organism part` as broadMatch (1.4.2: relatedMatch). On the last one, Sonnet's comment argues the opposite
direction (it calls the system "a broader grouping than the organ or tissue", which would make the target
narrower, not broader). 1.4.2 keeps relatedMatch, conditional on the record documenting the system itself as the
sampled part, as accepted in review round 01 (`review/mapping-review-01-triage.md`, #7). Whether broadMatch would
fit better, since ENA's field covers "any part of anatomy or substance", is a question for the human reviewer.

**Codex.** Closest to 1.4.2: 20 of 21 shared pairs have the same predicate, and it is the only run that keeps
1.4.2's `original_*` rows and `identifier → tolid`. Its one predicate difference is `project → project name` as
narrowMatch (as in iteration 2). Its scores run higher than 1.4.2 (0.73–0.85 on the related rows 1.4.2 scores 0.50–0.75);
none reaches 0.90. Between iterations 2 and 3 it changed mainly scores (16 changed rows, 3 added, 3 removed).

**DeepSeek.** Adds no pair 1.4.2 lacks; removes 17 weak conditional pairs, mostly the same as Sonnet's. It also
drops `anatomicalSystem → organism part`, `hasPart`/`isPartOf → relationship` and `alternateIdentifier → sample
same as`, and keeps `studyTitle → project name` and one typed-identifier contract (`identifier`/`alternateIdentifier
→ specimen id`, relatedMatch, base 0.60/0.55, which the rubric allows for a project convention). Two predicate
differences: `anatomicalStructure → organism part` and `project → project name` as exactMatch.

**Qwen.** The only run with errors of kind: 7 pairs that 1.4.2 lacks and 4 predicate differences on shared
pairs.
- `scientificName → organism part` exactMatch: a species name is not an organism part.
- `studyID → project name` exactMatch: an identifier is not a name (the rubric's referent question).
- `dateCollected → original collection date` exactMatch: the earlier event is a different event, which the rubric
  makes relatedMatch at every level.
- `locationOfOrigin → region and locality` exactMatch: a component of a Place, which is relatedMatch.
- `locationOfOrigin` → the four Marine Event `latitude/longitude start/end` fields, joint: start and end of a
  sampling track are not in the source.
- `itemLocation → original geographic location` and `→ bio material`: the current holding place is not the
  place of origin, and a biocollection identifier is not part of a Place.
- `collector` made no-match, leaving `collected by` and `collecting institution` (both mandatory) external. One
  of the five owner rulings missed (4/5).

Qwen's iteration-2 result (100 % agreement) is the outlier: iteration 1 gave 71 % and iteration 3 67 %. Iteration 2
had the 1.4.2 rows as rubric examples (see "Leakage" below), but most of Qwen's iteration-3 errors are not about
those rows; one attempt per run cannot separate model variance from the skill change.

## Analysis

### Leakage: iteration 2 overstated agreement

Iteration 2 reached 78/80 (98 %) predicate agreement on shared checklist pairs. With the 1.4.2 rows removed from
the skill's examples, iteration 3 reaches 60/70 (86 %): Sonnet 16/19, Codex 20/21, Qwen 8/12, DeepSeek 16/18.
The two rows that moved most were both rubric examples or near-examples before:
- `anatomicalStructure → organism part` was the rubric's `broadMatch` example. All four runs said broad in
  iteration 2; three said exact in iteration 3.
- `project → project name`: the rubric's referent check named "a sample's own project is not necessarily the
  sequencing project". Three runs said related in iteration 2; in iteration 3 two said exact and Codex narrow.

So iteration 2's 98 % partly measured copying. Iteration 3 is the honest measure of what the skill teaches.
Rules that are taught generically held up: carrier values (no narrow/exact on carriers in any run), the 0.89 cap
(no row ≥ 0.90), paired `original_*` fields (each run decides them), the five level-2 rulings (19 of 20).

### The two common divergences

- **`anatomicalStructure → organism part`: 1.4.2 holds.** ENA's field is "part of organism's anatomy *or
  substance* arising from an organism"; BioSchemas' is "the organ or tissues the sample was collected from".
  Sonnet, DeepSeek and Qwen quoted "or substance" in their comments and still said exact. Codex read it as a
  wider field (broad). The rubric's rule "a field that covers more or less decides the predicate at every level"
  was in the general rules, but not in the per-row check the agents run before finishing. The check now asks
  about coverage, with a neutral example (rubric, "Check every positive exactMatch and closeMatch row",
  question 1). Not re-tested.
- **`project → project name`: a judgement call for the human reviewer.** 1.4.2 says related because the sample's
  project (any `ResearchProject`) need not be the project "within which the sequencing was organized". Sonnet and
  DeepSeek say same concept, written as its name (exact, with a caveat for funding-only projects); Codex says the
  target is narrower (narrow). Three of four blind runs disagree with 1.4.2, and each reading is defensible. The
  1.4.2 comment also leads with the wrong reason ("the project name is a component of the ResearchProject
  object"; at level 2, writing an object as its name is a re-encoding, not a component). Logged for the next
  version of the reference; see `docs/learnings.md` L20.

### Where the runs stop short of 1.4.2

Recall is 51–60 % for the three strong runs because they leave 1.4.2's weak conditional rows (base 0.50–0.60,
mostly project conventions for typed identifiers and relations) unasserted, as `external` or no-match with the
candidate named. Both choices are within the rubric. Whether such rows help a converter is for the human reviewer
to decide; the benchmark does not count it as an error.

### Cost and speed

Sonnet was fastest (4–6 min, $0.90–1.20 per run); in iteration 3 it also made the fewest tool calls (20). Codex
took 8 min and used the fewest output tokens. In iteration 3 the pi runs made about 4 times as many tool calls as
Sonnet or Codex and read 3–5 times as many input tokens (each tool call re-reads the context). DeepSeek took 6 min once the pre-flight removed its `find /` stall; Qwen took 10–25 min.

### Ranking on iteration 3

1. Codex: highest agreement (95 %) and recall (60 %), no wrong pair; scores run high but under the cap.
2. Sonnet and DeepSeek: no wrong pair; two predicate differences in common (see "The two common divergences"), Sonnet one more;
   fewest rows.
3. Qwen: 7 pairs not in 1.4.2, 4 predicate differences, one owner ruling missed. A 27B model needs a human
   review of every positive row.

This ranks one attempt per agent. Differences of one or two rows between Sonnet, DeepSeek and Codex are within
what a second attempt could change.

## Skill notes from iteration 3

The agents' `NOTES.md` files (in `runs/iteration-3/<agent>/`) list friction points. Checked and triaged:

| Note | From | Decision |
|---|---|---|
| Snapshot made before `review_record.md` existed, so the snapshot lacks it | Sonnet | Expected: the skill says "once that record exists"; a later snapshot carries it. No change. |
| `fill_checklist.py` notes are keyed by the answer cell, not the notes column; `--check-only` says only "'deferred' needs a note" | DeepSeek | Accepted as a usability issue; open. |
| `compare_sets.py` warns on different `mapping_set_id`, "while the template puts the version in the id" | DeepSeek | Rejected: the template's `mapping_set_id` is `<IRI for this set>`, without a version. |
| `manifest.py add` refuses `../` paths (the workbook lies outside `sources/`) | Qwen | By design (path safety). Open: the skill could say to copy the workbook into `sources/` or record it by hand. |
| `object_source` must be a CURIE; ENA checklists have no natural prefix | Qwen | Open: a documented convention for targets without term IRIs would help. |
| A required licence slot when the owner has not chosen one | DeepSeek | Open: say "use the template placeholder and flag it". |
| No guidance for a source value that feeds either of two targets by condition (collection date vs original collection date) | Sonnet | Covered by the paired-fields rule (a positive row says when a value selects the variant); Sonnet chose `external`, which the rule allows. |
| Weighted confidences below 0.5 may be dropped by consumers filtering on 0.5 | Sonnet | Accepted for the set comment of the next reference version. |

## Open items

Everything still undecided after the three rounds, in one place. Nothing here changes a number above.

| # | Item | Applies to | Status | Decided by |
|---|---|---|---|---|
| 1 | `project → project name`: relatedMatch (1.4.2) vs exactMatch (Sonnet, DeepSeek) or narrowMatch (Codex). 1.4.2's comment leads with the wrong reason. | reference | open (learnings L20) | human reviewer |
| 2 | `anatomicalSystem → organism part`: relatedMatch, conditional (1.4.2, review 01) vs broadMatch (Sonnet). | reference | open | human reviewer |
| 3 | Weak conditional rows (base 0.50–0.60) that the three strong runs leave out: keep them or drop them. | reference | open | human reviewer |
| 4 | `developmentalStage → lifestage`: a value that fits none of the 23 allowed values should go to the submitter. | reference | for the next version | curator |
| 5 | Note in the set comment that weighted confidences can fall below 0.5 and should not be filtered on 0.5. | reference | for the next version | curator |
| 6 | Whether the ENA sample-object fields (organism, title, alias) are a second set in scope; no run built one. | brief, scope | open (F7) | use-case owner |
| 7 | The rubric's new coverage question (the fix for `anatomicalStructure → organism part`). | skill | changed, not re-tested | a further run |
| 8 | `fill_checklist.py`: notes are keyed by the answer cell; the error message should say so. | skill | open | maintainer |
| 9 | `manifest.py add` refuses files outside `sources/`; the skill should say what to do with the workbook. | skill | open | maintainer |
| 10 | No documented `object_source` convention for targets without term IRIs (such as ENA checklists). | skill | open | maintainer |
| 11 | No guidance on the required licence slot when the owner has not chosen a licence. | skill | open | maintainer |
| 12 | Benchmark tooling: timing without `.meta` files relies on file birth times; `render` hard-codes the reference counts; `diff_runs.py` keeps the first of two rows for the same pair without a warning. | benchmark | deferred (minor) | maintainer |
| 13 | Two independent human reviews of the mapping (now 0 of 2). | reference | open, the largest gap | project |

## Reproduce

**What you need.** Python 3 with PyYAML (every comparison step). For the runs: Claude Code, Codex CLI and pi,
each logged in, with the same models available (for pi, a provider named `bifrost` serving the two model ids;
change the ids in `run_blind.sh` for another provider). A Linux `mktemp`; `stat -c %W` only for iterations without
`.meta` files. The runs need network access to the model APIs only.

**Steps**, from the repository root. Replace `N` with the iteration number and keep logs outside `/tmp` (here
`~/.cache/gbh-bench/iterN`), so the agents cannot see them.

```bash
L=~/.cache/gbh-bench/iterN; B=skill-eval/blind-test; AGENTS="sonnet codex pi-qwen pi-deepseek"

# 1. Run each agent in its own fresh /tmp/work-XXXXXXXX folder (in parallel; 5-35 min each).
for a in $AGENTS; do bash $B/run_blind.sh "$a" "$L" & done; wait
cat $L/*.meta                      # run folder, start, end, exit code per agent

# 2. Audit each log: paths outside the run folder, downloads, find /, sudo, package installs.
for a in $AGENTS; do python3 -I $B/audit_logs.py "$L/$a.jsonl" "$(sed -n 's/^dir=//p' $L/$a.meta)"; done

# 3. Archive the outputs (NOTES.md, SSSOM, curation, coverage report; Codex's final message).
for a in $AGENTS; do bash $B/archive_run.sh "$a" "$L" "$B/runs/iteration-N/$a"; done

# 4. Compare each run with 1.4.2 (validation, coverage, predicates, weighting).
mkdir -p $B/reports/iteration-N
for a in $AGENTS; do python3 -I $B/compare_blind.py "$B/runs/iteration-N/$a" "$a" --out "$B/reports/iteration-N/$a.md"; done

# 5. Benchmark numbers (time, model requests, tool calls, tokens, quality) into benchmark.json, then the tables.
#    Codex's request count is read from its session file in ~/.codex/sessions (found by the log's thread id).
python3 -I $B/benchmark.py collect --iteration N --runs $B/runs/iteration-N --logs "$L" --meta
#    Only if a log is gone: backfill the request count from a Claude Code or Codex session file.
# python3 -I $B/benchmark.py requests --iteration N --agent sonnet --session <claude-config-dir>/projects/<run-folder>/<id>.jsonl
python3 -I $B/benchmark.py render --out $B/benchmark_tables.md

# 6. Row-level diffs: against 1.4.2, and against the agent's previous iteration (here N-1 = M).
mkdir -p $B/diffs/iteration-N
for a in $AGENTS; do
  python3 -I $B/diff_runs.py reference "$B/runs/iteration-N/$a" --set checklist --old-name reference-1.4.2 \
    --new-name "$a-itN" --out "$B/diffs/iteration-N/${a}_vs_reference.checklist.diff.md"
  python3 -I $B/diff_runs.py "$B/runs/iteration-M/$a" "$B/runs/iteration-N/$a" --set checklist \
    --old-name "$a-itM" --new-name "$a-itN" --out "$B/diffs/iteration-N/${a}_itM_vs_itN.checklist.diff.md"
done
```

Use `--set core` as well when a run built the ENA core-field set. Steps 4–6 need only the archived files and
`benchmark.json`, so anyone can re-run them on the committed outputs without the agents; step 5's `collect` also
needs the logs, but `render` does not. Tested here: steps 3–6 on the iteration-3 outputs (the archive is
byte-identical to the committed copies; `render` reproduces `benchmark_tables.md`).

Re-running step 1 will not give the same rows: the models are not deterministic, and hosted models change. Expect
the same kinds of result (rule checks, isolation) and similar but not equal agreement numbers.

The logs are not committed (large, and they hold the agents' full transcripts); `benchmark.json` keeps the numbers
taken from them. Iterations 1 and 2 had no `.meta` files, so their times come from the log files' birth and last
write times, and they were run by hand with the same commands before `run_blind.sh` existed.

## Review of this benchmark

One independent read-only review (Claude Code, Sonnet) checked the scripts and every number here against the
files. Accepted and fixed: Sonnet has three predicate differences, not two (`anatomicalSystem → organism part`
added above); Qwen's iteration-1 `find /` was bounded; the "outside paths" column counted only home-folder paths
and is now named so; `run_blind.sh` lost the log with a relative log folder (fixed, tested with a stub agent);
global agent configuration added to the limits of blindness; Codex score range and the cost ratios corrected.
Deferred: `benchmark.py` timing without `--meta` relies on the file birth time (`stat -c %W`), which some file
systems do not record; `render` hard-codes the reference counts (35, 10, 60, 42); `diff_runs.py` keeps the first of
two rows for the same pair without a warning.

A second independent review (Claude Code, Sonnet) checked the request counts and `archive_run.sh` against the
real logs and run folders. It confirmed the counts (Sonnet 20, Codex 24, Qwen 64, DeepSeek 75 in iteration 3).
Fixed from it: the test file's documented command; Codex `token_count` events without usage (rate-limit updates)
no longer count as requests; several Codex session files for one thread now give a warning; `archive_run.sh`
checks before it copies, so a failure leaves no half-filled folder, and accepts a trailing slash in `.meta`. Tests
for the counting rules: `python3 -I skill-eval/blind-test/test_benchmark.py` (7 tests).
