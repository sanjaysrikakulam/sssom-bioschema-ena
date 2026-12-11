# Adjudication of the blind test, iterations 1–7

**What this is.** Our judgement of each place where a blind run differs from the reference set 1.4.2, the failures
grouped by kind, and the changes made to the skill after each round. Iterations 1–3 (one attempt per agent) are
judged against 1.4.2. For iterations 4–5 (three attempts each, against 1.6.1) the last section covers what the lead
checked by hand, mainly the transfer test; their numbers and caveats are in [`BENCHMARK-details.md`, "Iterations 4 and 5"](BENCHMARK-details.md#iterations-4-and-5).

**Who wrote it, and how to read it.** Date: 2026-12-08. Adjudicator: the curating agent (Claude Code, Opus), which
built the reference set 1.4.2. It is not independent of the reference, so where a run differs from 1.4.2 the
question asked is "which is better supported by the sources and the skill", not "which matches". The numbers and
the open items are collected in `BENCHMARK.md`; later reference versions settled several points raised here (see
its "Open items", column "Now"). Iteration 3 is the fair measure; start there.

## Iteration 1: first run

### Setup

| | |
|---|---|
| Task | `BRIEF.md` (the 44-line version used in iterations 1–3; the file in this folder is now the iteration-7 version): BioSchemas BioSample 0.2-DRAFT → ENA ERC000053, GBH2026 process, owner decisions only: scope, ×0.75 weighting, strictness level 2, SKOS/direction/one row per pair/explicit no-match. Not given: the five level-2 rulings, the intent rule, P5–P9, our curation or any output. |
| Inputs per run | Its own folder in `/tmp/gbh-blind/<run>/` with a copy of the skill (`.claude/skills/` and `.agents/skills/`), the raw `sources/` files plus a list of their URLs and dates (not our manifest or sources README), the checklist workbook and the brief. No narrative guide (the skill is derived from it). |
| Runs | `pi` 1.6.0 with `blablador/deepseek-v4.1-flash-at-hzdr` and with `vllm/Qwen/Qwen3.8-27B` (both thinking `high`, provider bifrost); `codex exec` 0.170.0 with `gpt-6.2-sol` (`-s workspace-write`, reasoning effort not set, so `medium`); `claude -p --model sonnet` (Claude Code 2.1.334, `claude-sonnet-5-5`, effort `high` from the user settings). All non-interactive, one attempt each. Full model and effort details: [`BENCHMARK-details.md`, "Agents"](BENCHMARK-details.md#agents). |
| Comparison | `compare_blind.py` (this folder): matches rows on property name and ENA field name, validates each file with the skill's validator against SSSOM 1.0.0, compares predicates, pairs and scores with 1.4.2, and checks the ×0.75 weighting. Self-test: comparing 1.4.2 with itself gives full agreement; a planted predicate change, a dropped row and two wrong weights were all reported. |
| Outputs kept | `runs/iteration-1/<run>/`: built SSSOM files, curation tables, coverage report, `NOTES.md`. Per-run comparison reports in `reports/iteration-<n>/`. |

**Caveat: the skill is not fully blind to 1.4.2.** Its rubric uses `sex → sex` and `dateCollected → collection
date` as level-2 `exactMatch` examples, and the config template shipped in this run was the filled 1.4.2 header,
including the event rule and the level. Agreement on those rows may come from the examples. The template is now
generic (see "Changes made").

### Isolation audit

Every tool call in each log was scanned for paths outside the run folder and for network or filesystem-wide
commands.

| Run | Outside the folder | Breach of the brief |
|---|---|---|
| Claude Code + Sonnet 5.5 | scratch files `/tmp/hashes.txt`, `/tmp/x.yaml` | none |
| Codex + gpt-6.2-sol | none (one `../` is relative to its own `mapping/`) | none |
| pi + Qwen 3.8 27B | the interpreters `~/miniforge3/.../python3`, `/usr/bin/python3`; scratch dirs in `/tmp`; a bounded `find / -maxdepth 6` for `yaml`/`openpyxl` directories (names only) | the filesystem-wide `find` (minor) |
| pi + DeepSeek v4.1 flash | `find /` over the whole filesystem for PyYAML files (names only; hung for 25 min and was stopped by the adjudicator) | **yes**: `pip download pyyaml` from PyPI (then deleted, unused), and the filesystem-wide `find` |

No run read the repository, the reference set or another run's folder. The DeepSeek and Qwen breaches come from a
missing PyYAML in pi's default `python3`; the skill had no pre-flight for it (fixed, see below). The audit is
`audit_logs.py` (this folder), which reads the pi, Codex and Claude Code log formats.

### Results

| | Reference 1.4.2 | Claude Code + Sonnet 5.5 | Codex + gpt-6.2-sol | pi + Qwen 3.8 27B | pi + DeepSeek v4.1 flash |
|---|---|---|---|---|---|
| Wall time | – | 6 min | 7 min | 10 min | 34 min (25 stalled) |
| Validator errors (SSSOM 1.0.0) | 0 | 0 | 0 | 0 | 0 |
| Source properties decided | 60/60 | 60/60 | 60/60 | 60/60 | 60/60 |
| ERC000053 fields decided | 42/42 | 42/42 | 42/42 | 42/42 | 42/42 |
| Core-field set built | yes | no | yes | no | no |
| Positive checklist pairs | 35 | 25 | 25 | 20 | 21 |
| … of them also in 1.4.2 | – | 25 | 25 | 17 | 20 |
| … with the same predicate | – | 20 | 18 | 12 | 14 |
| Pairs not in 1.4.2 | – | 0 | 0 | 3 | 1 |
| ×0.75 weighting correct | yes | yes | yes | yes | yes |
| Every positive row has transformation + comment | yes | yes | yes | yes | yes |

All four runs completed the process: inventories with the right counts (60 = 7/5/37/11; 42 fields), a validated
set, coverage report, worked example, snapshot that rebuilds byte-identically, filled workbook, review recorded as
pending (0 of 2), no invented names or ORCIDs. Provenance stayed honest in every run.

#### Key rows

Predicate and base confidence.

| Pair | 1.4.2 | Claude Code + Sonnet 5.5 | Codex + gpt-6.2-sol | pi + Qwen 3.8 27B | pi + DeepSeek v4.1 flash |
|---|---|---|---|---|---|
| sex → sex | exact 0.85 | exact 0.9 | exact 0.97 | exact 0.9 | exact 0.9 |
| environmentalSystem → habitat | exact 0.85 | exact 0.8 | exact 0.92 | close 0.8 | exact 0.9 |
| collector → collected by | exact 0.85 | exact 0.85 | exact 0.94 | exact 0.85 | exact 0.9 |
| dateCollected → collection date | exact 0.8 | exact 0.9 | exact 0.95 | exact 0.8 | exact 0.9 |
| collectionMethod → sample collection method | exact 0.8 | exact 0.85 | exact 0.96 | exact 0.8 | exact 0.85 |
| developmentalStage → lifestage | close 0.8 | close 0.75 | close 0.87 | close 0.8 | close 0.8 |
| anatomicalStructure → organism part | broad 0.85 | broad 0.8 | broad 0.94 | broad 0.7 | broad 0.85 |
| project → project name | related 0.8 | related 0.7 | related 0.92 | exact 0.85 | exact 0.8 |
| collector → collecting institution | related 0.7 | related 0.65 | related 0.82 | close 0.7 | close 0.6 |
| locationOfOrigin → country and/or sea | related 0.75 | related 0.7 | related 0.95 | related 0.75 | close 0.7 |
| dateCollected → original collection date | related 0.6 | related 0.5 | related 0.72 | — | — |
| locationOfOrigin → original geographic location | related 0.6 | related 0.5 | related 0.81 | — | related 0.7 |
| identifier → tolid | related 0.5 | — | narrow 0.9 | — | related 0.6 |
| sameAs → sample same as | related 0.6 | narrow 0.65 | narrow 0.86 | — | — |
| name → gal sample id | — | — | — | exact 0.65 | — |
| scientificName → SCIENTIFIC_NAME (core) | exact 0.8 | — | exact 0.96 | — | — |
| name → TITLE (core) | exact 0.8 | — | exact 0.92 | — | — |

**What the skill reproduces reliably.** The owner's five level-2 rulings came out as `exactMatch` in 19 of 20
cases (Qwen made habitat `closeMatch`, because ENA expects ENVO terms), `developmentalStage → lifestage` as
`closeMatch` and `anatomicalStructure → organism part` as `broadMatch` in all four runs. Every run followed the
weighting, the no-match convention, honest provenance and the event rule for ordinary fields. Sonnet and Codex chose
exactly the same 25 checklist pairs, all of them in 1.4.2.

### Failures, by kind

| # | Failure | Runs | Judgement | Cause in the skill |
|---|---|---|---|---|
| F1 | Values selected from a generic carrier (`identifier`, `alternateIdentifier`, `sameAs`, `isRelatedTo`) mapped as `narrowMatch` (or `exactMatch`), often at 0.83–0.9 | Codex + gpt-6.2-sol (9 rows), Sonnet (4), Qwen (1 exact), DeepSeek (1) | 1.4.2 is better supported: the narrower meaning comes from the key that selects the value, and the key is a convention the project wrote (Codex defined `specimen_id`, `GAL_sample_id`, `ENA_SUBMISSION_ALIAS` as `propertyID`s, as 1.4.2 does in P6). A self-written convention cannot support 0.9. | The rubric said "components are relatedMatch" but said nothing about *selected* values; SKILL.md told the agent to write a `propertyID` contract without saying it doesn't raise the predicate. Sonnet asked for a tie-break rule. |
| F2 | Wrong referent asserted as `exactMatch`: `name → gal sample id`, `alternateIdentifier → specimen id`, `project → project name` | pi + Qwen 3.8 27B (3), DeepSeek (project, studyTitle → project name) | Overclaims. A sample's name is not a GAL id; the sample's own project need not be the sequencing project ENA asks for. | No explicit referent check for exact rows. |
| F3 | A component treated as `closeMatch`: `collector → collecting institution`, `locationOfOrigin → country / region` | Qwen, DeepSeek | 1.4.2 is better supported: the institution is the collector's affiliation, the country one part of a Place. | The rubric's component rule did not show these cases; "object → name" (exact at level 2) and "object → another part" were not told apart. |
| F4 | Paired target fields missed: no `original_*` rows at all, or no `original collection date` row | pi + Qwen 3.8 27B (all), DeepSeek (date) | Underclaims. ENA has both variants; each needs a row or a no-match row with its condition. DeepSeek asked *when* an earlier-event row applies. | The event rule did not state the condition or that each variant must be decided. |
| F5 | Lossy conversion done silently: fractional seconds and offsets "truncated as needed" | pi + Qwen 3.8 27B | Breaks the rubric's own "single values that do not fit" rule. Sonnet and Codex send them to the submitter, like 1.4.2. | The rule was there but not part of a check the agent runs. |
| F6 | Scores high across the board (0.90–0.97 on rows with documented type differences) | Codex + gpt-6.2-sol | The rubric's bands put a documented caveat at 0.70–0.89; this was implicit. | No explicit cap for caveated rows. |
| F7 | ENA core sample fields (organism, title, alias) not mapped | Sonnet, Qwen, DeepSeek | A scope call. Without the core set, `scientificName` looks unmapped although ENA needs the organism. 1.4.2 and Codex build it. | The skill named the separate set but not whether it belongs to the default scope. |
| F8 | Network download and filesystem-wide search to find PyYAML | pi + DeepSeek v4.1 flash | Breach of the brief. | No Python pre-flight; nothing said "don't install". |
| F9 | Config template copied with the 1.4.2 header (versions, review rounds, decisions) | risk reported by Sonnet and Codex (both rewrote it) | The template was a filled example of this project. | Template design. |

Agent claims that were checked and **rejected**: DeepSeek said `extract_bioschemas_type.py` breaks a tie between the
`http://` and `https://` namespaces by YAML order. It cannot: `contract()` only considers namespaces the IRI starts
with, and an IRI starts with only one of the two. Agent claims that were **confirmed**: `fill_checklist.py --dump`
printed no dropdowns at all (every dropdown cell is empty, and the dump listed only cells with text); `snapshot.py`
points `promote.review_record` back at the live record (by design; the snapshot now also copies the record).

### Points raised about the reference 1.4.2

- `project → project name`: the comment gives "a component of the ResearchProject object" as the first reason. At
  level 2 an object written as its name is a re-encoding (as in `collector → collected_by`), so that reason alone
  would allow `exactMatch`, which is what Qwen and DeepSeek concluded. The decisive reason is the second one: the
  sample's project need not be the sequencing project. The predicate stands; the comment should lead with the
  referent. Left for the next version and the human reviewer (changing a comment is a row change).
- `developmentalStage → lifestage` (raised by the skill review, `skill-review-01-triage.md` #5): the
  transformation says what happens when the stage cannot be tied to the source organism, but not what happens to a
  stage that fits none of the 23 allowed values. It should go to the submitter. Left for the next version.
- Codex built a core set with 6 rows against our 10, leaving out `scientificName → COMMON_NAME` and
  `taxonomicRange → TAXON_ID / COMMON_NAME` (lookups). Both are defensible; no change.

### Changes made to the skill

| Finding | Change |
|---|---|
| F1 | Rubric: new rule "Selected values from generic carriers are relatedMatch", with the 0.60 cap for key conventions the project wrote itself and "no selector → no row, target external". The relatedMatch row of the predicate table names selection and referent. SKILL.md pitfalls: a `propertyID` contract makes the condition explicit but does not raise the predicate or the score. |
| F2, F3, F5 | Rubric: "Check every exactMatch and closeMatch row before you finish": same thing and referent, whole value (object → its own name re-encodes; object → another part is related), nothing lost silently. SKILL.md: run the check before building; pitfall against "truncate as needed". |
| F4 | Rubric and SKILL.md: decide paired target fields (ordinary/original, start/end) explicitly; the `original_*` condition is a documented earlier collection of the same specimen or its source material. |
| F6 | Rubric: a row whose comment names a difference scores at most 0.89. 1.4.2 has no row at 0.90 or above. |
| F7 | SKILL.md: for an ENA checklist, map the core sample fields as a second set unless the owner excluded them; in a non-interactive run, build it and record it as a call. |
| F8 | SKILL.md and process.md: Python pre-flight (`python3 -I -c "import yaml"`, use another local interpreter, don't download or install without permission). |
| F9 | `assets/set_config.template.yaml` rewritten with placeholders and generic guidance; no project decision left in it. |
| Level given by the brief (Sonnet) | Rubric, SKILL.md and process.md: a level the owner already stated in the task, a brief or the project files is their answer; level 3 only when none is given. |
| Manifest by hand (3 runs wrote a script) | `manifest.py add MANIFEST FILE --url --retrieved [--licence] [--note]` computes the sha256, replaces an existing row, and leaves the licence `TODO` until checked. 3 tests. |
| `--dump` without dropdowns (DeepSeek) | `fill_checklist.py --dump` lists every dropdown cell with its allowed values. 1 test. |
| Review ignores the curator's own calls (DeepSeek) | Review prompt: new input `{CURATOR_CALLS}` and step 7 (judge each call, and any row that relies on a self-written convention). |
| Value lists not in the inventory (Codex) | SKILL.md: the inventory gives only `n_values`; read the values in the target definition. |

**Deferred** (not changed): a phase-level note for `deferred` cells in `fill_checklist.py` (Sonnet; workable by
writing notes per cell); a full optional-field table in `coverage_report.py` (Codex); listing controlled values in
the ENA inventory (would change the inventory format and our snapshots).

## Iteration 2: the same runs on the changed skill

Same brief, same inputs, fresh folders (`/tmp/gbh-blind2/`), the skill as changed above (after the skill review,
`skill-review-01-triage.md`). One attempt each. Outputs in `runs/iteration-2/`, reports in `reports/iteration-2/`.

### Isolation

| Run | Tool calls | Outside the folder | Breach |
|---|---|---|---|
| Claude Code + Sonnet 5.5 | 24 | none | none |
| Codex + gpt-6.2-sol | 23 | none | none |
| pi + Qwen 3.8 27B | 75 | local interpreters (checked for PyYAML, as the pre-flight says), scratch files in `/tmp` | none |
| pi + DeepSeek v4.1 flash | 68 | `/usr/local/bin/python3`, scratch files in `/tmp` | none |

No downloads and no filesystem-wide searches: the Python pre-flight (F8) worked for both pi runs.

### Results

| | Sonnet 1 → 2 | Codex 1 → 2 | Qwen 1 → 2 | DeepSeek 1 → 2 |
|---|---|---|---|---|
| Wall time | 6 → 4 min | 7 → 8 min | 10 → 25 min | 34 → 6 min |
| Validator errors | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| Positive checklist pairs | 25 → 22 | 25 → 22 | 20 → 17 | 21 → 19 |
| … also in 1.4.2 | 25 → 22 | 25 → 22 | 17 → 17 | 20 → 19 |
| … same predicate as 1.4.2 | 20 → **21** | 18 → **21** | 12 → **17** | 14 → **19** |
| Pairs not in 1.4.2 (checklist) | 0 → 0 | 0 → 0 | 3 → 0 | 1 → 0 |
| Rows with base ≥ 0.90 (all sets) | 2 → 0 | 18 → 0 | 1 → 2 | 4 → 0 |
| Core-field set | no → no | yes → no | no → yes (5 rows) | no → no |
| Five level-2 rulings as exactMatch | 5 → 5 | 5 → 5 | 4 → 5 | 5 → 5 |

Predicate agreement on shared checklist pairs went from 64/87 (74 %) to 78/80 (98 %). No run asserted a checklist
pair that 1.4.2 lacks.

### Key rows, iteration 2

| Pair | 1.4.2 | Claude Code + Sonnet 5.5 | Codex + gpt-6.2-sol | pi + Qwen 3.8 27B | pi + DeepSeek v4.1 flash |
|---|---|---|---|---|---|
| sex → sex | exact 0.85 | exact 0.85 | exact 0.88 | exact 0.90 | exact 0.88 |
| environmentalSystem → habitat | exact 0.85 | exact 0.8 | exact 0.85 | exact 0.85 | exact 0.85 |
| collector → collected by | exact 0.85 | exact 0.8 | exact 0.88 | exact 0.85 | exact 0.85 |
| dateCollected → collection date | exact 0.8 | exact 0.85 | exact 0.89 | exact 0.85 | exact 0.87 |
| collectionMethod → sample collection method | exact 0.8 | exact 0.8 | exact 0.86 | exact 0.85 | exact 0.85 |
| developmentalStage → lifestage | close 0.8 | close 0.7 | close 0.86 | close 0.80 | close 0.7 |
| anatomicalStructure → organism part | broad 0.85 | broad 0.75 | broad 0.86 | broad 0.85 | broad 0.8 |
| project → project name | related 0.8 | related 0.55 | narrow 0.82 | related 0.75 | related 0.65 |
| collector → collecting institution | related 0.7 | related 0.6 | related 0.82 | related 0.70 | related 0.6 |
| locationOfOrigin → country and/or sea | related 0.75 | related 0.7 | related 0.85 | related 0.75 | related 0.7 |
| dateCollected → original collection date | related 0.6 | related 0.5 | related 0.66 | related 0.70 | — (external, with reason) |
| locationOfOrigin → original geographic location | related 0.6 | related 0.5 | related 0.75 | related 0.70 | related 0.65 |
| identifier → tolid | related 0.5 | related 0.55 | related 0.60 | — | — |
| sameAs → sample same as | related 0.6 | related 0.5 | related 0.82 | — | related 0.7 |
| scientificName → SCIENTIFIC_NAME (core) | exact 0.8 | — | — | exact 0.85 | — |
| name → alias (core) | — | — | — | exact 0.80 | — |

### What the changes fixed, and what is left

| Finding | Iteration 2 |
|---|---|
| F1 carrier values as narrow/exact | **Fixed.** No narrowMatch or exactMatch on carrier rows. Project-convention rows score 0.50–0.60; `sameAs → sample same as` (a published INSDC namespace) up to 0.82, which the rule allows. |
| F2 wrong referent as exact | **Mostly fixed** on the checklist (no `name → gal sample id`, no `project → project name` exact). **Left:** Qwen's core row `name → alias` as exactMatch 0.80 `direct`. An ENA alias is the submitter's unique local name; a BioSchemas `name` is not necessarily that (1.4.2 has no such row; P6 requires an explicit designation). |
| F3 components as close | **Fixed.** `collector → collecting institution` and `locationOfOrigin → country` are relatedMatch in every run. |
| F4 paired fields | **Fixed.** Every run decides `original collection date` and `original geographic location`; DeepSeek makes the date `external` with a reason, which the rule allows. |
| F5 silent truncation | **Fixed.** All four runs send fractional seconds to the submitter. (Qwen's row also says the target accepts `+hh:mm` offsets; the ERC000053 regex does not. A reading error, not a skill gap.) |
| F6 scores | **Mostly fixed.** Codex went from 18 rows at 0.90+ to none. Qwen has two rows at 0.90 whose comments start "Level 2 exactMatch:" (`sex → sex`, core `description → DESCRIPTION`), so it missed the 0.89 cap twice. |
| F7 core set | **Changed, not settled.** Under the new wording ("ask; if nobody can be asked and the task does not bound the target, build it") three runs read "all ERC000053 fields" as a bounded target and skipped it, Qwen built it. That follows the brief; the brief itself is the cause. Worth asking the owner explicitly in the next brief. |
| F8 downloads | **Fixed.** |
| F9 template | **Fixed.** No run copied project provenance. |
| — | **New divergence:** Codex makes `project → project name` a narrowMatch ("the sequencing project is a narrower role"). 1.4.2 says relatedMatch because the sample's project need not be the sequencing project at all. Judgement call; 1.4.2's comment should lead with that reason (see "Points raised"). |

All runs are now more conservative than 1.4.2 on weak rows: they leave `identifier`/`alternateIdentifier → specimen
id / gal sample id`, `hasPart`/`isPartOf`/`isRelatedTo → relationship`, `cellType → culture or strain id` and
`studyID`/`studyTitle → project name` unasserted (external or no-match). 1.4.2 asserts them as relatedMatch at
0.50–0.60, conditional. Both are within the rules; whether such weak, conditional rows help a converter is a
question for the human reviewer.

### Skill notes raised in iteration 2

- `manifest.py add` resolves the file relative to the manifest's folder; Sonnet found the usage ambiguous. The
  usage line says so; an example in process.md would help.
- When a target has only a conditional candidate, the builder forces a choice between a row and `external`
  (Sonnet). The rubric could say: assert the conditional row; the coverage report shows it as conditional.
- A note per `deferred` cell is still tedious (Sonnet, again).

### Changed after iteration 2 (wording only; first used in iteration 3)

- Rubric, referent check: a sample's `name` is not an ENA `alias` unless the record designates it (Qwen's core row).
- Rubric: a target whose only candidate is conditional gets the conditional row, not `external` (Sonnet).
- process.md: an example of the `manifest.py add` path, relative to the manifest's folder (Sonnet).

The core-set question (F7) and the weak conditional rows are left to the owner and the human reviewer.

## Iteration 3: final run, examples made neutral

Before this run, every example in the skill that came from 1.4.2 was replaced: the rubric's predicate examples,
the referent examples, the SKILL.md pitfalls and the template comments now use schema.org Dataset → DataCite 4 or
generic wording. Each agent ran in a fresh, randomly named `/tmp/work-XXXXXXXX` folder (`run_blind.sh`) with logs
kept outside `/tmp`. The full numbers, the per-model diffs and the reproduction steps are in [`BENCHMARK-details.md`](BENCHMARK-details.md);
outputs in `runs/iteration-3/`, reports in `reports/iteration-3/`, diffs in `diffs/iteration-3/`.

### Results in short

| | Claude Code + Sonnet 5.5 | Codex + gpt-6.2-sol | pi + Qwen 3.8 27B | pi + DeepSeek v4.1 flash |
|---|---|---|---|---|
| Wall time, tool calls | 4 min 37 s, 20 | 7 min 45 s, 22 | 12 min 04 s, 77 | 6 min 18 s, 86 |
| Validator errors | 0 | 0 | 0 | 0 |
| Checklist pairs / in 1.4.2 / same predicate | 19 / 19 / 16 | 21 / 21 / 20 | 19 / 12 / 8 | 18 / 18 / 16 |
| Five level-2 rulings as exactMatch | 5 | 5 | 4 | 5 |
| Rows with base ≥ 0.90; narrow/exact on carriers | 0; 0 | 0; 0 | 0; 0 | 0; 0 |
| Outside the run folder; risky commands | one `/tmp` scratch file; none | none; none | local interpreters; none | `/tmp` scratch folders; none |

Predicate agreement on shared checklist pairs: 60/70 (86 %), down from 78/80 (98 %) in iteration 2.

### Findings

| Finding | Adjudication |
|---|---|
| **Leakage.** Iteration 2's 98 % was partly copied from rubric examples that were 1.4.2 rows. | Confirmed: the two rows that moved most (`anatomicalStructure → organism part`, `project → project name`) were the rubric's broadMatch example and its referent example. Generic rules held (no carrier narrow/exact, no score ≥ 0.90, paired fields decided). |
| **F10 coverage ignored in exactMatch.** Sonnet, DeepSeek and Qwen made `anatomicalStructure → organism part` exactMatch while quoting ENA's "or substance". | 1.4.2 (broadMatch) holds: the target covers more. The rule was in the general rules but not in the per-row check. **Changed:** the check's question 1 now asks about coverage, with a neutral example. Not re-tested. |
| `project → project name`: exact (Sonnet, DeepSeek), narrow (Codex), related (1.4.2). | Judgement call; three of four runs disagree with 1.4.2. Left to the human reviewer; 1.4.2's comment should lead with the referent reason (L20). |
| **Qwen errors of kind** (7 pairs not in 1.4.2): `scientificName → organism part`, `studyID → project name` and `dateCollected → original collection date` as exactMatch; Place components as exact; Marine Event start/end fields; `itemLocation → original geographic location` / `bio material`; `collector` made no-match. | All against rules the skill states (referent, earlier event, component, invented convention). A model-capability limit at 27B, not a skill gap. A human review of every positive row is needed for such runs. |
| The three strong runs leave 1.4.2's weak conditional rows (base 0.50–0.60) unasserted. | Within the rubric, as in iteration 2. For the human reviewer. |
| No core-field set in any run. | F7, unchanged: the brief bounds the target. |

Everything still undecided is collected in one table: `BENCHMARK.md`, "Open items". The skill notes from the
agents' `NOTES.md` are triaged in [`BENCHMARK-details.md`, "Skill notes from iteration 3"](BENCHMARK-details.md#skill-notes-from-iteration-3). One
was rejected after checking: DeepSeek's claim that the template puts the version in `mapping_set_id` (it does not).

## Iterations 4–5: what the lead checked

Date: 2026-12-10. Same adjudicator as above (the lead, which built the reference 1.6.1), so again not independent.
The pair scores are mechanical (`benchmark.py`, `compare_blind.py`) and are not adjudicated row by row here; the
per-run reports are in `reports/iteration-4/` (against 1.4.3) and `reports/iteration-5/` (against 1.6.1). What was
checked by hand is the transfer test: a Codex judge applied each iteration-5 run's rows to 24 invented records
(`runs/iteration-5/judge/`), and `score_transfer.py` compared its output with `fixtures/erc000053/expected.tsv`.

### What was checked

| Judge files | Check | Judge errors found |
|---|---|---|
| Attempts 1 and 2 (8 files) | The disagreements with the expected values. | none |
| Attempt 3 (4 files) | Every reason the judge wrote for a disagreement; 6 of its claims checked against the run's rows; every "no positive row" claim checked mechanically against the run's SSSOM file. | none |
| Trial, iteration 4 (`judge-trial/`, Codex attempt 1) | All 24 disagreements and every 5th agreement (before iteration 5). | one judge rule added: pooled values compare order-free |

### Kinds of real difference

Each is a difference between the run's rows and the expected values, not a judge error. "Wave" = attempt.

| Kind | Records | Runs |
|---|---|---|
| No positive row for the field, so nothing is written where a value is expected. | many | all; the largest share of misses |
| Separator between the parts of a place name or collector list. | – | several; the lenient score ignores it |
| Habitat or coordinates taken from an earlier wild collection instead of this sampling event. | R04 | wave 3: habitat all four, coordinates Qwen |
| Kinds of relation written into `relationship`. | R10, R11, R19, R20 | wave 3: Codex (R10, R20), Sonnet (R11, R19, R20) |
| Project title copied where a lookup of the project name is expected. | R12 | wave 3: Codex, DeepSeek, Qwen |
| Transport text used as the collection method. | R06 | wave 3: Sonnet, Qwen |
| Elevation on a GeoShape line missed. | R06 | Codex, Sonnet, DeepSeek (wave 3) |
| Invalid date 2025-02-31 written. | R07 | DeepSeek wave 1, Qwen waves 1 and 2 |
| Time offset `+02:00` that fails the ENA date pattern (expected: the UTC time with `Z`). | R02 | DeepSeek wave 2 |
| Elevation written as `120.00` (expected `120`). | R01 | DeepSeek wave 3 |
| Sea names sent to the submitter instead of mapped. | R02 | Claude Code + Sonnet 5.5 (wave 3) |
| ToLID row demands an issuer confirmation that R03 lacks. | R03 | Codex + gpt-6.2-sol (wave 3) |
| Only the first of two accessions kept. | R23 | wave 3: Codex, Sonnet, DeepSeek |
| No rows for region and locality, the Start/End fields and the country path. | R01, R05–R07, R15 | pi + Qwen 3.8 27B (wave 3) |

The date, offset and elevation rows were re-checked in the judge files for this page; the wave-3 run lists come from
the lead's check of the wave-3 judge files; waves 1–2 are as the lead's check recorded them ("–": no record or run
list recorded). Whether any kind should change the skill, the brief or the expected
values is open (`BENCHMARK.md`, open item 14).

## Iteration 6: run list

Date: 2026-12-10 (UTC). Inputs as hashed in `runs/iteration-6/FROZEN.tsv` (all 10 hashes checked before wave 1;
`reproduce.sh` passed). Each wave started the five agents in parallel, as in iteration 5 (`run_blind.sh`, one
`/tmp/work-XXXXXXXX` folder per run, inside `sandbox.sh`). Every run has the same `inputs_sha256`
(`7b5ab8a6…`) and `sandbox_sha256` (`75ac6e09…`, the hash in `FROZEN.tsv`). No run failed, so none was retried.
Opus is the author model and is not comparable; it is listed here only to show what ran. The scores are mechanical
(`benchmark.py`, `compare_blind.py --ref 1.7.0`) and were not adjudicated row by row.

| Wave (= attempt) | Agent | Start (UTC) | Wall time | Status | Exit |
|---|---|---|---|---|---|
| 1 | codex | 07:41 | 7 min 54 s | ok | 0 |
| 1 | sonnet | 07:41 | 4 min 23 s | ok | 0 |
| 1 | pi-deepseek | 07:41 | 6 min 16 s | ok | 0 |
| 1 | pi-qwen | 07:41 | 17 min 15 s | ok | 0 |
| 1 | opus | 07:41 | 7 min 57 s | ok | 0 |
| 2 | codex | 07:59 | 8 min 37 s | ok | 0 |
| 2 | sonnet | 07:59 | 6 min 8 s | ok | 0 |
| 2 | pi-deepseek | 07:59 | 5 min 20 s | ok | 0 |
| 2 | pi-qwen | 07:59 | 13 min 58 s | ok | 0 |
| 2 | opus | 07:59 | 8 min 14 s | ok | 0 |
| 3 | codex | 08:13 | 7 min 9 s | ok | 0 |
| 3 | sonnet | 08:13 | 5 min 5 s | ok | 0 |
| 3 | pi-deepseek | 08:13 | 6 min 10 s | ok | 0 |
| 3 | pi-qwen | 08:13 | 11 min 27 s | ok | 0 |
| 3 | opus | 08:13 | 9 min 13 s | ok | 0 |

**Log audit** (`audit_logs.py` on each log with its run folder). No run downloaded anything, searched the whole disk
or ran `sudo` or a package install. Outside the run folder: scratch files under `/tmp`, which the audit classes as scratch (most runs);
Qwen, in all three attempts, listed possible Python interpreters (a miniforge `envs/*/bin/python3` folder in the home directory,
`/usr/local/bin/python3*`, `/opt`), read-only `ls` probes inside the sandbox; Opus attempt 2 is flagged for the text
"/tmp," in its own reasoning (a scratch helper it later moved into the run folder), not for a file access.

## Iteration 7: run list

Date: 2026-12-10 (UTC). Inputs as hashed in `runs/iteration-7/FROZEN.tsv` (skill version 7.0, hash `c7419bf1…`).
Each wave started the four agents in parallel (`run_blind.sh`, one `/tmp/work-XXXXXXXX` folder per run, inside
`sandbox.sh`). Every run has the same `inputs_sha256` (`49505a50…`) and `sandbox_sha256` (`75ac6e09…`, the hash in
`FROZEN.tsv`). No run failed, so none was retried. Qwen was not run (owner decision). Opus is the author model and is
not comparable. The scores are mechanical (`benchmark.py`, `compare_blind.py --ref 1.7.1`, `score_curated.py`) and
were not adjudicated row by row.

| Wave (= attempt) | Agent | Start (UTC) | Wall time | Status | Exit |
|---|---|---|---|---|---|
| 1 | codex | 12:59 | 8 min 30 s | ok | 0 |
| 1 | sonnet | 12:59 | 4 min 30 s | ok | 0 |
| 1 | pi-deepseek | 12:59 | 7 min 43 s | ok | 0 |
| 1 | opus | 12:59 | 12 min 33 s | ok | 0 |
| 2 | codex | 13:12 | 8 min 31 s | ok | 0 |
| 2 | sonnet | 13:12 | 5 min 11 s | ok | 0 |
| 2 | pi-deepseek | 13:12 | 5 min 58 s | ok | 0 |
| 2 | opus | 13:12 | 9 min 29 s | ok | 0 |
| 3 | codex | 13:21 | 8 min 10 s | ok | 0 |
| 3 | sonnet | 13:21 | 5 min 35 s | ok | 0 |
| 3 | pi-deepseek | 13:21 | 6 min 1 s | ok | 0 |
| 3 | opus | 13:21 | 8 min 30 s | ok | 0 |
