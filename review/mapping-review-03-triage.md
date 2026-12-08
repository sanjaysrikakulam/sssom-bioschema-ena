# Triage of mapping review round 3 (Codex, on mapping set 1.2.0)

Review: `review/mapping-review-03-codex.md` (a short re-review of the 1.1.0 → 1.2.0 diff). Route proposed: **major
changes → back to pre-mapping**. No critical findings. The reviewer accepted both overturned rejections as fixed
(developmentalStage → relatedMatch; collectionMethod narrowMatch with extraction removed).

Curator decision: accept the findings below. They are settled as protocol 1.3 and mapping set **1.3.0**. After this
round the AI review loop stops. Each round found narrower issues, and the narrative guide requires two
independent reviewers anyway. The decision stays **provisional (1 of 2)** until a human reviewer has gone through
the set (see `review/review_record.md`).

| # | Finding | Decision | Change in 1.3.0 |
|---|---|---|---|
| 1 | Voucher / source-material IDs taken from `identifier`/`alternateIdentifier`, which identify the sample itself | accepted | The four rows are removed. `specimen_voucher` (recommended) and `bio_material` (optional) are now `external`, with the opt-in `additionalProperty` carrier named in the comment. The P6 table and the worked example are updated. |
| 2 | Competing assertions: relationship duplicates or contradictions; fallbacks firing despite conflicting evidence; two designated aliases; DESCRIPTION fallback | accepted | P7: a lower row applies only when every higher row is absent or unusable. Conflicting verified evidence blocks the fallback and goes to the submitter. Pooled values are deduplicated, and incompatible ones go to the submitter. Applied to the project name, organism part, TAXON_ID, COMMON_NAME, alias, DESCRIPTION and relationship rows. |
| 3 | Dates and stage wording | accepted | original collection date = the documented date the original specimen was itself collected. Offsets of either sign go to UTC `Z`. Times must be valid and an interval's start must not be after its end. The stage comment says the referent/event alignment is decided per record. |
| 4 | COMMON_NAME depends on scientificName; example context; report link | accepted (context: partly) | New core row `taxonomicRange → COMMON_NAME` (relatedMatch, lookup, alternative). The report links `worked_example.md` by name next to itself. The example context stays the live `https://schema.org`, and the example says so and says how to pin a release context. Embedding a context in the example is left to the converter work. |
| 5 | Provenance trail: review record missing; versions per review | accepted | `review/review_record.md` written with each round, the version it reviewed, and the route. The creator TODO stays until a person is named. |

Counts after 1.3.0, main set:
- 92 rows. Positive rows: 29 relatedMatch, 3 closeMatch, 2 narrowMatch, 1 broadMatch.
- 40 source properties have no match.
- 17 target fields are external.
- All 10 mandatory ERC000053 fields are conditional.

Core set: 10 rows.
