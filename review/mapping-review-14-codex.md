## Round 14 · 1.6.4 → 1.6.5 · Strictness level 2

**Two major findings remain. No critical findings.** I reviewed all 14 changed checklist rows and all six changed or added fixture expectations. The core set has zero changed rows. Both SSSOM validators passed for both sets in both snapshots. The comparison copies matched the snapshots, both diff reports regenerated exactly, and the source hashes and checklist answers checked out. `bash reproduce.sh` could not complete because the read-only sandbox blocked its scratch directory. Fixture checks were manual. No files were edited.

### Round-13 findings

1. **Major · Event routing · Partly fixed.** R33 now has a clear outcome for both lines, and the worked example correctly sends an unlabelled value beside a documented earlier collection to review in the non-ex-situ case. But P5’s **Default** excludes an unlabelled value beside a documented unrelated survey, while **Other event** says the survey never blocks another value. P11 and M86–M89 can admit that unlabelled line as the sole candidate. They also say an earlier line goes nowhere even where P5 allows review to resolve which value supplies the ordinary field. **Fix:** Define one ordered rule that discards documented unrelated events before testing Default, retains the non-ex-situ review path, and counts candidates after event resolution. Reference it from the rows and both headers. Add fixtures for an unlabelled line beside a survey and an earlier-only non-ex-situ line. [P5](../mapping/versions/1.6.5/conventions.md#L19) · [P11](../mapping/versions/1.6.5/conventions.md#L264) · [M86–M89](../mapping/versions/1.6.5/curation.main.tsv#L86)
2. **Major · Specimen identity and pooling · Partly fixed.** P7 now rejects a bare `catalogNumber` label as a namespace and hands off a collision between written identifiers. It still accepts a shared issuer or institution as sufficient scope. Two collections under MNHN can each issue a local `42`, which can falsely merge claims or suppress an `isRelatedTo` claim under P10. The collision rule also names identifiers only, while the renderer falls back to `name`. **Fix:** Require evidence of the namespace where the value is unique, including collection scope when numbering is collection-local. Apply collision checks to the final display text, including fallback names. Add same-institution, different-collection and equal-name fixtures. [P7](../mapping/versions/1.6.5/conventions.md#L140) · [P10](../mapping/versions/1.6.5/conventions.md#L233) · [Pinned collection codes](../sources/ncbi_biocollections_Collection_codes.txt#L147)
3. **Minor · Header history and point-only example · Fixed.** Both headers correctly record rounds 12 and 13 and describe 1.6.5’s status at build time. The example labels the outputs as illustrative and states the point-only Start/End handoff when applicable. Both sets retain `semapv:UnspecifiedMatching` and blank author and reviewer IDs, with review provisional at **1 of 2**. A separate **minor** documentation defect remains in the checklist. Its mapping output link still points to 1.6.4 and its protocol history opens with 1.7.3. **Fix:** Update those cells to 1.6.5 and 1.7.4 and regenerate the workbook. [Main header](../mapping/versions/1.6.5/set_config.main.yaml#L71) · [Core header](../mapping/versions/1.6.5/set_config.core.yaml#L72) · [Worked example](../mapping/versions/1.6.5/worked_example.md#L84) · [Checklist](../mapping/versions/1.6.5/checklist_answers.yaml#L30)

### Changed rows and fixtures

All 14 rows run BioSchemas property → ENA field and are appropriately `conditional`. Their comments support the unchanged predicates and base scores under P9. The paths, validation and combination rules check out except for the routing and identity issues above. I found no additional P9 or P12 contradiction.

| Main curation lines | Predicate, base confidence and combination | Transfer check |
|---|---|---|
| M23 | `exactMatch` 0.80, `alone` | Same collection date. ISO conversion retains precision, with calendar, time, offset and regex checks. |
| M34–M35 | `narrowMatch` 0.80 each, `joint` | Latitude and longitude are components of one WGS84 point. Both must pass bounds and precision checks. |
| M36–M38 | `narrowMatch` 0.70 / 0.75 / 0.70, `alone` | Location components. Region/locality requires both parts, country/sea uses the pinned list, and elevation requires mean-sea-level evidence, exact conversion and regex validation. |
| M42 | `exactMatch` 0.85, `alone` | Same habitat at level 2. Text passes through. DefinedTerm or URL requires a verified ENVO label. |
| M58–M60 | `narrowMatch` 0.60, `broadMatch` 0.55 each, `alternative` | M58 adds a verified specimen and relation kind. ENA’s general relationship field is broader than each verified part link. The rows pool verified claims, subject to the identity defect above. |
| M86–M89 | `narrowMatch` 0.60 each, `joint` | Qualified endpoints under Q46-A. The rows require one eligible, order-confirmed `Place.geo → GeoShape.line`, valid points and all four outputs from the same line. |

- **R33, all four lines:** `54.1001`, `3.2002`, `54.2003`, `3.3004` follow from the identified tow line and confirmed point order. The documented station survey is discarded.
- **R35:** `NONE` with submitter handoff follows because both confirmed links would display as `sibling of 42` and there is no shared identity evidence. The note overstates the evidence by treating `PropertyValue.name` as a declared collection namespace. Make the collection scope explicit in the fixture’s confirmations.
- **R36:** `sibling and littermate of SAMEA7650002` follows from the shared typed accession and the confirmed compatible relationship wording. [Fixture expectations](../mapping/versions/1.6.5/test_records.tsv#L225)

**Is the mapping in the agreed format? Yes.** Both sets validate as SSSOM with the four declared extension columns.

**Were all concepts mappable? No.** Thirty-seven source properties have no ERC000053 counterpart, and `depth` remains external.

**Were all mappings accurate at level 2? No.** Event routing and specimen identity can still change the output or the submitter handoff.

**Is the use case addressable? Yes.** The crosswalk can guide submissions with conditional routes for all ten mandatory fields, supported by submitter evidence and lookups.

**Route: major.** The remaining transfer decisions go to the human reviewer under the owner’s round-14 stopping decision.