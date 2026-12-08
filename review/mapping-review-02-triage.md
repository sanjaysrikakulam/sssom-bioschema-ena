# Triage of mapping review round 2 (Codex, on mapping set 1.1.0)

Review: `review/mapping-review-02-codex.md`. Route proposed by the reviewer: **major changes → back to pre-mapping**
("settle the event, identity-evidence and row-combination policies in the protocol, then regenerate and review the
affected rows"). No critical findings.

Curator decision: **accept the route**. The three policies are settled as protocol amendments P5–P8 (protocol
version 1.2), the affected rows are regenerated as mapping set **1.2.0**, and a short round-3 re-review checks the
diff between 1.1.0 and 1.2.0. Identifiers, the set scope and the inventories don't change, so the set keeps major
version 1 (see the ledger ruling).

## Reviewer's verdicts on the round-1 rejections

| Rejection | Reviewer | Curator |
|---|---|---|
| scientificName → SCIENTIFIC_NAME stays closeMatch | accepted | closed |
| developmentalStage → lifestage stays closeMatch | **overturned**: BioSchemas gives the stage "of the object when the sample was created", ENA "of the organism at the time of collection" | **accepted** → `relatedMatch`, keep the guard |
| typed isRelatedTo → sample_derived_from omitted | accepted; sharpen rationale | accepted (rationale already says the property does not encode derivation) |
| identifier/url → sample_same_as omitted | accepted; qualify rationale | accepted; self-reference exclusion added to the sample_same_as rows |
| collectionMethod narrowMatch (instead of relatedMatch) | **overturned**: the rule also extracts the method from mixed notes | **partly accepted**: `narrowMatch` stays at concept level ("conditions and methods" ⊃ "method"), and the extraction is removed. Only method-only text is copied. Mixed notes go to the submitter. This is a component extraction no more. |
| external role-dependent fields | accepted | closed |

## Remaining findings

| # | Finding | Decision | Change in 1.2.0 |
|---|---|---|---|
| 1 | Collection-event policy: sequencing intent; separate submission event from documented earlier origin (not only wild); regex + calendar validation of dates | accepted | **P5**. All ordinary collection fields (date, latitude, longitude, region/locality, country/sea, elevation, habitat) require that the record or submitter states the value describes the *submission collection event*. original_* rows: any documented earlier origin of an ex-situ specimen, wild or not. Dates: real calendar date plus the target regex; ±hh:mm offsets → UTC `Z`; fractional seconds truncated. |
| 2 | Identifier and role evidence for the ten typed ID rows, alias, sample_same_as | accepted | **P6** propertyID contract (`protocol/conventions.md`): propertyID value per target, issuer and referent evidence; voucher/material IDs name a distinct object and need a confirmed link; collection code optional; repeatable fields keep distinct values; single-valued fields reconcile identifier vs alternateIdentifier (same → one, different → review). Alias needs explicit designation. sample_same_as: no self-references; mixed accession families → review. |
| 3 | Predicate and combination semantics | accepted (stage, joint, precedence); partly (method, see above) | **P7** `combination`: `alone` = only row for its target; `alternative` = several rows feed one target, the value_transformation states precedence or pooling and the conflict rule; `joint` = value only valid together with the rows named in the value_transformation, possibly for another target (latitude + longitude from one point). project_name precedence project > studyID > studyTitle. relationship: verified relations combined into one text. sample_derived_from: submitter confirms the derivation; every accession verified. |
| 4 | Rule precision and documentation (minor) | accepted | TAXON_ID fallback path + namespace; COMMON_NAME uses the TAXON_ID from either row; range precedence stated in the header; example context described honestly as unversioned, with a pointer to versioned release contexts; example predicates/slot names/voucher alternatives fixed; coverage report links its own file and shows the rule for direct targets too. |
| 5 | SSSOM metadata honesty (minor) | accepted | Main description names value_transformation. The core header identifier note is fixed. The header comment credits the review rounds and separates the assembler version from the drafting/review tools. **P8**: promotion only after a human curator has checked (and if needed corrected) each row; reviewing alone is not curation. `review/review_record.md` created. |

## Protocol amendments (protocol 1.2)

- **P5 Event policy.** See finding 1.
- **P6 Identifier evidence.** See finding 2 and `protocol/conventions.md`.
- **P7 Combination semantics.** See finding 3. Defined in the header comment (5) and in the skill rubric.
- **P8 Promotion.** See finding 5.
