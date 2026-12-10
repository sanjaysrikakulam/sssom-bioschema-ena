# NOTES: calls made on the owner's behalf, and skill observations

Run: BioSchemas BioSample 0.2-DRAFT -> ENA ERC000053, set version 0.1.0, 2026-12-10, offline, nobody to ask.
Drafted by an AI agent (Claude Sonnet 5.5). **No human has curated or reviewed anything: the review is provisional (0 of 2).**

## Result
- `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv`: 89 rows = 37 positive (exactMatch 6, closeMatch 1, broadMatch 2, narrowMatch 28), 45 source no-match, 7 target external, 0 gap.
- Inventories: 60 source properties (7 own, 53 inherited: 5 BioChemEntity, 37 Sample, 11 Thing); 42 targets (10 mandatory, 3 recommended, 29 optional).
- `validate_sssom.py`: 0 errors, 3 warnings (TODO creator, no author, no reviewer; all expected). sssom-py not installed (owner's answer), so `sssom validate` was not run.
- All 10 mandatory fields have a conditional row (none is a gap). The 3 recommended: lat/long and specimen_voucher are conditional.
- Rebuild of `mapping/versions/0.1.0` from its own config is byte-identical (`cmp`). Manifest check OK. Workbook: `protocol/GBH2026-mapping-checklist-filled.xlsx`, answers pass `--check-only` (I could only read it back through that check; openpyxl is not available for a cell dump).

## Open placeholders
Participant name, institution, role and ORCID (Top sheet, `creator_label: TODO`); no licence (manifest licences are `TODO: check the licence`; set licence `unspecified`); `mapping_set_id` is provisional and unregistered; Review, Hosting, Maintenance all `deferred` with notes.

## Calls I made (owner to check)
1. Licence: none chosen (default). Pre-mapping C9 = "no".
2. Prior art: status unknown (offline, nothing supplied). No comparison with a human crosswalk was possible.
3. Strictness 2, conditional rows "assert", target scope = field list, weighting 0.75, no reviewers, no converter notes, no sssom-py: these are the owner's answers, recorded as theirs. Everything below is mine.
4. Mapping set id `https://w3id.org/gbh2026/mappings/bioschemas-biosample-0.2-draft_to_ena-erc000053` is invented as a provisional name (not registered). Target ids `ERC000053:<field>` are minted by this project.
5. Source property identifiers: the inventory uses the JSON-LD declared IRIs (own props `https://discovery...`, inherited Sample props `http://discovery...`). Inherited Sample properties were taken from the **Sample 0.3-DRAFT** JSON-LD supplied in `sources/`, though BioSample 0.2-DRAFT's parent version is not stated in my inputs; the page lists them and the extractor joined them.
6. `locationOfOrigin` reading ("originally collected"): I read it as the collection place of this sample (contrast with `itemLocation`, `locationCreated`), so it feeds the ordinary `geographic_location_*` rows; the ex-situ "original" reading is asserted separately as `original_*` rows under convention C4. A human-made crosswalk may read it the other way: that is the first owner question.
7. Selector rows were asserted (owner's choice) and rest on conventions I wrote in `protocol/conventions.md` (C1 `identifier`/propertyID for specimen_id, gal_sample_id, bio_material, specimen_voucher; C2 `isRelatedTo` kinds; C3 `contributor` roles for sample_coordinator and identified_by with affiliations; C4 original-event routing). None is published; all are capped at 0.50 (ToLID 0.55, published issuer). These are the most inventive rows; dropping C1-C3 would leave those targets `external`.
8. Marine Event start/end rows are asserted from `GeoShape.line` (joint, 0.50). The source never says a line is a sampling-event path.
9. `lifestage` is `closeMatch` (free text/number -> 23-value list); `organism_part` is `broadMatch` from `anatomicalStructure` (target also covers substances) and from `anatomicalSystem` (0.60, second precedence); `habitat`, `sex`, `collected_by`, `collection_date`, `project_name`, `sample_collection_method` are level-2 `exactMatch` with the difference named in the comment. `collection_date` is exact though the target also accepts an interval.
10. `collecting_institution`, `geographic_location_*` parts, `elevation` are `narrowMatch` components, not exact.
11. Not mapped, with reasons in the rows: `scientificName`, `taxonomicRange`, `name`, `description` (ENA sample object, outside the field list); `submitter`, `datePublished` (ENA submission level); `studyTitle`/`studyID` (ENA study object); `cellType` -> `culture_or_strain_id` rejected (different kind); `hasPart`/`isPartOf` not treated as derivation; `proxy_voucher`/`proxy_biomaterial` left external (not asserted like the other relation rows because they need a collection ID of a different specimen, not a Sample record).
12. `additionalProperty` (generic key/value carrier) is a no-match row on purpose.
13. Worked example is invented illustration data. `depth`, `symbiont`, `gal`, `barcoding_center`, `culture_or_strain_id`, `proxy_*`: `external` (submitter), not `gap`.
14. Checklist cells: C20 answered `other` (AI-drafted, not "human-in-the-loop"); Pre-mapping C7 "Locally"; Mapping C8 (time taken) deferred, not measured.
15. Grant, CreativeWork, ImageObject, Enumeration, Action, MedicalCondition, Event, DataFeed definitions are not pinned; no row depends on them (listed in use_case.md).

## Unclear or missing in the skill / environment
- SKILL.md says to copy `assets/*` into the project; the sandbox refused a `cp` from the skill folder, so I recreated `inventory/prefixes.yaml` by hand from the template (content identical). The schema already existed in `sources/`.
- Ask-the-owner defaults say level 3 and "your call" for conditional rows; here the brief gave answers, so defaults were not used. The skill does not say where to record "owner's answer vs my call" except in prose; I made `protocol/decisions.md`.
- `build_sssom.py` rejects `base_confidence` < 0.5 but the rubric says weighted confidence below 0.5 is fine.
- The config template's `comment` skips point numbers (9), (10), and mentions (8) as optional; I kept the numbering.
- `subject_source` / `object_source` must be CURIEs; the template gives no guidance for a type page that has no IRI. I added prefixes `bioschemas:` and `ena:`.
- Tension in the rubric: "assert" selector rows vs the pitfall "inventing role conventions"; I followed "assert" but flagged each convention (call 7). A rule for how many generic-carrier targets to assert from one carrier (`contributor`, `identifier`, `isRelatedTo`) would help; the coverage report lists them as `conditional`, which can look like coverage.
- Coverage report: the last column header ("Submitter must still supply / note") is filled with `value_transformation` text, and field names mix label and NAME (e.g. `collected_by` vs `collection date`). Cosmetic.
- No script checks that a `joint` row's partner rows exist or that start/end rows share one source row; I checked by hand.
- `fill_checklist.py` has no cell dump of a filled workbook; I only had `--check-only` to read it back.
- The Review C9 comma quirk from the skill was not triggered (answer deferred).
