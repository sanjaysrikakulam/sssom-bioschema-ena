# NOTES

## Result
- `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv`: 97 rows. Positive: 52 (exactMatch 5, closeMatch 1, broadMatch 2, narrowMatch 43, relatedMatch 1); 41 source properties with no target; 4 target fields without a source (external).
- Inventories: 60 source properties (7 own, 5 BioChemEntity, 37 Sample, 11 Thing; match the page's four "Properties from" groups); 42 target fields (10 mandatory, 3 recommended, 29 optional).
- All 10 mandatory fields have a row: sex, collection_date (direct); organism_part, lifestage, project_name, collected_by, collecting_institution, habitat, region_and_locality (conditional); country (lookup). No mandatory field is a gap.
- `validate_sssom.py`: exit 0, 0 errors, 3 expected warnings (TODO creator, no author, no reviewer). sssom-py not run (owner: not installed).
- Snapshot `mapping/versions/0.1.0`; rebuilt from the copy: byte-identical (`cmp`). Manifest check OK. Workbook `protocol/GBH2026-mapping-checklist-filled.xlsx` (+ `protocol/protocol.md`); answers pass `--check-only`; read back with `fill_checklist.py --dump` (openpyxl is not installed).
- Review is provisional (0 of 2); rows are `semapv:UnspecifiedMatching`; no ORCIDs, names or reviewers invented (TODO placeholders in header and workbook).

## Calls made on the owner's behalf (details and options in `protocol/owner_questions.md`)
1. Wrote conventions C1-C6 (conditional rows, "assert"), capped at 0.50-0.60.
2. Level 2 judgements: collectionMethod narrowMatch; anatomicalStructure/anatomicalSystem broadMatch; developmentalStage closeMatch (23-value list); project exactMatch, studyTitle relatedMatch; sex/habitat/collector/dateCollected exactMatch.
3. locationOfOrigin read literally (sampling site); original_* only on documented earlier event.
4. Start/end fields asserted from GeoShape.line with confirmed order.
5. maintainer/contributor/isRelatedTo/hasPart/isPartOf asserted as role/relation carriers; `additionalProperty` left as transport (no-match); `instrument`, `itemLocation`, `studyID`, `name`, `description`, `dateCreated` etc. left no-match with reasons.
6. Four targets `external` (symbiont, barcoding_center, culture_or_strain_id, depth), none `gap`.
7. Defaults: no licence, no reviewers, prior art "unknown", unregistered provisional `mapping_set_id`, checklist C20 "other", Mapping C8 "not recorded". Weighting 0.75 for inherited, as the owner said.
8. Source ids: Sample properties use the `http://discovery.biothings.io/...` form that the Sample JSON-LD declares, own properties the `https://` form (builder adds identity notes).
9. Target ids minted by this project: `ERC000053:<field NAME>`.

## Unclear or missing in the skill
- The builder allows one row per subject-object pair, but the rubric speaks of alternative paths for one pair (e.g. Place.address vs Place.name for region/locality). The skill does not say how to record them; I merged them into one row with a precedence in `value_transformation` and one score for the best path.
- No guidance on one score when merged paths differ in strength (I used the best path and named the weaker ones in the comment).
- Source inventory takes inherited Sample properties from the Sample 0.3-DRAFT JSON-LD while the type is BioSample 0.2-DRAFT; the pinned page says "Sample 0.3-DRAFT", so this is consistent, but the version pairing is only visible in the page.
- Rubric asks the INSDC country list and ISO code list for the country lookup; neither is among the pinned inputs, so the lookup is stated but not checked.
- `fill_checklist.py` rejects `deferred` without a note on every Top-sheet cell, so 18 near-identical notes were needed; a note per phase column would be enough.
- `checklist_cells.yaml` has no cell for Mapping "time taken" guidance when nobody timed it; I wrote "not recorded".
- The rubric does not say where a published but unpinned namespace (INSDC record URLs for sameAs) falls between "ordinary bands" and the 0.60 cap; I used 0.55.
- openpyxl is not installed, so the workbook could only be read back with the skill's `--dump`.
