# NOTES: calls made on the owner's behalf, and gaps in the skill

## Result
- `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (90 rows; snapshot `mapping/versions/0.1.0/`), curation `mapping/curation.main.tsv`, validator: 0 errors, 3 expected warnings (creator TODO, author/reviewer missing). A rebuild from the snapshot is byte-identical.
- Inventories: 60 source properties (7 own, 5 BioChemEntity, 37 Sample, 11 Thing); 42 target fields (10 mandatory, 3 recommended, 29 optional).
- 37 positive rows: narrowMatch 27, exactMatch 5, broadMatch 4, closeMatch 1. 43 source properties have no target (no-match); 10 target fields are `external`. All 10 mandatory fields have a conditional/lookup route; none is a gap.
- `protocol/checklist_answers.yaml`, filled workbook `protocol/GBH2026-mapping-checklist-filled.xlsx`, `protocol/protocol.md`, `mapping/coverage_report.md`, `mapping/worked_example.md`, `mapping/test_records.tsv` (49 lines, checked by hand only: no script runs them).
- **Review: pending, 0 of 2.** No reviewer was available; nothing was invented. Justification is `semapv:UnspecifiedMatching`; creator/author/reviewer/ORCID are TODO or empty.

## Calls I made (not the owner's)
1. **Licence** CC-BY-4.0 (owner gave none). Checklist Pre-mapping C9 is `other` with a note.
2. **Target scope bounded to the 42 checklist fields**; no second set for ENA sample-object fields (TAXON_ID, SCIENTIFIC_NAME, TITLE, DESCRIPTION, alias). The brief says "all ERC000053 fields", which I read as bounded. Consequence: scientificName, taxonomicRange, name, description, disambiguatingDescription are no-match rows that name the ENA sample object as the place. If you wanted that set, it still has to be built.
3. `mapping_set_id` is provisional (w3id, unregistered). Target ids `ERC000053:<field NAME>` and the prefix `ena:` are minted by this project.
4. **Predicates where the rubric was ambiguous:**
   - Country (`locationOfOrigin` -> geographic_location_country_andor_sea): narrowMatch with disposition `lookup`. Test 3 (component) comes before test 6 (lookup) in the ordered tests, whereas brief point 6 says a value reached through a lookup is relatedMatch. I followed the order. Change to relatedMatch if you read it the other way.
   - `collectionMethod` -> sample_collection_method: narrowMatch, because the source also covers "conditions" of acquisition and the target only the method (alternatives: exactMatch at level 2).
   - `anatomicalStructure`/`anatomicalSystem` -> organism_part: broadMatch (target also covers substances arising from the organism); system row second in precedence.
   - `isPartOf`/`hasPart` -> relationship: broadMatch (part-whole is one kind of relation); `isRelatedTo` -> relationship narrowMatch.
   - `developmentalStage` -> lifestage: closeMatch (free text -> list of 23).
   - `project` -> project_name: exactMatch 0.70 with a confirmation that it is the sequencing project.
   - `locationOfOrigin` is read as the collection site of this sample (default event); the `original_*` rows are the earlier-event rows. Source wording "originally collected" is ambiguous here.
5. **Conventions I wrote** (`protocol/conventions.md`, all capped <= 0.60): C1 propertyID keys `tolid` and `GAL_sample_id` on `identifier`/`alternateIdentifier`; C2 earlier-event routing; C3 role confirmation for `contributor` (identified_by, identifier_affiliation, sample_coordinator, sample_coordinator_affiliation; Person only); C4 start/end from one confirmed line; C5 relation kinds for Sample links. Scores of 0.50 to 0.55 for these are my judgement.
6. Not mapped, by my decision: specimen_id, proxy_voucher, proxy_biomaterial, bio_material (they name other objects than the sample, same reasoning as brief point 9); symbiont (Y/N not derived); `submitter`, `maintainer`, `contactPoint` (no role invented); `studyTitle` is not project_name; `additionalProperty` stays a no-match (generic carrier); itemLocation/locationCreated feed nothing.
7. Pooling separators: collectors joined with ` | `; habitat values with `; `; relationship clauses with `; ` (the target defines none).
8. Elevation: schema.org names the WGS 84 datum, the target wants height above mean sea level, so a submitter confirmation is part of the row (0.60).
9. Time-zone offsets are converted to UTC and written with `Z` because the target regex allows `[+-][0-9]{1,2}` but not `+HH:MM`.
10. Prior art: no network, so **not searched**; `protocol/prior_art.md` says so.
11. Pre-mapping C20 answered `automated` (no human has checked rows); C6 `to be determined later`.

## Environment
- sssom-py is not installed and installing was not allowed (offline), so only `validate_sssom.py` ran. This was recorded as my call; the SSSOM reference validator has still to be run.
- No openpyxl needed: `fill_checklist.py` works at string level. I only checked that the output opens as a zip and has the inline answers, not that Excel opens it.

## Unclear or missing in the skill
- The ordered tests and brief point 6 disagree about a component reached through a lookup (item 4). A sentence on which wins would help.
- Generic role rule: "no more specific source property exists" is not clear on whether it is judged on the schema (I did) or on the record's content.
- No guidance on pooling separators, on the minimum score (builder rejects below 0.50, while confidence of weighted rows goes to ~0.375: this is documented, fine), or on how an `original_*` row interacts with the ordinary field for the same source value (I wrote "ordinary field gets nothing from that value").
- Test records have no runner; "apply by hand" is error-prone. A small checker for the passing/failing pairs would help.
- `process.md` says to fill the Mapping sheet after the snapshot, but `Mapping!C9` points to a snapshot path; I filled the path in advance.
- The Top sheet needs participant names that an agent cannot know; the skill is silent on whether to leave them TODO (I did).
- The builder's "TODO" warning fires on the word in the set comment; I reworded to avoid a second warning.
- The brief's list of pinned nested types lacks Grant, MedicalCondition, CreativeWork, ImageObject, Enumeration; I did not need them for any positive row (funding -> no target, others are no-match).
