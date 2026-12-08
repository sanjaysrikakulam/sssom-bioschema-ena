# NOTES: calls made on the owner's behalf, and skill feedback

## Calls I made (nobody could be asked)
1. **Target scope = ERC000053 only.** I read "all ERC000053 fields" as bounding the target, so I did not build a
   second set for the ENA sample object (TAXON_ID, SCIENTIFIC_NAME, TITLE, alias, DESCRIPTION). The no-match rows for
   `scientificName`, `taxonomicRange`, `name`, `description` say where those values go. Consequence: the set alone
   does not give a valid ENA submission (TAXON_ID is mandatory there). If the owner wants it, add a second set.
2. **Licence:** CC BY 4.0 for the mapping, provisional (owner named none). Hosting, sharing, feedback, maintenance: all `deferred` with notes.
3. **People:** no names or ORCIDs known. `creator_label` is a TODO; no author or reviewer; justification `semapv:UnspecifiedMatching`.
4. **Review:** pending, provisional (0 of 2). No review prompt was run, no triage written.
5. **Mapping set IRI:** proposed `https://w3id.org/gbh2026/mappings/...`, not registered. Target CURIEs (`ERC000053:<name>`) and `ERC000053:checklist` are minted by this project.
6. **Base confidences** are my judgement (rubric bands). Rows with a caveat stay at or below 0.85; project-convention selectors (`identifier`→`tolid`) 0.55.
7. **Ex-situ `original_*` targets** (`original_collection_date`, `original_geographic_location` and its lat/long) get `relatedMatch` rows from `dateCollected` / `locationOfOrigin` at 0.50, only on a documented or confirmed earlier origin. BioSchemas has no property for that history; this is my reading of the skill's pitfall list. The ordinary rows say they apply only when no earlier origin applies.
8. **`locationOfOrigin` → `elevation`** (GeoCoordinates.elevation, unit rule) relies on schema.org knowledge that is not in the supplied files; scored 0.55 and flagged in the row.
9. **`alternateIdentifier`/`sameAs` → `sample_same_as`** are asserted via the INSDC accession pattern (published namespace); `identifier` is not mapped there because the sample's own accession would be the wrong referent.
10. **`anatomicalSystem` → `organism_part`** as a low-score `broadMatch` fallback (0.55) behind `anatomicalStructure`.
11. Not asserted (stay `external`/`no-match`): `isRelatedTo`, `hasPart`, `isPartOf`, `maintainer`, `contactPoint`, `studyTitle`, typed voucher/specimen ids; reasons are in the rows. `specimen_voucher` (recommended) is therefore `external`.
12. Prior art: not searched (offline); Pre-mapping C4 = `unknown`.
13. Checklist Mapping!C8 "time taken" = not measured; Pre-mapping C20 = `other` ("AI-drafted").

## Outputs
`mapping/curation.main.tsv`, `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (91 rows: 14 relatedMatch, 5 exactMatch, 2 broadMatch, 1 closeMatch positive; 47 source no-match, 22 target external), `mapping/coverage_report.md`, `mapping/worked_example.md`, snapshot `mapping/versions/0.1.0/`, `protocol/*`, `review/review_record.md`, filled workbook `GBH2026-mapping-checklist-filled.xlsx` (copy in `protocol/`). `scratch/gen_curation.py` is only a generator I used to avoid tab typos; the TSV is the source of truth.
Validator: 0 errors, 3 expected warnings (creator TODO, author and reviewer missing). Rebuild from the snapshot is byte-identical.

## Unclear or missing in the skill
- Manifest `add` resolves the file relative to the manifest's directory, not the cwd (error message says "not found in …", the usage looks like cwd-relative).
- No guidance on whether "all fields of the checklist" excludes the ENA core sample object; SKILL.md says build it unless the task bounds the target, which is a judgement.
- The builder refuses a target both mapped and marked external, so a field that has only a conditional/unconfirmed candidate (e.g. `original_*`) must pick one; the rubric does not say which.
- Top-sheet deferred cells each need a note; 16 near-identical notes are tedious for a phase that simply has not happened.
- The inherited-weight rule is by inventory category; BioSample properties from `Sample` v0.3 use the http namespace and own ones https, which the skill handles but only documents in passing.
- No checklist question for "who reviews" beyond Review C3; the "0 of 2" status has no cell, so it lives in notes.
