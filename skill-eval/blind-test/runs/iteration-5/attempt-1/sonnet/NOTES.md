# NOTES

Run: BioSchemas BioSample 0.2-DRAFT -> ENA ERC000053, set version 0.1.0, 2026-12-09. AI-drafted; **review pending
(provisional, 0 of 2)**. No author, reviewer, name or ORCID was invented (`creator_label` is a `TODO`).

## Results
- Inventories: 60 source properties (7 own, 5 BioChemEntity, 37 Sample, 11 Thing; 53 inherited), 42 target fields
  (10 mandatory, 3 recommended, 29 optional). The page lists 4 "Properties from" groups.
- 91 rows: 44 positive (35 narrowMatch, 6 exactMatch, 2 broadMatch, 1 closeMatch), 45 source no-match rows, 2 external
  target rows (`symbiont`, `depth`). Every target field has at least one positive row or an external row.
- `validate_sssom.py`: 0 errors, 3 expected warnings (TODO creator, no author, no reviewer). The snapshot rebuilds
  byte-identically (`cmp`). Source manifest check OK.
- Files: `mapping/curation.main.tsv`, `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv`,
  `mapping/set_config.main.yaml`, `mapping/coverage_report.md`, `mapping/worked_example.md`, `mapping/test_records.tsv`,
  `mapping/versions/0.1.0/` (snapshot), `protocol/` (use case, prior art, conventions, `checklist_answers.yaml`,
  `GBH2026-mapping-checklist-filled.xlsx`, `protocol.md`), `review/review_record.md`, `inventory/`, `sources/manifest.tsv`.
  The original workbook is left unchanged.

## Calls I made on the owner's behalf (please check)
1. **Strictness 2, assert conditional rows, 0.75 weighting, predicates, role/location/identifier rules**: taken from BRIEF.md, not mine.
2. **Scope bounded to the ERC000053 field list**; no second set for the ENA sample-object fields (TAXON_ID, SCIENTIFIC_NAME,
   TITLE, DESCRIPTION, alias). The brief says "all ERC000053 fields", which I read as bounding the target. The no-match
   rows for scientificName, taxonomicRange, description and name say where those values go. If you want them mapped, a
   second set is needed.
3. **Licence CC BY 4.0** and a provisional w3id-style `mapping_set_id`: the brief names neither.
4. **sssom-py not installed and nobody to ask**: only `validate_sssom.py` ran; no `sssom validate`.
5. **Prior art**: no network, so no search; `prior_art.md` says the absence of prior art is not established.
6. **Typed-identifier key contract (C4)**: `propertyID` values `tolid`, `gal_sample_id`, `specimen_id`, base 0.50 (project-written convention).
   `alternateIdentifier` is used only in its typed PropertyValue form (JSON-LD range) although the page lists only Text.
7. **Earlier-event convention (C6)**: `dateCollected` and `locationOfOrigin` feed the `original_*` fields (narrowMatch, 0.55) only on documented
   earlier-event evidence; then the ordinary fields go to the submitter.
8. **`contributor` role rows**: identified_by (+ affiliation), sample_coordinator (+ affiliation), barcoding_center, gal, all
   narrowMatch at 0.50-0.55 and joint where a name and its affiliation come from one agent. `maintainer`, `submitter`, `contactPoint` are not used.
9. **`isRelatedTo` rows** for relationship, sample_symbiont_of, sample_derived_from, specimen_voucher, proxy_voucher, proxy_biomaterial,
   bio_material, culture_or_strain_id (narrowMatch, 0.50-0.55, per-sample relation confirmation, identifier taken from the linked item).
   `hasPart`/`isPartOf` are no-match (part-whole is none of the target's relation kinds). Whether the voucher/material
   rows are worth asserting is the most doubtful call; they could be `external` instead.
10. **Predicate decisions to challenge**: anatomicalStructure/anatomicalSystem -> organism_part as `broadMatch` (target also covers
    substances; the system row is a lower-precedence alternative); developmentalStage -> lifestage `closeMatch` (free text to 23 values);
    project -> project_name `exactMatch` (sequencing project assumed to be the sample's project); `sameAs` -> sample_same_as narrowMatch at 0.60.
    `studyTitle`/`studyID` are not asserted as project_name.
11. Country code lookup (ISO to INSDC names) has no pinned table; the row is a `lookup` and unresolved codes go to the submitter.
    The GeoShape `line` point format (order of latitude and longitude) is not defined on the pinned page, so the rule requires the record or submitter to state it.
12. No-match disposition for `symbiont` and `depth` is `external`, not `gap`: the submitter supplies them.

## Skill: unclear or missing
- The skill says to build a second set for ENA core fields when scope is not bounded, but does not say what counts as bounded;
  "all ERC000053 fields" is ambiguous.
- No guidance on where `confirmed` evidence (role, relation, order of points) lives in real markup; I treated it as record-or-submitter
  confirmation without a schema. A converter needs a concrete place for it.
- The builder requires base_confidence >= 0.5 and rounds `confidence` to 3 decimals (0.85 x 0.75 = 0.638); the rubric does not mention either.
- `process.md` says fill the Mapping sheet; `fill_checklist.py` fills Top sheet cells as free text, with no dropdown or format check for dates or IDs.
- The test-record file has no checker; I verified the expected values by hand against the rows, not by running them.
- `coverage_report.md` prints the full value_transformation per row, making the mandatory-field table very wide.
- Reference validator setup needs network, which the offline brief forbids; the skill's "ask the user" step cannot be done non-interactively.
