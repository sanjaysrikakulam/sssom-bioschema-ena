# NOTES

## Result
- Set: `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (91 rows), built from `mapping/curation.main.tsv` with `mapping/set_config.main.yaml`. Validator: 0 errors, 3 expected warnings (creator TODO, no author, no reviewer).
- Source 60 properties (7 own, 5 BioChemEntity, 37 Sample, 11 Thing); target 42 fields (10 mandatory, 3 recommended, 29 optional).
- Positive rows: exactMatch 7, closeMatch 1, broadMatch 1, relatedMatch 10 (19 rows). No-match: 45 source properties, 27 target fields `external`.
- All 10 mandatory ERC000053 fields have a (conditional or lookup) source; the recommended `specimen_voucher` is external.
- Coverage: `mapping/coverage_report.md`; example: `mapping/worked_example.md`; snapshot: `mapping/versions/0.1.0/`; rebuild from the snapshot is byte-identical.
- Checklist: `protocol/checklist_answers.yaml` -> `protocol/GBH2026-mapping-checklist-filled.xlsx`, `protocol/protocol.md`.
- Review: **provisional (0 of 2)**, record in `review/review_record.md`. Open TODOs: participant name, institution, ORCID.

## Calls I made for the owner (please check)
1. Target scope: the brief bounds it to ERC000053 fields, so no second set for ENA sample-object fields (organism, alias, title). `scientificName`/`taxonomicRange` are no-match rows that say where the value goes.
2. Licence CC BY 4.0 (not named in the brief); mapping_set_id is a provisional unregistered w3id.
3. Justification `semapv:UnspecifiedMatching`, tool "Claude Code agent, claude-sonnet-5-5"; no author/reviewer set.
4. Prior art: not searched (no network); `protocol/prior_art.md` says so. Pre-mapping C4 = unknown.
5. Event reading: `locationOfOrigin` ("originally collected") and `dateCollected` are treated as the sample's own collection and go to `geographic_location_*` / `collection_date`. All `original_*` fields are external because the source cannot mark an earlier collection.
6. Selected predicates worth a second look: `developmentalStage` -> `lifestage` closeMatch (closed list); `environmentalSystem` -> `habitat` and `anatomicalStructure` -> `organism_part` exactMatch at level 2 (object/URL re-encoded as text); `anatomicalSystem` -> `organism_part` broadMatch as a fallback; `collector` -> `collecting_institution` relatedMatch (component); `isRelatedTo`/`hasPart`/`isPartOf` -> `relationship` relatedMatch at 0.5, pooled into one text; `alternateIdentifier`/`sameAs` -> `sample_same_as` relatedMatch selected by the INSDC accession pattern.
7. Identifier-type targets (tolid, vouchers, bio_material, specimen_id), coordinator, identifier roles, elevation and depth are `external`, not mapped through `identifier`/`additionalProperty`, because no published key convention exists. Elevation: a GeoCoordinates elevation may exist in markup but is not in the pinned sources.
8. Several collectors are joined with "; " (ENA names no separator); multiple `relationship` pieces are joined as 'part of X; has part Y; related to Z'. Both are my conventions.
9. Confidence scores are my judgement under the rubric (<=0.89 for rows with a caveat). Weighted values come from the builder: every Sample and Thing row is x0.75, so several end below 0.5 (as the rubric says is expected).
10. Checklist: Review/Hosting/Maintenance cells are `deferred` with notes; Hosting C3 (licence) is answered CC; Pre-mapping C20 is `other` (AI-drafted); C9 `other` (licence proposed).

## Skill: unclear or missing
- The skill says to snapshot with `review_record.md` once it exists; I created the record after the snapshot, so the 0.1.0 snapshot does not contain it.
- The skill doesn't say how to answer Pre-mapping C9 when a licence is proposed but not confirmed, or what to put on the Top sheet for a participant nobody named; I used `other`+note and TODO placeholders.
- No guidance on `combination` for a source value that feeds either of two targets depending on a condition (dateCollected -> collection_date vs original_collection_date); I kept the original_* fields external.
- Workflow: a very long single shell command was refused by the harness; the curation table must be written as a file, not inline.
- The inherited weight 0.75 pushes many valid rows below the 0.5 band; the skill says that's expected, but consumers filtering on confidence >= 0.5 would lose them. Worth stating in the set comment for users.
