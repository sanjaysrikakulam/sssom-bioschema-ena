# Benchmark: four agents run the skill blind, three iterations

Each agent got the same task (`BRIEF.md`): build the SSSOM crosswalk BioSchemas BioSample 0.2-DRAFT → ENA
checklist ERC000053, end to end, with the skill `sssom-crosswalk-mapping`. All runs are measured against the
reference set 1.4.2 (`mapping/`). The failures, adjudication and skill changes are in `adjudication.md`; this file
holds the numbers and the per-model comparison.

Date: 2026-12-08. One attempt per agent per iteration. The adjudicator (Claude Code, Opus) built the reference, so
"differs from 1.4.2" means "check which is better supported", not "wrong".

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
organism part` as broadMatch (1.4.2: relatedMatch). On the last one Sonnet's comment argues the other way round
(the system is "a broader grouping than the organ or tissue", which would make the target narrower), but ENA's
definition ("any part of anatomy or substance") includes systems, so broadMatch is defensible; 1.4.2's reason
("coarser than the organ or tissue ENA asks for") reads ENA's field narrower than its definition. For the human
reviewer.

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

## Reproduce

From the repository root. The agents need their CLIs and credentials; the comparison steps need only Python 3
with PyYAML.

```bash
# 1. one blind run per agent (fresh /tmp/work-XXXXXXXX each; logs and timings go to the log folder)
for a in sonnet codex pi-qwen pi-deepseek; do
  bash skill-eval/blind-test/run_blind.sh "$a" ~/.cache/gbh-bench/iterN &
done; wait
# 2. archive the outputs of each run (folder from <logdir>/<agent>.meta) into runs/iteration-N/<agent>/
# 3. audit, compare, benchmark, diff
python3 -I skill-eval/blind-test/audit_logs.py ~/.cache/gbh-bench/iterN/sonnet.jsonl /tmp/work-XXXXXXXX
python3 -I skill-eval/blind-test/compare_blind.py skill-eval/blind-test/runs/iteration-N/sonnet sonnet \
  --out skill-eval/blind-test/reports/iteration-N/sonnet.md
python3 -I skill-eval/blind-test/benchmark.py collect --iteration N --runs skill-eval/blind-test/runs/iteration-N \
  --logs ~/.cache/gbh-bench/iterN --meta
python3 -I skill-eval/blind-test/benchmark.py render --out skill-eval/blind-test/benchmark_tables.md
python3 -I skill-eval/blind-test/diff_runs.py reference skill-eval/blind-test/runs/iteration-N/sonnet \
  --set checklist --old-name reference-1.4.2 --new-name sonnet-itN \
  --out skill-eval/blind-test/diffs/iteration-N/sonnet_vs_reference.checklist.diff.md
```

The logs are not committed (large, and they hold the agents' full transcripts); `benchmark.json` keeps the numbers
taken from them. Iterations 1 and 2 had no `.meta` files, so their times come from the log files' birth and last
write times.

## Review of this benchmark

One independent read-only review (Claude Code, Sonnet) checked the scripts and every number here against the
files. Accepted and fixed: Sonnet has three predicate differences, not two (`anatomicalSystem → organism part`
added above); Qwen's iteration-1 `find /` was bounded; the "outside paths" column counted only home-folder paths
and is now named so; `run_blind.sh` lost the log with a relative log folder (fixed, tested with a stub agent);
global agent configuration added to the limits of blindness; Codex score range and the cost ratios corrected.
Deferred: `benchmark.py` timing without `--meta` relies on the file birth time (`stat -c %W`), which some file
systems do not record; `render` hard-codes the reference counts (35, 10, 60, 42); `diff_runs.py` keeps the first of
two rows for the same pair without a warning.
