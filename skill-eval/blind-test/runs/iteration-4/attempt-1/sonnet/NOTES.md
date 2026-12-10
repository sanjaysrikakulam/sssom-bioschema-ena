# NOTES: calls made for the owner, and problems with the skill

## Result
- Set: `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (92 rows), version 0.1.0, snapshot in `mapping/versions/0.1.0/`.
- Inventories: 60 source properties (7 own, 53 inherited: BioChemEntity 5, Sample 37, Thing 11); 42 target fields (10 mandatory, 3 recommended, 29 optional).
- Positive rows: 28 (relatedMatch 19, exactMatch 4, broadMatch 2, narrowMatch 2, closeMatch 1); no-match 45 (source side); external 19 (target side).
- Validator: 0 errors, 3 expected warnings (TODO creator, no author, no reviewer). Rebuild from the snapshot is byte-identical (`cmp`). Manifest check OK.
- All 10 mandatory fields have a conditional route; recommended `specimen_voucher` is external; `geographic_location_latitude/longitude` are conditional.
- Review: **pending, provisional (0 of 2)**. Justification is `semapv:UnspecifiedMatching`. Participant name, institution and ORCID are TODO.

## Owner's decisions I followed
Scope (all 60 properties, all 42 fields), base confidence with inherited ×0.75 (builder computes), level 2, SKOS direction and one row per pair with NoTermFound rows, assert conditional rows with base ≤ 0.60 for project conventions.

## Calls I made on the owner's behalf (please check)
1. **Target scope bounded to the 42 ERC000053 fields; no second set for ENA sample-object fields** (TAXON_ID, SCIENTIFIC_NAME, TITLE, DESCRIPTION, alias). The brief says "all ERC000053 fields". The skill says to build the core set unless the task bounds the target. I read the brief as bounded. Consequence: `scientificName`, `taxonomicRange`, `name`, `description` are no-match rows that point to the sample object. ENA needs TAXON_ID for a real submission, so this set alone is not enough for a submission. Building the second set is a small follow-up.
2. **Licence CC BY 4.0** for the mapping set (no choice in the brief). Source file licences are `TODO` in `sources/manifest.tsv`.
3. **Provisional `mapping_set_id`** `https://w3id.org/gbh2026/mappings/...` (not registered); minted target CURIEs `ERC000053:<field NAME>` under `https://w3id.org/gbh2026/ena-checklist/ERC000053/` and set CURIEs `bioschemastypes:0.2-DRAFT`, `enachecklist:ERC000053`.
4. **Project conventions C1–C5** (`protocol/conventions.md`): `propertyID` values `ToLID` and `GAL_sample_id` as selectors for `tolid` and `gal_sample_id`; relation kind taken only from record text or the submitter; earlier-event condition; ` | ` to join several collectors; latitude/longitude as `joint`. All scored 0.50 (cap 0.60). These are my inventions for the owner to confirm.
5. **Predicate calls that could be argued the other way:** `anatomicalStructure`/`anatomicalSystem` → `organism_part` as broadMatch (target also covers "substance arising from an organism"); `collectionMethod` → `sample_collection_method` as narrowMatch (source adds "conditions"); `locationOfOrigin` → `…region_and_locality` as narrowMatch; `developmentalStage` → `lifestage` closeMatch (23-value list). A reviewer who reads these wording differences as irrelevant at level 2 would make them exactMatch.
6. **Start/end marine coordinates left external**, although the owner asked to assert conditional rows. A condition "the submitter says this is the start of the sampling event" would be nothing the record can show, and a single point can't feed both start and the ordinary field. Same reasoning for specimen_id, specimen_voucher, proxy_*, bio_material: they name another object than the sample record.
7. **Asserted earlier-event rows** (`original_collection_date`, `original_geographic_location*`) from `dateCollected`/`locationOfOrigin`, base 0.55. The source word "originally" in `locationOfOrigin` is read as plain place of collection.
8. **`isRelatedTo` → sample_same_as / sample_derived_from / sample_symbiont_of** asserted at 0.50 on a stated relation kind. The `sameAs` → `sample_same_as` row (INSDC/BioSamples URL, 0.60) is the only selector based on a published namespace.
9. **Nested schema.org properties** (GeoCoordinates.latitude/longitude/elevation, Place.address.*, Person.affiliation, ResearchProject.name, PropertyValue.propertyID) come from my knowledge of schema.org, not from the pinned sources, which list only the BioSample property roster. Not verified offline; the comments say so.
10. **Checklist answers:** Pre-mapping C20 "other" (AI-drafted, not human-in-the-loop); C4 "unknown" (offline, no prior-art search); C9 "other" (licence is my call); everything from Review onward `deferred` with a note. Mapping C8 (time taken) was not measured.
11. sssom-py was **not installed** and I did not install it (offline, no downloads); only `validate_sssom.py` was run. The skill says to ask the user; nobody could be asked.

## Unclear or missing in the skill
- `fill_checklist.py` wants notes keyed by the **answer cell** (C8), though `checklist_cells.yaml` says `notes_column: D` and the docs describe notes next to the answer; a first attempt keyed by D failed. The Top sheet needs a note for every deferred cell (21 of them), which is noisy.
- Setting the owner's "conditional rows" choice and the transport exception pull in opposite directions for typed identifiers (rubric "Typed values from generic carriers" says assert under a project key convention; "Transport" says a key name alone stays external). I resolved it by asserting only for `ToLID`/`GAL_sample_id` on the sample's own identifier and keeping everything else external. A clearer test would help.
- No guidance on whether a field that is mandatory in ENA but lives in the sample object (organism) counts against coverage when the target is bounded to the checklist.
- The `disposition` rule for a closed-list conversion (`lookup` vs `conditional`) is silent on a local list; I used `conditional` throughout, so no row is `lookup` and no target is `gap`.
- The Top sheet mixes one column per phase with per-person rows; with one AI participant there is no obvious way to record agent vs human roles.
- Prior art could not be searched offline; `prior_art.md` says so instead of listing results.
