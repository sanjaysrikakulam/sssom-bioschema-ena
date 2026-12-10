# NOTES: calls made on the owner's behalf, and gaps in the skill

## Outputs
- `mapping/curation.main.tsv` (91 rows) -> `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv`; config `mapping/set_config.main.yaml`; validator: 0 errors, 3 expected warnings (TODO creator, no author, no reviewer).
- Positive rows: narrowMatch 31, exactMatch 5, broadMatch 4, closeMatch 1 (41 rows); 42 no-match source properties; 8 external target fields.
- `mapping/coverage_report.md`, `mapping/worked_example.md`, `mapping/test_records.tsv` (69 lines), `protocol/` (use case, prior art, conventions, answers, filled workbook `protocol/GBH2026-mapping-checklist-filled.xlsx`, `protocol/protocol.md`), `mapping/versions/0.1.0/` snapshot (rebuild from it is byte-identical).
- Counts: 60 source properties (7 own, 53 inherited: 5 BioChemEntity, 37 Sample, 11 Thing); 42 target fields (10 mandatory, 3 recommended, 29 optional). All 10 mandatory fields have a conditional or lookup route; the 3 recommended: geographic_location_latitude/longitude conditional, specimen_voucher external.
- **Review: pending, provisional (0 of 2).** Justification `semapv:UnspecifiedMatching`; participant name, ORCID, author and reviewer are TODO/unset.

## My calls (the owner gave no answer)
1. **Single set.** The owner bounded the target to ERC000053 fields, so I did not build a second set for the ENA sample-object fields (TAXON_ID, SCIENTIFIC_NAME, TITLE, DESCRIPTION, alias); no-match comments name where those values go (scientificName, taxonomicRange, description, name).
2. **sssom-py not installed** (no network): only `validate_sssom.py` was run.
3. **Licence** CC BY 4.0, set id `https://w3id.org/gbh2026/mappings/...` (provisional, unregistered), minted CURIEs `bsbiosample:type`, `ERC000053:<field>`, `ERC000053:checklist`.
4. **Prior art** not searched (offline); Pre-mapping C4 = unknown.
5. **Role handling.** Which generic agent feeds which role: `contributor` -> identified_by(+identifier_affiliation), barcoding_center, gal, and sample_coordinator (second); `maintainer` -> sample_coordinator (first). `submitter` and `contactPoint` feed nothing (their roles are not named by any field). `collector` is a specific property but I applied the one-agent-per-role rule to it too: several collectors -> submitter chooses one agent for both collected_by and collecting_institution, which costs collected_by the other collectors' names. Person only for identified_by and coordinator (the targets ask for an expert/coordinator name).
6. **Typed identifiers.** Keys `tolid` and `gal_sample_id` (conventions.md) from `identifier` (first) and `alternateIdentifier` (second); base 0.55/0.50. `specimen_id` left external (it names the specimen, a different object).
7. **Predicate calls that are borderline:** anatomicalStructure/System -> organism_part `broadMatch` (target also covers substances); collectionMethod -> sample_collection_method `narrowMatch` ("conditions and methods" is wider than "method"; exactMatch is defensible); developmentalStage -> lifestage `closeMatch` (free text -> 23-value list); sameAs -> sample_same_as `narrowMatch` (accession extracted from INSDC URLs); hasPart/isPartOf -> relationship `broadMatch`, isRelatedTo -> relationship `narrowMatch`.
8. **Earlier-event rows.** dateCollected -> original_collection_date and locationOfOrigin -> original_geographic_location(+lat/lon) are asserted as selector rows (0.55-0.60), since no other source property documents an earlier collection event. The ordinary field is then left to the submitter.
9. **Formats chosen by this project** (target fixes none): region and locality `<region>, <locality>`; habitat list joined with `; `; relationship text `<kind>: <id>`; original_geographic_location `Country | region | locality | name`. Offset times converted to UTC `Z`; values with more than 8 decimals or fractional seconds go to the submitter.
10. Nested type `Grant` (funding) is not pinned: decided as no-match with "type not pinned" in the comment. Country lookup (ISO code -> INSDC name) uses a list not pinned: disposition `lookup`.
11. Nothing was invented about people: creator is `TODO: participant name`.

## Unclear or missing in the skill
- Where `notes:` go in the answers file: keyed by the answer cell (e.g. `Review: C2`), not the notes column (D); the references say "notes: {Sheet: {Cell: note}}" but a check-only failure was needed to see it. Top sheet needs a note for every deferred cell (21 of them).
- The Top-sheet question set (per-phase participant rows) has no guidance on what to enter for an AI curator.
- `fill_checklist.py` reports "Protocol version: ?" unless `protocol_version` is a top-level answers key; not documented.
- `set_config.template.yaml` has `subject_source` as CURIE but gives no example for a type without per-term IRIs; I minted `bsbiosample:type`.
- No rule for combination when a row is both `alternative` (several sources for one target) and `joint` (name + affiliation from one agent); I used `alternative` for the coordinator rows and described the same-agent rule in the text.
- Rule 7 ("one agent per role") and `collector` as a specific property: unclear whether it applies; I applied it (call 5).
- The skill suggests extractor inventories carry no description for BioSchemas inherited rows; I read the nested-type pages directly (regex over the HTML) to confirm properties such as GeoShape.line and Person.affiliation.
- The `.scratch` generator script used to write the curation TSV was removed after use; the curation TSV is the source of truth.
