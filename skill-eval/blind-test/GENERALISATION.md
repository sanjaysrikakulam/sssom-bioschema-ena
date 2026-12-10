# Generalisation test: skill 7.0 on two other ENA checklists

**Question.** Does the frozen skill (version 7.0, the one iteration 7 ran) also work when the target is not
ERC000053? Same source (BioSchemas BioSample 0.2-DRAFT), same agents and command lines as iteration 7, two other
ENA sample checklists as targets. One attempt per agent and checklist, run blind on 2026-12-10.

**Status.** Six runs, all `ok`. **Not scored against a reference**: none exists for these targets. The numbers
below count what each run asserted and where the runs differ. They do not say which run is right.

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

## Setup

- **Skill.** 7.0, unchanged (content hash `c7419bf1…`, the same as `runs/iteration-7/FROZEN.tsv`).
- **Brief.** `BRIEF.md` with `ERC000053` replaced by the new accession in its 2 lines. Nothing else changed:
  `runs/generalisation-<id>/BRIEF.md`.
- **Run folder.** Built by `run_blind.sh`, with `BLIND_TARGET=ENA_<id>.xml` and `BLIND_BRIEF=<that brief>`.
  - It holds the target XML in place of `ENA_ERC000053.xml`, plus the other iteration-7 source files, the
    workbook and the skill.
  - It holds no reference, mapping, review or earlier run (folder listing checked).
- **Sandbox.** The same sandbox as iteration 7.
- **Agents.** The iteration-7 command lines: Claude Code + Sonnet, Codex + gpt-6.2-sol, and pi + DeepSeek v4.1
  flash. All six ran in parallel.
- **Inputs.** Hashed in `runs/generalisation-<id>/FROZEN.tsv`.
- **Lexical leak scan.** `leak_check.py` ran on the skill and on each brief, with an inventory made of the BioSample
  properties and the new checklist's fields.
  - ERC000011: no findings.
  - ERC000056: two FAIL lines, both checked and both false positives:
    - the rubric's weather-station tie example names "wind direction" as a field on both sides. ERC000056 has a
      field `wind_direction`, but BioSample has no such property, so no pair is given away;
    - `validate_sssom.py` uses the word "propagation" for SSSOM propagation conflicts. ERC000056 has a field
      `propagation` (the kind of reproduction).
  - The skill was not changed.
- **Log audit.** `audit_logs.py` found no tool call outside the run folder, except scratch files in the
  sandbox's own empty `/tmp`, and one DeepSeek call that names `/usr/bin/env`.

## Results

"Positive rows" means rows with a field. "No-match" means `sssom:NoTermFound` rows: (source) is a property with
no field, (target) is a field with no source property. The validator ran in conformance mode on the archived file,
and with the run's own config (project rules) in the run folder before it was removed.

### ERC000011 (30 fields)

| Run | Rows | Positive | No-match (source) | No-match (target) | Fields with a positive row | Mandatory covered | Validator | Wall time |
|---|---|---|---|---|---|---|---|---|
| Sonnet | 80 | 21 | 47 | 12 | 18 of 30 | 2 of 2 | 0 errors, 3 warnings | 4 min |
| Codex | 83 | 40 | 42 | 1 | 29 of 30 | 2 of 2 | 0 errors, 3 warnings | 9 min |
| DeepSeek | 81 | 12 | 51 | 18 | 12 of 30 | 2 of 2 | 0 errors, 3 warnings | 6 min |

The runs assert 40 distinct pairs in all.
- **All three agree** (same pair, same predicate) on 11 pairs, among them:
  - `dateCollected → collection_date` exactMatch;
  - `locationOfOrigin →` country, region and lat_lon, narrowMatch;
  - `sex → sex` exactMatch;
  - `collector → collected_by` exactMatch;
  - `cellType → cell_type` narrowMatch.
- **Nesting.** Every DeepSeek pair is also a Sonnet pair, and every Sonnet pair is also a Codex pair.
- **Codex only** (19 pairs). Codex has 19 pairs Sonnet lacks: mostly `taxonomicRange` to the strain-level fields
  (`strain`, `sub_strain`, `ecotype`, `lab_host`, `host_scientific_name`), `isPartOf` / `isRelatedTo` to
  `isolate` and `tissue_lib`, and `associatedPhenotype` to `serotype`, `serovar` and `mating_type`.
- **Different predicate.** One pair: `developmentalStage → dev_stage` (exactMatch from Sonnet and DeepSeek,
  narrowMatch from Codex).

### ERC000056 (273 fields)

| Run | Rows | Positive | No-match (source) | No-match (target) | Fields with a positive row | Mandatory covered | Validator | Wall time |
|---|---|---|---|---|---|---|---|---|
| Sonnet | 311 | 42 | 36 | 233 | 40 of 273 | 2 of 2 | 0 errors, 3 warnings | 6 min |
| Codex | 313 | 106 | 29 | 178 | 95 of 273 | 2 of 2 | 0 errors, 3 warnings | 9 min |
| DeepSeek | 312 | 29 | 37 | 246 | 27 of 273 | 2 of 2 | 0 errors, 3 warnings | 7 min |

The runs assert 113 distinct pairs in all.
- **All three agree** (same pair, same predicate) on 17 pairs, for example:
  - `dateCollected → collection_date` exactMatch;
  - `name → sample_name` exactMatch;
  - `sampleStorageTemperature → sample_storage_temperature` exactMatch;
  - `locationOfOrigin →` latitude, longitude, country, region and elevation, narrowMatch.
- **Shared pairs.**
  - Sonnet and Codex share 35 pairs, 29 with the same predicate. 7 pairs are Sonnet only, 71 Codex only.
  - DeepSeek shares 26 pairs with Sonnet and 27 with Codex.
- **Different predicates.** 8 pairs, among them:
  - `project → project_name` (exactMatch from Sonnet, narrowMatch from the others);
  - `studyTitle → project_name` (related / narrow / close);
  - `citation → relevant_electronic_resources` (broad / narrow / related);
  - `sampleQuantity → amount_or_size_of_sample_collected` and `→ area_sampled_size` (exactMatch from Sonnet and
    DeepSeek, narrowMatch from Codex).

Every pair per run: [reports/generalisation/summary-ERC000011.md](reports/generalisation/summary-ERC000011.md)
and [summary-ERC000056.md](reports/generalisation/summary-ERC000056.md). They are made by
`generalisation_summary.py`.

## In plain words

- **Ran end to end.** The skill ran unchanged on both checklists, and all six runs ended `ok`. Each run gave a
  file with 0 validator errors. It also has a no-match row for every field and every source property it did not map.
- **Agents differ as on ERC000053.** Codex asserts the most pairs, DeepSeek the fewest, and Sonnet lies between.
  The pairs nest: what DeepSeek asserts, Sonnet mostly asserts too, and Codex adds more.
- **Big checklist.** On the 273-field checklist the share of fields with a source property is small for every
  agent (10 % to 35 %). Most MIxS food fields describe measurements that a BioSample record does not carry.
- **Open points the runs raised.** Their `NOTES.md` files name some unclear points in the skill:
  - what `label` means for ENA fields (`<LABEL>` or `<NAME>`);
  - `subject_type` for RDF properties;
  - no example no-match row in the curation template;
  - how to classify hundreds of unmapped target fields.

## Not scored, and why

- **Precision, recall and predicate agreement.** These need a reference set. None exists for ERC000011 or
  ERC000056.
- **Transfer score** (`judge_run.sh` / `score_transfer.py`). The judge needs test records and expected values for
  the target (`fixtures/<target>/`). They exist only for ERC000053. Writing them for the new checklists would mean
  writing reference answers, which this test was not meant to do.
- **Correctness.** Agreement between agents is not correctness. No person has checked any of these rows.

## Caveats

- One attempt per agent and checklist. In iteration 7, recall within one agent varied by several points between
  attempts.
- The same project lead set up, ran and summarised the test.
- The project-rule validator result was read from each run's own folder, which is not archived (only the SSSOM,
  curation, coverage and notes files are). The conformance result can be re-run from the archive.

## Files

- `runs/generalisation-ERC000011/`, `runs/generalisation-ERC000056/`: `BRIEF.md`, `FROZEN.tsv`, and one folder per
  agent (`sonnet`, `codex`, `pi-deepseek`) as written by `archive_run.sh`.
- `reports/generalisation/`: checklist field counts and the two summaries.
- Re-run the summaries from the repository root (writes to standard output; `--out FILE` writes a file):

  ```
  R=skill-eval/blind-test/runs
  python3 -I skill-eval/blind-test/generalisation_summary.py --xml sources/ENA_ERC000011.xml --prefix ERC000011 \
    sonnet=$R/generalisation-ERC000011/sonnet/biosample-0.2-draft_to_ena-erc000011.sssom.tsv \
    codex=$R/generalisation-ERC000011/codex/biosample-0.2-draft_to_erc000011.sssom.tsv \
    pi-deepseek=$R/generalisation-ERC000011/pi-deepseek/bioschemas-biosample-0.2_to_ena-ERC000011.sssom.tsv
  python3 -I skill-eval/blind-test/generalisation_summary.py --xml sources/ENA_ERC000056.xml --prefix ERC000056 \
    sonnet=$R/generalisation-ERC000056/sonnet/bioschemas-biosample-0.2-draft_to_ena-erc000056.sssom.tsv \
    codex=$R/generalisation-ERC000056/codex/biosample-0.2-draft_to_ERC000056.sssom.tsv \
    pi-deepseek=$R/generalisation-ERC000056/pi-deepseek/bioschemas-biosample_to_ena-erc000056.sssom.tsv
  ```
