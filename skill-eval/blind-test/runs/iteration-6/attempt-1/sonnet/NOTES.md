# NOTES: BioSample 0.2-DRAFT → ERC000053

## Result
- Set: `mapping/biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (v0.1.0, 89 rows), curation `mapping/curation.main.tsv`, snapshot `mapping/versions/0.1.0/` (rebuild from its own config is byte-identical).
- `validate_sssom.py`: 0 errors, 3 expected warnings (TODO creator, no author, no reviewer). sssom-py not installed (owner's answer), so it was not run.
- Inventories: 60 source properties (7 own, 53 inherited: Sample 37, BioChemEntity 5, Thing 11); 42 target fields (10 mandatory, 3 recommended, 29 optional).
- Positive rows: exactMatch 4, closeMatch 1, broadMatch 2, narrowMatch 25; 46 no-match source properties; 11 external target fields (no gaps). All 10 mandatory fields have a conditional row; `specimen_voucher` (recommended) is external.
- Review: provisional (0 of 2); all rows `semapv:UnspecifiedMatching`, no author/reviewer. Open TODOs: participant name, institution, ORCID, role on the Top sheet; creator in the set header.
- Workbook: `protocol/GBH2026-mapping-checklist-filled.xlsx`, `protocol/protocol.md`; answers in `protocol/checklist_answers.yaml`. Review/Hosting/Maintenance are `deferred` with notes.

## Calls I made for the owner (please check)
- Licence: none chosen, `https://w3id.org/sssom/license/unspecified`; Pre-mapping C9 = "no".
- Prior art: status "unknown" (offline, nothing supplied).
- Pre-mapping C20 "other" (AI-drafted, no human yet) instead of human-in-the-loop; C6 "to be determined later".
- Reading of `locationOfOrigin`: literal, i.e. the collection location → `geographic_location_*`; the `original_*` fields only under an ex-situ condition (record or submitter). `dateCollected` likewise defaults to `collection_date`.
- `anatomicalStructure`/`anatomicalSystem` → `organism_part` as broadMatch (target also covers substances); `collectionMethod` → `sample_collection_method` as narrowMatch (source adds "conditions"); `developmentalStage` → `lifestage` closeMatch (free text → 23-value list). These could be argued as exact at level 2.
- Conditional rows asserted (owner's choice) at 0.50–0.60: contributor → coordinator/identifier roles (+ affiliations), isRelatedTo → relationship/derived_from/symbiont_of, sameAs → sample_same_as, project → project_name, GeoShape.line → start/end lat/long, original_* rows, identifier(`tolid`) → tolid.
- Not asserted: generic carriers (`additionalProperty`, `alternateIdentifier`, untyped `identifier`) → gal, gal_sample_id, specimen_id, bio_material, specimen_voucher, culture_or_strain_id, symbiont: left external with the candidate named. Only the `tolid` key contract is written (`protocol/conventions.md`).
- `studyTitle` → `project_name` not asserted (nothing says a study is a project); `hasPart`/`isPartOf` not routed to a relationship field.
- Taxon-related properties (scientificName, taxonomicRange), name, description: no-match because their ENA homes are in the sample object, out of scope.
- Minted ids `ERC000053:<field>` under `…/ERC000053#`; `mapping_set_id` is a provisional w3id-style IRI, not registered.
- Inherited weighting 0.75 applies to all 53 inherited properties (the builder does it; no hand-typed numbers).

## Unclear or missing in the skill
- The skill's "Pre-mapping" cell guidance has no value for checklist cells whose answer is "none yet" in URI fields (Pre-mapping C10, Top sheet D–F); I used `deferred` with notes, which the checker accepts.
- `base_confidence` must be ≥ 0.5 in the builder, so weak selectors sit exactly at 0.50; the rubric says "below 0.50 do not assert", consistent but leaves no room under the project-convention cap of 0.60.
- The rubric does not say how a single source property that feeds both ordinary and "original"/start-end targets should record the routing; I put it in `value_transformation`, with combination `alone`/`joint`.
- `combination` for a row with an internal fallback (region/locality) is ambiguous; I used `alone` and put the fallback in `value_transformation`.
- No-match rows must use `skos:exactMatch` as a dummy predicate (builder rule); it reads oddly in the file.
- The workbook read-back needs `fill_checklist.py --dump` since openpyxl is not available to `python3 -I`.
- Nested definitions: Person, Organization, Place, GeoCoordinates, GeoShape, PostalAddress, ResearchProject, PropertyValue and Country were pinned and read; Grant and the Sample/BioChemEntity parent types' own definitions were not pinned (Grant, MedicalCondition, Phenotype are only in no-match rows, so no mapping depends on them).
