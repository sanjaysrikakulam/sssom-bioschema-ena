# Generalisation test: skill 7.0 on two other ENA checklists

**Question.** Does the frozen skill (version 7.0) also work when the target is not ERC000053? Same source
(BioSchemas BioSample 0.2-DRAFT), two other ENA sample checklists as targets, one blind attempt per agent and
checklist, run on 2026-12-10.

**Status.** Ten runs (five agents × two checklists), all `ok`. **Not scored against a reference**: none exists for
these targets. The numbers below count what each run asserted and where the runs differ. They do not say which run
is right.

**Short answer.** Yes, as far as running goes: with no change to the skill or the brief, every agent produced a
complete, valid mapping file for both checklists. Whether the mappings are correct is not known until a reference
exists (see [Open follow-ups](#open-follow-ups)).

This page is the only home of these results. They are separate from the ERC000053 benchmark (iterations 1–7 in
[BENCHMARK.md](BENCHMARK.md)): different targets, no reference, no pass bar, and no figure here is comparable to a
precision or recall figure there.

## Targets

| Checklist | Name | Fields | Mandatory | Why |
|---|---|---|---|---|
| ERC000011 | ENA default sample checklist | 30 | 2 | the ENA default checklist |
| ERC000056 | GSC MIxS Food and Production | 273 | 2 | the most fields of all checklists ENA listed on 2026-12-10 |

How the larger one was chosen:
- The ENA browser API returned 50 sample checklists for the range `ERC000001-ERC000100`; `ERC000101-ERC000999`
  returned 404.
- Fields were counted per checklist (`FIELD` elements in all `FIELD_GROUP`s). The top five were ERC000056 273,
  ERC000031 (MIxS built environment) 214, ERC000055 (MIxS agriculture) 177, ERC000058 (MIxS Hydrocarbon) 148, and
  ERC000024 (MIxS water) and ERC000027 (Micro B3) 134 each. ERC000053 has 42 fields.
- All counts: [reports/generalisation/checklist-field-counts.tsv](reports/generalisation/checklist-field-counts.tsv).
- Both XMLs are pinned in `sources/` with URL, date, sha256 and licence in `sources/manifest.tsv`.
  `test_generalisation_sources.py` checks that the extractor gives one inventory row per field.

## Method

- **Skill.** 7.0, unchanged (content hash `c7419bf1…`, the same as `runs/iteration-7/FROZEN.tsv`).
- **Brief.** `BRIEF.md` with `ERC000053` replaced by the new accession in its 2 lines. Nothing else changed:
  `runs/generalisation-<id>/BRIEF.md`.
- **Run folder.** Built by `run_blind.sh`, with `BLIND_TARGET=ENA_<id>.xml` and `BLIND_BRIEF=<that brief>`.
  - It holds the target XML in place of `ENA_ERC000053.xml`, plus the other iteration-7 source files, the
    workbook and the skill.
  - It holds no reference, mapping, review or earlier run (folder listing checked).
  - Every run of one checklist started from the same inputs (the same `inputs_sha256` in each `RUN.meta`).
- **Sandbox.** The same `sandbox.sh` as iteration 7; each agent is a fresh process inside it. The runs used a local
  copy that differed only in the local folder the Claude login file was copied from (hashes in `FROZEN.tsv`).
- **Agents.** One `run_blind.sh` agent each:

  | Agent | Command (inside the sandbox) | Model confirmed from |
  |---|---|---|
  | Claude Code + Sonnet 5.5 | `claude -p --model sonnet` (as iteration 7) | log init event: `claude-sonnet-5-5` |
  | Codex + gpt-6.2-sol | `codex exec -m gpt-6.2-sol` (as iteration 7) | command line |
  | Codex + gpt-6.2-astra | `codex exec -m gpt-6.2-astra`, otherwise as Codex | Codex session file: `gpt-6.2-astra` |
  | pi + DeepSeek v4.1 flash | `pi … --model bifrost/blablador/deepseek-v4.1-flash-at-hzdr --thinking high` (as iteration 7) | command line |
  | Claude Code + Opus 5.5 (high) | `claude -p --model claude-opus-5-5 --effort high`, otherwise as Sonnet | log init event: `claude-opus-5-5`; effort `high` from the session transcript |

  - Opus is the author model (as in [BENCHMARK.md](BENCHMARK.md)); its agreement with the others is reported but
    not independent of the skill.
  - The stream log of Claude Code has no effort field. The effort was read from the session transcript that Claude
    Code writes inside the sandbox (`output_config.effort: "high"` on every API request). Codex's `--json` log has
    no model field; the model was read from its session file. Both files are deleted with the sandbox, so they were
    read on the host while the run was live:
    [reports/generalisation/model-evidence.tsv](reports/generalisation/model-evidence.tsv).
  - Sonnet, Codex + gpt-6.2-sol and DeepSeek ran first, in parallel. Codex + gpt-6.2-astra and Opus were added later the same day.
    The first Opus attempt on each checklist was cut off by the account's usage limit (HTTP 429 after 31–37 turns)
    and discarded; the archived Opus runs are fresh reruns from new run folders.
- **Inputs.** Hashed in `runs/generalisation-<id>/FROZEN.tsv`, with the `run_blind.sh` version each group of
  runs started with.
- **Lexical leak scan.** `leak_check.py` ran on the skill and on each brief, with an inventory made of the BioSample
  properties and the new checklist's fields. The gpt-6.2-astra and Opus runs had the same skill and briefs, so the result
  holds for them too.
  - ERC000011: no findings.
  - ERC000056: two FAIL lines, both checked and both false positives:
    - the rubric's weather-station tie example names "wind direction" as a field on both sides. ERC000056 has a
      field `wind_direction`, but BioSample has no such property, so no pair is given away;
    - `validate_sssom.py` uses the word "propagation" for SSSOM propagation conflicts. ERC000056 has a field
      `propagation` (the kind of reproduction).
  - The skill was not changed.
- **Log audit.** `audit_logs.py` found no tool call outside the run folder, except scratch files in the sandbox's
  own `/tmp` (for Opus: Claude Code's own tool-result files in its scratch config folder), and one DeepSeek call that
  names `/usr/bin/env`. No log names the repository or a login folder.

## Results

"Positive rows" means rows with a field. "No-match" means `sssom:NoTermFound` rows: (source) is a property with
no field, (target) is a field with no source property. The validator ran in conformance mode on the archived file,
and with the run's own config (project rules) in the run folder before it was removed. Wall time is from
`run_blind.sh`.

### ERC000011 (30 fields)

| Run | Rows | Positive | No-match (source) | No-match (target) | Fields with a positive row | Mandatory covered | Validator | Wall time |
|---|---|---|---|---|---|---|---|---|
| Claude Code + Sonnet 5.5 | 80 | 21 | 47 | 12 | 18 of 30 | 2 of 2 | 0 errors, 3 warnings | 4.1 min |
| Codex + gpt-6.2-sol | 83 | 40 | 42 | 1 | 29 of 30 | 2 of 2 | 0 errors, 3 warnings | 9.0 min |
| Codex + gpt-6.2-astra | 87 | 46 | 40 | 1 | 29 of 30 | 2 of 2 | 0 errors, 3 warnings | 3.4 min |
| pi + DeepSeek v4.1 flash | 81 | 12 | 51 | 18 | 12 of 30 | 2 of 2 | 0 errors, 3 warnings | 6.0 min |
| Claude Code + Opus 5.5 (high) | 87 | 43 | 41 | 3 | 27 of 30 | 2 of 2 | 0 errors, 3 warnings | 14.9 min |

The runs assert 58 distinct pairs in all.
- **All five agree** (same pair, same predicate) on 11 pairs, among them:
  - `dateCollected → collection_date` exactMatch;
  - `locationOfOrigin →` country, region and lat_lon, narrowMatch;
  - `sex → sex` exactMatch;
  - `collector → collected_by` exactMatch;
  - `cellType → cell_type` narrowMatch.
- **Nesting.** Every DeepSeek pair is also a Sonnet pair, and every Sonnet pair is also a Codex and an Opus pair.
- **Pairs only one run asserts.** 17: 10 from Codex + gpt-6.2-astra (mostly `submitter`, `maintainer`, `contactPoint` and
  `contributor` to `collected_by` / `identified_by`, and `taxonomicRange → serotype / serovar`) and 7 from Opus
  (for example `dateCreated → collection_date`, `scientificName → host_scientific_name`, `isPartOf` /
  `isRelatedTo → cell_line`). Codex + gpt-6.2-sol has none here: each of its pairs is shared with gpt-6.2-astra or Opus.
- **Strain-level fields from `taxonomicRange`** (`strain`, `lab_host`, `host_scientific_name`): Codex + gpt-6.2-sol, Codex + gpt-6.2-astra
  and Opus assert them; Sonnet and DeepSeek do not.
- **Different predicate.** Two pairs: `developmentalStage → dev_stage` (exactMatch from Sonnet, DeepSeek and Opus,
  narrowMatch from both Codex models) and `locationOfOrigin → isolation_source` (closeMatch from Codex, broadMatch
  from gpt-6.2-astra).
- **Fields with no positive row:**
  - Codex + gpt-6.2-sol and Codex + gpt-6.2-astra: `germline` (1).
  - Opus: `germline`, `ecotype`, `sub_strain` (3).
  - Sonnet: those three, plus `tissue_lib`, `environmental_sample`, `mating_type`, `lab_host`,
    `host_scientific_name`, `isolate`, `serotype`, `serovar` and `strain` (12).
  - DeepSeek: Sonnet's twelve, plus `bio_material`, `culture_collection`, `specimen_voucher`, `cultivar`,
    `sub_species` and `variety` (18).

### ERC000056 (273 fields)

| Run | Rows | Positive | No-match (source) | No-match (target) | Fields with a positive row | Mandatory covered | Validator | Wall time |
|---|---|---|---|---|---|---|---|---|
| Claude Code + Sonnet 5.5 | 311 | 42 | 36 | 233 | 40 of 273 | 2 of 2 | 0 errors, 3 warnings | 7.0 min |
| Codex + gpt-6.2-sol | 313 | 106 | 29 | 178 | 95 of 273 | 2 of 2 | 0 errors, 3 warnings | 9.7 min |
| Codex + gpt-6.2-astra | 317 | 75 | 31 | 211 | 62 of 273 | 2 of 2 | 0 errors, 3 warnings | 3.9 min |
| pi + DeepSeek v4.1 flash | 312 | 29 | 37 | 246 | 27 of 273 | 2 of 2 | 0 errors, 3 warnings | 7.1 min |
| Claude Code + Opus 5.5 (high) | 309 | 51 | 30 | 228 | 45 of 273 | 2 of 2 | 0 errors, 3 warnings | 14.4 min |

The runs assert 127 distinct pairs in all.
- **All five agree** (same pair, same predicate) on 17 pairs, for example:
  - `dateCollected → collection_date` exactMatch;
  - `name → sample_name` exactMatch;
  - `sampleStorageTemperature → sample_storage_temperature` exactMatch;
  - `locationOfOrigin →` latitude, longitude, country, region and elevation, narrowMatch.
- **Pairs only one run asserts.** 59: Codex + gpt-6.2-sol 44, Codex + gpt-6.2-astra 9, Opus 5, Sonnet 1, DeepSeek 0. Codex + gpt-6.2-sol's single-run
  pairs include 10 from `taxonomicRange` (host, starter, spike-in and culture-result fields), 7 from
  `associatedPhenotype` (host measurements, trophic level, relation to oxygen) and 7 from `sampleProcess` (food
  processing and laboratory protocol fields).
- **Codex + gpt-6.2-sol and Codex + gpt-6.2-astra** share 61 pairs, all with the same predicate; 45 are gpt-6.2-sol only, 14 gpt-6.2-astra only.
- **Different predicates.** 10 pairs, among them:
  - `project → project_name` (exactMatch from Sonnet and Opus, narrowMatch from the others);
  - `studyTitle → project_name` (related / narrow / close);
  - `experimentalPurpose → study_design` (exact / narrow / close / broad);
  - `sampleQuantity → amount_or_size_of_sample_collected` (exactMatch from Sonnet, DeepSeek and Opus, narrowMatch
    from both Codex models).
- **Fields no run maps.** 174 of the 273 fields have no positive row in any of the five runs. They are mostly
  measurements and conditions (soil, water, air, fermentation, growth media, treatments, farm and food production,
  sequencing and assembly). BioSample has no dedicated property for these, only the generic `additionalProperty`,
  which every run left as no-match. Fields with no positive row, per run, by the checklist's field groups (grouped
  from the `FIELD_GROUP` names in `sources/ENA_ERC000056.xml`):

  | Field groups | Fields | Codex + gpt-6.2-sol | Codex + gpt-6.2-astra | Claude Code + Opus 5.5 (high) | Claude Code + Sonnet 5.5 | pi + DeepSeek v4.1 flash |
  |---|---|---|---|---|---|---|
  | Environment and measurements (local environment and its history, soil, internal environment, concentrations, growth medium, ecosystem) | 74 | 67 | 70 | 74 | 73 | 74 |
  | Food and agriculture, incl. farm | 70 | 48 | 58 | 61 | 64 | 67 |
  | Treatment and sample processing | 41 | 27 | 33 | 36 | 38 | 40 |
  | Non-sample terms (study, investigation, experimental design) | 29 | 20 | 21 | 26 | 25 | 26 |
  | Collection, host, organism, material, references | 59 | 16 | 29 | 31 | 33 | 39 |
  | **Total unmapped** | **273** | **178** | **211** | **228** | **233** | **246** |

  The fields that describe the sample itself (last row) are the ones most runs map; the measurement and process
  groups stay almost entirely unmapped in every run.

  How the checklist's 31 `FIELD_GROUP`s (field count in brackets) were put into the five rows; a field counts as
  unmapped when the run's `.sssom.tsv` has no row with that field as `object_id` and a real `subject_id`:
  - Environment and measurements: Organism characteristics: ecosystem (5); local environment conditions: soil (8);
    internal environment (11); local environment conditions (12); concentration measurement (12); local environment
    history (9); growth medium (10); Environmental information (3); local environment conditions imposed (4).
  - Food and agriculture: food and agriculture (52); food and agriculture: farm (18).
  - Treatment and sample processing: treatment (20); sample processing (21).
  - Non-sample terms: non-sample terms (18); non-sample terms: study or project (2); investigation and results (3);
    investigation experiment design (3); experimental factor and block (3).
  - Collection, host, organism, material, references: Collection event information (12); sample collection (3);
    sample collection: methods, storage and transport (10); sample collection: site related (2); sample collection:
    core sample properties (2); Organism characteristics (4); Organism characteristics: genetic (5); host
    description (8); host details (5); host disorder (1); Serology detection (1); Pointer to physical material (3);
    Reference (3).
- **`external` or `gap`.** The runs classify their unmapped fields very differently: Opus 41 `external` and 187
  `gap`; Sonnet 232 and 1; DeepSeek 238 and 8; Codex + gpt-6.2-sol 174 and 4; Codex + gpt-6.2-astra 211 and 0 (`disposition` column of each
  `curation.main.tsv`).

Every pair per run: [reports/generalisation/summary-ERC000011.md](reports/generalisation/summary-ERC000011.md)
and [summary-ERC000056.md](reports/generalisation/summary-ERC000056.md). They are made by
`generalisation_summary.py`.

## In plain words

- **Ran end to end.** The skill ran unchanged on both checklists with five agents; all ten runs ended `ok`. Each
  gave a file with 0 validator errors and a no-match row for every field and every source property it did not map.
- **How much each agent asserts.** Codex + gpt-6.2-sol asserts the most pairs, DeepSeek the fewest; Sonnet, Opus and Codex + gpt-6.2-astra
  lie between. On the small checklist the pairs nest (DeepSeek within Sonnet within Codex and Opus); on the large
  one most of the spread is Codex pairs that no other run asserts.
- **Big checklist.** On the 273-field checklist the share of fields with a positive row is small for every agent
  (10 % to 35 %). Most MIxS food fields describe measurements that a BioSample record has no property for.
- **Open points the runs raised.** Their `NOTES.md` files name some unclear points in the skill:
  - what `label` means for ENA fields (`<LABEL>` or `<NAME>`);
  - `subject_type` for RDF properties;
  - no example no-match row in the curation template;
  - how to classify hundreds of unmapped target fields as `external` or `gap`.

  What each point rests on, and what is open: [docs/learnings.md](../../docs/learnings.md), L34–L37.
- **Codex + gpt-6.2-astra on ERC000053.** It was later also run on the main target with the iteration-7 inputs (3 attempts):
  [BENCHMARK.md](BENCHMARK.md#results-a-iteration-7-against-reference-171).

## Not scored, and why

- **Precision, recall and predicate agreement.** These need a reference set. None exists for ERC000011 or
  ERC000056.
- **Transfer score** (`judge_run.sh` / `score_transfer.py`). The judge needs test records and expected values for
  the target (`fixtures/<target>/`). They exist only for ERC000053. Writing them for the new checklists would mean
  writing reference answers, which this test was not meant to do.
- **Correctness.** Agreement between agents is not correctness. No person has checked any of these rows.

## Limits

- One attempt per agent and checklist. In iteration 7, recall within one agent varied by several points between
  attempts.
- Opus is the author model; Codex + gpt-6.2-astra and Opus were added after the first six runs had been summarised.
- The same project lead set up, ran and summarised the test.
- The project-rule validator result was read from each run's own folder, which is not archived (only the SSSOM,
  curation, coverage and notes files are). The conformance result can be re-run from the archive.
- Wall times depend on provider load; the Opus reruns ran in the evening, the other runs in the afternoon.

## Open follow-ups

Not started; recorded so they can be picked up later.

1. **Score the runs.** Write a small reference mapping for ERC000011 (30 fields), have it checked by people, and
   score the five runs against it. ERC000056 stays unscored unless a reference is written for it too.
2. **Skill points the runs found unclear** ([learnings L36](../../docs/learnings.md)): when an unmapped field is
   `gap` or `external`; whether to use the ENA field `LABEL` or `NAME`; an example no-match row in the curation
   template. Changing them makes a new skill version, which then needs a probe run before any new benchmark.
3. **Loose candidates not checked** ([learnings L35](../../docs/learnings.md)): for example
   `observed_biotic_relationship`, `known_pathogenicity` and `sampling_time_point` on ERC000056.

## Files

- `runs/generalisation-ERC000011/`, `runs/generalisation-ERC000056/`: `BRIEF.md`, `FROZEN.tsv`, and one folder per
  agent (`sonnet`, `codex`, `codex-astra`, `pi-deepseek`, `opus-high`) as written by `archive_run.sh`.
- `reports/generalisation/`: checklist field counts, model evidence and the two summaries.
- Re-run the summaries from the repository root (writes to standard output; `--out FILE` writes a file):

  ```
  for id in ERC000011 ERC000056; do
    G=skill-eval/blind-test/runs/generalisation-$id
    python3 -I skill-eval/blind-test/generalisation_summary.py --xml sources/ENA_$id.xml --prefix $id \
      sonnet=$(ls $G/sonnet/*.sssom.tsv) codex=$(ls $G/codex/*.sssom.tsv) codex-astra=$(ls $G/codex-astra/*.sssom.tsv) \
      pi-deepseek=$(ls $G/pi-deepseek/*.sssom.tsv) opus-high=$(ls $G/opus-high/*.sssom.tsv)
  done
  ```
