# NOTES — calls made, status, and skill gaps

Run date: 2026-12-08. Model: `blablador/deepseek-v4.1-flash-at-hzdr` (pi coding agent).
Interpreter: `/usr/bin/python3 -I` (PyYAML 6.0.1). The default `python3` had no PyYAML; per the skill's
pre-flight rule I used the local interpreter that has it. `openpyxl` is not installed, but
`fill_checklist.py` is stdlib-only apart from PyYAML, so no install was needed.

## Result in one paragraph

A 92-row SSSOM/TSV set maps the 60 properties of BioSchemas **BioSample 0.2-DRAFT** to the 42 fields of
ENA checklist **ERC000053**, with every source property and every target field decided. 19 positive
rows (5 `exactMatch`, 1 `closeMatch`, 1 `broadMatch`, 12 `relatedMatch`), 49 source no-match rows and
24 target `external` rows. All 10 mandatory ERC000053 fields have a positive row (4 `direct`,
6 `conditional`). The build and the validator exit 0 with **0 errors**; the 3 remaining warnings are the
expected `TODO` creator label and the missing author/reviewer FAIR elements. The snapshot rebuilds
byte-identically. The review has **not** happened: **pending (0 of 2)**.

## Calls I made on the owner's behalf

The brief says to make the call where the skill would ask the owner, and to record it. These are mine,
not the owner's. Each is also in `protocol/use_case.md` and/or the row comment that depends on it.

1. **No second mapping set for the ENA sample object.** The skill suggests a separate set for
   `TAXON_ID`, `SCIENTIFIC_NAME`, `TITLE`, `DESCRIPTION` and `alias`. The brief bounds the target to
   "all ERC000053 fields", so I did not build it. Instead the no-match comments for `scientificName`,
   `taxonomicRange`, `name`, `description`, `disambiguatingDescription` and `url` say that the value
   belongs in the ENA sample object (outside this set).
2. **Licence: provisional CC BY 4.0.** No owner decision was available and the skill forbids inventing
   one. I used CC BY 4.0 in the set header and checklist C10, and marked Pre-mapping C9 `other` with a
   note that this is a designer's call to confirm. The source licences in `sources/manifest.tsv` stay
   `TODO` because they could not be checked offline.
3. **Prior art: `unknown`, not `no`.** The run is offline, so no search was possible. Saying `no` would
   imply one was done. `protocol/prior_art.md` lists only what is visible in the provided files plus
   clearly labelled background candidates.
4. **`locationOfOrigin` feeds both ordinary and "original" geographic fields, under mutually exclusive
   conditions.** The source name and definition ("location from which the sample was originally
   collected", Nagoya compliance) can mean the ordinary collection place or, for an ex-situ specimen,
   the earlier zoo/garden/culture-collection origin. I made the ordinary `geographic_location_*` rows
   the default and the `original_geographic_location*` rows fire only when the record documents an
   earlier ex-situ origin and the value names that earlier place. This is the riskiest semantic call in
   the set and the one most worth a reviewer's attention.
5. **`original_collection_date` is `external`.** `dateCollected` is unambiguously the sample's own
   collection date, so it is not rerouted to the "original" date. No source property carries an earlier
   date; the submitter supplies it. This is the deliberate asymmetry with call 4.
6. **`anatomicalStructure` → `organism_part` is `broadMatch`; `anatomicalSystem` is a no-match.**
   The target is broader than an organ/tissue because it also accepts substances. A system
   (circulatory, digestive) is an aggregate of organs, not itself a part, so I did not assert it.
7. **`contactPoint` is a no-match.** `sample_coordinator` is the nearest target, but a general contact
   for information is a different role from the person coordinating sampling, and no source selector
   says they are the same. I did not invent that role link.
8. **Generic carriers are not mapped to typed targets.** `identifier`, `alternateIdentifier`, `name`,
   `isRelatedTo`, `hasPart` and `isPartOf` got no-match rows, with the candidate target fields named in
   the comments. No propertyID/type/role selector is declared, and inventing a project convention would
   overclaim. `additionalProperty` is documented as a carrier and not asserted to every field.
9. **`sameAs` → `sample_same_as` is asserted (`relatedMatch`, conditional).** Unlike the carriers above,
   the value is a URL and the selector is a published namespace (INSDC sample accessions): an ENA/NCBI/
   DDBJ sample URL can be resolved to an accession. If the URL is Wikipedia/Wikidata, the condition
   fails and no value is produced.
10. **`elevation` is mapped from a `GeoCoordinates` component (`relatedMatch`, conditional).** The
    source property definition is about the location, but its declared range includes `GeoCoordinates`,
    whose elevation is the same kind of value the target asks for. The datum/unit is not stated by
    schema.org, so the row is conditional and scores 0.60.
11. **`collector` → `collecting_institution` only when the collector is an Organization.** A Person's
    affiliation is not part of `collector`, so a Person value is left to the submitter. This avoids
    inventing an affiliation role link.
12. **`project` and `studyTitle` both feed `project_name` as `relatedMatch` alternatives.** A sample's
    own project/study is not necessarily the sequencing project (the rubric's explicit warning), so
    both rows are conditional and carry a precedence rule (`project` first, then `studyTitle`).
13. **Marine Event start/end coordinates are `external`.** The source has one point; splitting it into
    start and end would invent information. The point is asserted to the ordinary latitude/longitude.
14. **`mapping_set_id` is provisional and unregistered.** I used a `w3id.org/gbh2026/...` IRI and said
    so in header comment (7). I did not claim it is registered.
15. **No people, ORCIDs or reviewers were invented.** The `creator_label` is a `TODO`, `author_id` and
    `reviewer_id` are empty, and the review is recorded as pending (0 of 2). `mapping_tool` names the
    agent and model actually used.
16. **`mapping_tool_version` and `mapping_set_version` are both 0.1.0; `protocol_version` is 0.1.0.**
    Nothing has been released, so no version bump was needed.

## Confidence and predicates

- Base confidence is the evidence score; the builder applies × 0.75 to inherited properties. I never
  typed a weighted value. Examples: `dateCollected` 0.87 → 0.653; `locationOfOrigin` rows 0.60–0.70 →
  0.45–0.525. A weighted value below 0.50 is expected and is not a reason to drop the row.
- Every `exactMatch` and `closeMatch` row was checked against the rubric's three questions. The five
  `exactMatch` rows all have a value-type caveat and a comment starting `Level 2 exactMatch:`, so their
  base scores are ≤ 0.89. The one `closeMatch` is free text/QuantitativeValue → a 23-value list.
- Predicate counts: `exactMatch` 5 (`sex`, `dateCollected`, `collector`→`collected_by`,
  `collectionMethod`, `environmentalSystem`), `closeMatch` 1 (`developmentalStage`→`lifestage`),
  `broadMatch` 1 (`anatomicalStructure`→`organism_part`), `relatedMatch` 12 (`project`/`studyTitle`→
  `project_name`, `collector`→`collecting_institution`, `sameAs`→`sample_same_as`, and the
  `locationOfOrigin` rows).

## Checks run

| Check | Result |
|---|---|
| `manifest.py check sources/manifest.tsv` | OK (7 files) |
| `build_sssom.py mapping/set_config.main.yaml` | built 92 rows, 0 errors |
| `validate_sssom.py … --config …` | 92 rows, conformance errors 0, total errors 0, warnings 3 (`mapping/validation.txt`) |
| `coverage_report.py` | `mapping/coverage_report.md`; all 10 mandatory fields covered |
| snapshot + rebuild from its own config + `cmp` | byte-identical |
| `fill_checklist.py --check-only` | answers OK |
| filled workbook read back with `--dump` | all answer cells present and equal to the YAML |
| worked example (success + failure) | `mapping/worked_example.md` |

## Places where the skill was unclear or missing

1. **Strictness level has no dedicated checklist cell.** The skill says to record it "in the Pre-mapping
   C18 note", but C18 asks which relationship vocabulary is used. I put both the SKOS answer and the
   strictness-level 2 statement in the C18 *note*, and repeated the level in the set header comment
   (point 12).
2. **"Record the review as pending" vs "snapshot with review_record.md once it exists".** The process
   writes the review record at the first review, but the brief says not to review and to record the
   review as pending. I created `review/review_record.md` with status *pending (0 of 2)* before the
   snapshot, so the snapshot's `promote.review_record` path resolves and the pending state is part of
   version 0.1.0. That seems the intended reading, but the skill does not say it.
3. **Paired ordinary/earlier-event fields from one source property.** The rubric asks to decide each
   paired target variant ("a positive row says when a value selects it"), but the curation schema has
   one row per subject–object pair and no explicit "this row is the alternative event" flag. I used
   mutually exclusive conditions inside `value_transformation` and two `alone` rows to different
   targets. It works, but a reader must read both rows to see the exclusivity.
4. **No rule for a source property that feeds several components of one target.** `locationOfOrigin`
   produces eight rows (country, region/locality, lat, lon, elevation, original country, original lat,
   original lon). The "don't map a generic carrier to every field" warning does not say whether a
   structured location should be treated as a carrier. I treated it as a structured value (component
   extraction), not as a generic carrier, because each component has a declared place in the range.
5. **`coverage_report.py` column semantics.** The "Submitter must still supply / note" column shows the
   positive row's `value_transformation` when there is no sentinel row, so it prints long conversion
   rules rather than the row comment. Cosmetic, but the heading suggests the comment.
6. **Checklist mandatory fields cannot all be filled in an AI-only run.** "Participant name*",
   "Participant id *" and "People *" are marked mandatory, but the skill forbids inventing names and
   ORCIDs. I answered `deferred` with notes, so the workbook visibly has an unanswered mandatory item.
   That is the honest state; the skill does not say whether to leave it or to put a placeholder.
7. **`--dump` on the template only.** To read the filled workbook back I ran `--dump` on the filled
   file; the skill says "read it back" but does not name the command. This works.
8. **No instruction to save the validator output.** The required output is "a validator run with 0
   errors"; I saved the stdout to `mapping/validation.txt` so the run is inspectable.

## Open TODO placeholders

- `creator_label` — participant name and ORCID (header and checklist Top/Mapping sheets).
- `author_id` / `reviewer_id` — empty until a human curator checks every row and a second person reviews
  the set; `build_sssom.py --promote` will refuse without real ORCIDs and a review record naming both.
- Source licences in `sources/manifest.tsv` — `TODO`; not checked offline.
- Review — pending (0 of 2). No reviewer tool was used; the mapping is not approved for hosting.
