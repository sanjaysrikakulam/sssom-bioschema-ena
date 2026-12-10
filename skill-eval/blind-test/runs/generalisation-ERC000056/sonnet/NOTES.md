# NOTES

Run: BioSchemas BioSample 0.2-DRAFT → ENA ERC000056, offline, no downloads, nobody to ask. Review is **provisional (0 of 2)**.

## Results
- Source inventory: 60 properties (7 own, 53 inherited: Sample 37, BioChemEntity 5, Thing 11). Target: 273 fields (2 mandatory).
- Set: `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000056.sssom.tsv` (311 rows, snapshot `mapping/versions/0.1.0/`).
  Positive rows: exactMatch 8, narrowMatch 31, broadMatch 1, relatedMatch 2 (closeMatch 0). No-match: 36 source properties, 233 target fields (232 external, 1 gap).
- `validate_sssom.py`: 0 errors, 3 expected warnings (TODO creator, no author, no reviewer). sssom-py not installed (owner: no).
- Mandatory fields: collection_date = direct (dateCollected); geographic_location_country_andor_sea = lookup (locationOfOrigin address country).
- Rebuild of the snapshot copy is byte-identical; manifest checks.
- Filled workbook: `protocol/GBH2026-mapping-checklist-filled.xlsx`, `protocol/protocol.md`. Open placeholders: participant name, institution, ORCID; reviewers; licence; hosting; maintenance.
- Decisions to confirm: `protocol/owner_questions.md`; conventions: `protocol/conventions.md`.

## Calls I made on the owner's behalf
1. Licence: none chosen (unspecified IRI); Pre-mapping C9 "no". Hosting, protocol sharing, maintenance: deferred/not applicable.
2. Prior art: status unknown (offline).
3. Pre-mapping C20 answered "automated" (no person in the loop); justification `semapv:UnspecifiedMatching`.
4. Project conventions C1–C7 (identifier key contract, linked items, NCBI termCode, joint lat/long, confirmations, literal readings). All conditional rows depend on the submitter or record confirming a condition; scores 0.50–0.60.
5. Host rows (scientificName, associatedPhenotype, associatedDisease, developmentalStage → host_*) asserted as selector rows.
6. experimentalPurpose read literally (→ study_design exactMatch); purpose reading as a separate conditional row.
7. collectionMethod → narrowMatch (source covers "conditions" too); environmentalSystem → broad-scale by default; elevation → elevation by default.
8. `additionalProperty` kept as transport (no-match); `isControl` no row; `sample_source_material_category` marked `gap`.
9. The unmapped 232 target fields are all `external` (submitter/lab records) rather than split further.
10. Weighting 0.75 applied to inherited properties by the builder; `mapping_set_id` minted (w3id, not registered); target ids `ERC000056:<NAME>` and prefix `enachecklist` minted; set comment says so.
11. Inventory ids follow the BioSchemas page namespaces: own properties `bioschemastypesdrafts:` (https) and Sample properties `bioschemastypesdraftshttp:` (http); real markup IRIs are `http://schema.org/<name>`.

## Skill: unclear or missing
- The SKILL text says `build_sssom.py` needs `base_confidence` ≥ 0.5 for positive rows, while the rubric says below 0.50 is not asserted; consistent, but the skill never says what to do for a plausible 0.4 candidate other than naming it in a no-match comment.
- No guidance on how to classify hundreds of unmapped target fields: `external` vs `gap` for "the submitter observes it" is ambiguous; I used external for submitter/lab origins.
- The skill's rubric does not say whether a dedicated candidate with a different referent for only some records (e.g. host rows) should be asserted when the owner said "assert"; I asserted and flagged them.
- `extract_bioschemas_type.py` gives empty ranges for inherited Thing/BioChemEntity properties when no JSON-LD is supplied (only the HTML ranges survive); the BioChemEntity and Thing ranges used in rows come from the HTML page. The 'Phenotype' type is a draft type whose definition is not pinned.
- The Review C9 dropdown comma quirk is documented; answered "deferred" so it did not matter.
- Pre-mapping C18 note records level 2 as the skill asks; the checklist has no dedicated strictness cell.
- Inventory check: the HTML page parser found four "Properties from" groups (BioSample, Sample, BioChemEntity, Thing), matching 7+37+5+11.
