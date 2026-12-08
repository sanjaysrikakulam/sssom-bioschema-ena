## Round 3 verdict for 1.2.0

I checked all 39 changed rows, 35 main and four core, against the pinned sources and protocol 1.2. Both exports match their configs and curation changes, pass the pinned SSSOM 1.0.0 validator, and retain all 103 row pairs. All seven source checksums match. No files were edited.

| Round-2 item | Disposition and row evidence |
|---|---|
| Major 1 · Collection events | **Partly fixed.** `dateCollected → collection_date`, the five ordinary `locationOfOrigin` rows, and `environmentalSystem → habitat` now use the submission event. The three original-location rows allow documented non-wild origins. `dateCollected → original_collection_date` still permits an earlier origin date without expressly requiring an earlier **collection** date. |
| Major 2 · Identifier evidence | **Partly fixed.** The ten typed ID rows add issuer and referent evidence, optional collection codes, and multiplicity rules. Both alias rows require explicit designation, and both `sample_same_as` rows exclude self-references and send mixed regex families to review. The four voucher/material rows still use same-resource properties for IDs of distinct objects. |
| Major 3 · Combination | **Partly fixed.** The four coordinate rows now specify same-point pairing. The three project rows and three organism-part rows give precedence and conflict handling. The three `relationship` rows pool links but omit conflict handling. `isPartOf → sample_derived_from` now requires confirmed derivation and verification of every accession. |
| Minor 4 · Rules and documentation | **Partly fixed.** `taxonomicRange → TAXON_ID` adds explicit paths and a namespace check. `scientificName → COMMON_NAME` requests the fallback taxon ID, but the row still depends on a source property that may be absent. The report now shows both `DESCRIPTION` rules and uses release-local TSV names. The example corrects its predicates and voucher alternatives but still uses the live context. |
| Minor 5 · Metadata honesty | **Partly fixed.** Both exports retain `UnspecifiedMatching` and blank row-level human attribution. The headers correct the slot and identifier descriptions, identify the two prior AI reviews, distinguish the assembler, scope the licence, and state P8 accurately. Both configs still point to a missing `review/review_record.md`, despite the triage saying it was created. |
| `developmentalStage` rejection | **Fixed.** `developmentalStage → lifestage` now uses `relatedMatch` and requires evidence that the value describes the source organism at the submission collection event. |
| `collectionMethod` rejection | **Fixed.** `collectionMethod → sample_collection_method` copies method-only text and sends mixed notes to the submitter. The target is narrower at field level, so `narrowMatch` is defensible for the revised rule. |

## Ranked remaining findings

**Critical — none found.**

1. **Major · P6 annotates the wrong resource.** The four `identifier` and `alternateIdentifier` rows for vouchers and source material require an ID of a distinct object, while P6 and the pinned Sample definition assign those properties to the resource itself. Confirming derivation establishes a link. Put the ID on the linked object or use the opt-in `additionalProperty` carrier, and update the four rows and example accordingly. [Pinned Sample definition](/home/ubuntu/projects/denbi_biohackathon/sources/bioschemas_Sample_type_v0.3-DRAFT.jsonld)
2. **Major · P7 leaves competing assertions unresolved.** The `relationship` rules could serialize both `parent of X` and `child of X`. The new taxonomy fallback can run when `scientificName` has conflicting evidence, and the alias fallback leaves the treatment of two disagreeing designated aliases unclear. Deduplicate identical relations, send incompatible verified claims to the submitter, and make unresolved conflicts block fallback. Bring the unchanged `DESCRIPTION` fallback into line with P7 by handling unusable primary text and specifying conflict handling.
3. **Minor · Tighten date and stage wording.** Require the original specimen’s actual collection date. Normalize offsets of either sign and check interval order and time validity as well as calendar validity. Both pinned date regexes accept `2026-03-01/2025-03-01`. Make the stage comment describe the referent and event alignment as record-specific. [Pinned checklist](/home/ubuntu/projects/denbi_biohackathon/sources/ENA_ERC000053.xml)
4. **Minor · Make the lookup and example reproducible.** Key `COMMON_NAME` to the verified taxon ID through an explicit dependency or a `taxonomicRange` alternative. Embed or pin the example context, verify expansion of the type and custom keys, and point the archived report to its adjacent `worked_example.md`. [Schema.org release context](https://raw.githubusercontent.com/schemaorg/schemaorg/main/data/releases/29.4/schemaorgcontext.jsonld)
5. **Minor · Close the provenance trail.** Resolve the review-record path with a dated record, tie each review to the version reviewed, and replace the creator TODO only with verified attribution.

**Is the mapping in the agreed format?** Yes. Both TSVs pass the pinned SSSOM 1.0.0 and local project checks.

**Were all concepts mappable?** No. The main set records 40 source properties without a checklist match and 15 external target fields.

**Were all mappings accurate?** No. The distinct-object identifier rules and unresolved conflicts can still produce incorrect assertions.

**Is the use case addressable?** Yes. The conditional crosswalk can guide preparation of ENA submissions with submitter evidence and external input.

**Route — major changes → back to pre-mapping.** Settle how distinct-object IDs are represented and when conflicting evidence blocks output, then regenerate the affected rows.