# NOTES: calls made, decisions, and skill gaps

## What was produced

| Path | What it is |
|---|---|
| `inventory/source_properties.tsv` | 60 BioSchemas `BioSample` 0.2-DRAFT properties: 7 own, 53 inherited (Sample 0.3-DRAFT, BioChemEntity, Thing) |
| `inventory/source_properties.all.tsv` | The full extraction before scoping (the brief scoped all inherited properties, so this equals the in-scope file) |
| `inventory/target_fields.tsv` | 42 ERC000053 fields: 10 mandatory, 3 recommended, 29 optional |
| `mapping/curation.main.tsv` | 93 curation rows: 15 positive, 50 source no-match, 28 target no-match |
| `mapping/set_config.main.yaml` | Set config, metadata, weight 0.75, extension slots |
| `mapping/bioschemas-biosample_to_ena-erc000053.sssom.tsv` | Built SSSOM 1.0 mapping set (93 rows) |
| `mapping/coverage_report.md` | Per-target status report, mandatory/recommended table, unmapped sources |
| `mapping/worked_example.md` | One fictional record and where each value lands |
| `mapping/versions/0.1.0/` | Immutable snapshot with config, curation, inventories, schema, report, example, answers, review record, protocol notes, manifest and the raw source files (manifest check passes inside the snapshot) |
| `protocol/use_case.md` | Actors, scenario, scope, success criteria |
| `protocol/prior_art.md` | Prior-art status (unknown) |
| `protocol/decisions.md` | Owner answers and designer's calls |
| `protocol/checklist_answers.yaml` | GBH2026 checklist answers |
| `protocol/GBH2026-mapping-checklist-filled.xlsx` | Filled workbook, generated from the answers |
| `protocol/protocol.md` | Markdown rendering of the answers |
| `review/review_record.md` | Pending review record, provisional (0 of 2) |
| `sources/manifest.tsv` | 23 pinned source files with URL, retrieval date, sha256; licences still `TODO` |
| `NOTES.md` | This file |

## Owner answers used as given
Source scope = BioSample own + all inherited; strictness level = 2; conditional rows = assert; target scope =
ERC000053 only, no second set; weighting = inherited × 0.75; reviewers = none named; converter notes = not wanted;
sssom-py = not installed, do not install.

## Calls made on the owner's behalf

1. **Licence.** No licence was chosen. The set uses `https://w3id.org/sssom/license/unspecified`; Pre-mapping C9 is
   `"no"` with a note, C10 shows the placeholder. The owner decides the real licence.
2. **Review status.** No review has happened. `review/review_record.md` says *provisional (0 of 2)*; Review C3–C9
   are `deferred` with notes; rows keep `semapv:UnspecifiedMatching`, empty `author_id`/`reviewer_id`; no
   `--promote`. An AI check, including this run's structural validation, counts as 0.
3. **Mapping-set id.** Used the provisional, unregistered
   `https://w3id.org/gbh2026/mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053/0.1.0`.
4. **No second set.** The owner bounded the target to ERC000053. Values that belong to the ENA sample object
   (taxon, sample title/alias) are named in source no-match comments; no ENA-sample-object set was built.
5. **Ordinary vs original location fields.** `locationOfOrigin` feeds the ordinary `geographic_location_*` and
   `elevation` fields (a latitude, longitude, region/locality, country or elevation is a component of the
   location). The `original_*` fields stay `external` and their comments carry the routing rule: if the submitter
   says the specimen is from a zoo, botanic garden or culture collection with a known origin elsewhere, the same
   source path is the original location and must be routed there instead. One source value is not asserted into
   both an ordinary and an earlier-event field. `original_collection_date` is also `external`: `dateCollected` is
   this collection event, not a separately recorded earlier date.
6. **`collecting_institution`.** Asserted as a `narrowMatch` from `collector`: `collector.affiliation.name` when
   the collector is a Person, `collector.name` when it is an Organization. Base 0.60 (weighted 0.45 for an
   inherited property). This is a designer's call: the source range declares Person|Organization and schema.org
   publishes `Person.affiliation`, but the "Organization is itself the institution" reading is a convention. The
   alternative would be to leave the field `external` with the same candidate named.
7. **Generic carriers are not mapped to typed fields.** `additionalProperty`, `identifier`,
   `alternateIdentifier`, `sameAs`, `url`, `name` and the generic link properties are no-match rows. The typed
   target fields (`specimen_id`, `gal_sample_id`, `tolid`, vouchers, `culture_or_strain_id`) are `gap`/`external`
   with those candidates named, not asserted. No project-written `propertyID` key convention was invented.
8. **`sample_coordinator` / `sample_coordinator_affiliation`.** Left `gap`/`external`: `submitter` (registers the
   sample), `maintainer` (responsible for the sample) and `contactPoint` (contact for information) are different
   roles, and no source property names a sample coordinator.
9. **Relation fields.** `relationship`, `sample_symbiont_of` and `sample_derived_from` are `gap`: the generic
   links `isRelatedTo`, `isPartOf` and `hasPart` do not declare the relation kind (parental, sibling, symbiont-of,
   derived-from) or reliably an INSDC sample reference. `sample_same_as` is `external`: `sameAs` is an identity
   URL for this item, not an equivalent sample.
10. **`project_name` precedence.** Two positive rows: `studyTitle` (Text, exact, direct, first) and `project`
    (ResearchProject → its name, exact, conditional, alternative). Both are `alternative`; the
    `value_transformation` names the precedence.
11. **`lifestage` and `sample_collection_method` are `narrowMatch`.** The target is a controlled kind/part of the
    source's broader value (life stage from a fixed list; method rather than "conditions and methods"). They are
    not `closeMatch`, because the ordered tests put a narrower target at test 3 before test 5.
12. **`organism_part` is `broadMatch`.** `anatomicalStructure` (organ/tissue) is a kind of organism part; the
    target is wider because it also covers substances and excludes cells. `anatomicalSystem` is not mapped (a
    system is not a part) and `cellType` is not mapped (cells are excluded).
13. **Prior art.** Recorded as unknown. The run was offline and no existing BioSample→ERC000053 crosswalk was
    supplied; no comparison is claimed.
14. **Hosting and maintenance.** Nothing has been published. Hosting and Maintenance checklist cells are
    `deferred` with notes saying the owner decides.
15. **Dates.** Mapping and protocol date 2026-12-10. Source retrieval dates are from `sources/SOURCES.tsv`
    (2026-12-08/09).
16. **Checklist answers.** `C4 unknown` (no prior art supplied), `C6 to be determined later`, `C7 not applicable`
    (nothing published), `C11 not applicable` (not shared), `C13/C15 yes`, `C17 SSSOM`, `C18 using a vocabulary`,
    `C19 SKOS`, `C20 automated` (AI-drafted rows + deterministic scripts, human review pending). Top-sheet
    participant name/ORCID are `TODO` or `deferred`; no names or ORCIDs were invented.
17. **No converter notes / test records.** The owner did not want them, so there is no `mapping/test_records.tsv`
    and no converter-notes file. Value handling beyond the field-selecting condition is deliberately absent.
18. **No sssom-py.** It is not installed and the brief forbids installing it. Validation is by the skill's
    `validate_sssom.py` only (exit 0, 3 expected warnings). This is recorded for the owner.
19. **Manifest licences.** All 23 source manifest rows have `licence = TODO: check the licence`. No licence
    information could be verified offline; the skill says to keep the licence `TODO` until checked.
20. **`subject_type`.** Omitted from the header. The builder only supports a header-level `subject_type`, and the
    skill warns that a header value also types the `sssom:NoTermFound` sentinel; the builder leaves the sentinel
    rows' `subject_type` blank, so a header value would be misleading. Real subject rows therefore have an empty
    `subject_type` column. This is a small provenance gap; the rows are RDF properties by construction.

## Things in the skill that were unclear or missing

1. **Per-row `subject_type` vs the sentinel.** The skill says "put the type on rows instead" of a header value, but
   `build_sssom.py` only reads `subject_type` from the config and writes it on real-subject rows only. There is no
   curation column for it. The result is an empty `subject_type` column, which is valid SSSOM but less informative
   than the skill's advice implies.
2. **Snapshot completeness.** `snapshot.py` copies the config, curation, inventories and schema, but not the raw
   source HTML/XML/JSON-LD that produced the inventories. The skill's prose says "every input"; the script's
   rebuild only needs the inventories/curation. I added `sources/manifest.tsv` and `sources/SOURCES.tsv` as extras
   for provenance, but the raw sources are not in the snapshot. A future rebuild from the snapshot cannot
   re-extract the inventories; it can only rebuild from the frozen inventories.
3. **`coverage_report.py` does not show confidence.** It shows disposition status only. The weighted confidence
   (and the fact that some inherited rows fall below 0.50 after ×0.75) is visible in the SSSOM file and the worked
   example, not in the coverage report. The rubric says a weighted confidence below 0.50 is expected, but a reader
   of the report alone cannot see it.
4. **`fill_checklist.py --check-only` only requires notes for `deferred` and `other`.** A bare `"no"` or
   `"not applicable"` passes without a note. I added notes to the licence/hosting/sharing answers anyway.
5. **Level-2 controlled-list choice.** The rubric's ordered tests put a narrower target at `narrowMatch` (test 3)
   before the free-text-to-list `closeMatch` (test 5). For `developmentalStage → lifestage` and
   `collectionMethod → sample_collection_method` this reading is defensible, but another curator might call them
   `closeMatch`. The choice is recorded in the row comments; no owner was available to arbitrate.
6. **Agent affiliation paths.** The rubric covers "one agent per role" and "an affiliation the target ties to the
   role needs evidence that the organisation acted in that role", but it does not say how to treat a source
   `Person|Organization` carrier whose nested `Person.affiliation` is the target institution. I treated it as a
   type/role selector with a component path; a reviewer may prefer leaving `collecting_institution` external.
7. **"Originally collected" vs ordinary/original target fields.** `locationOfOrigin` says "originally collected",
   while ERC000053 has both ordinary and `original_*` location fields. The literal reading could send it to the
   `original_*` fields for every record; the routing rule I used sends it to the ordinary fields by default and
   to `original_*` only when the submitter states an elsewhere origin. This is the biggest judgement call in the
   set and is recorded in `protocol/decisions.md` and in the `original_*` no-match comments.
8. **No `protocol/conventions.md`.** No project-written key convention was used, so the file does not exist.
   `protocol/decisions.md` holds the routing/role conventions that were used.
9. **No `compare_sets.py` / `diff_sssom.py` run.** There is no earlier version to compare with. These scripts are
   only needed after a review-driven rebuild.
10. **No reference-validator run.** As instructed, sssom-py was not installed, so the only validator run is the
    skill's own. The brief's "validator run with 0 errors" refers to that run.

## Verification status

- `build_sssom.py mapping/set_config.main.yaml`: built 93 rows.
- `validate_sssom.py` live and snapshot files: **0 errors**, 3 expected warnings
  (`creator_label` TODO, missing `author`, missing `reviewer`).
- `manifest.py check sources/manifest.tsv`: **manifest OK** (23 files).
- `coverage_report.py`: 15 positive rows (`broadMatch` 1, `exactMatch` 6, `narrowMatch` 8); 50 source no-match and
  28 target no-match rows; all 10 mandatory ERC000053 fields have at least one asserted candidate.
- Snapshot `mapping/versions/0.1.0/`: copied to a temp directory, rebuilt from its own config,
  `cmp` against the snapshot SSSOM: **byte-identical**.
- `fill_checklist.py --check-only`: **answers OK**; filled workbook generated and read back by the script.
- Review: **provisional (0 of 2)**; no promotion; no human sign-off claimed.

## Open items for the owner
- Participant name and ORCID (creator/curator and the two reviewers).
- Final licence and a registered `mapping_set_id` (w3id) if the set is published.
- Whether the `collecting_institution` call and the ordinary/original location routing are acceptable.
- Whether the 50 source properties without a target are acceptable for the hackathon use case.
- Whether to build the second set for ENA sample-object fields later.
- Whether to maintain the crosswalk and where to host it.
