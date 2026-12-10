# Mapping review 08 (set 1.5.0, protocol 1.6.0): triage

Review: [mapping-review-08-codex.md](mapping-review-08-codex.md) (Codex, read-only; prompt
[mapping-review-08-prompt.md](mapping-review-08-prompt.md)). Verdict: **major changes → back to pre-mapping**, no
critical finding. Both validators and `reproduce.sh` passed. Findings 1, 2, 5 and part of 3 touch owner decisions
and go to the use-case owner; the rest are curator fixes for the next version (fix round 1 of 2).

| # | Finding | Checked | Decision |
|---|---|---|---|
| 1 | A GeoShape line does not establish the direction of sampling; a reversed line swaps Start and End | True: schema.org defines a line as "a point-to-point path consisting of two or more points"; nothing ties the order to the sampling event (`sources/schemaorg_GeoShape.html`) | **owner** (revisits 32B) |
| 2 | P9 test 5 calls a component (latitude of a location) `closeMatch`; SKOS closeMatch means "sufficiently similar that they can be used interchangeably in some information retrieval applications"; broad/narrow are hierarchical, related associative | True (W3C SKOS Reference §10). The SKOS Primer §2.3 allows part-whole links under broader/narrower "depending on interpretations", or under related when not meant as hierarchy | **owner** (revisits how 22A reads components and typed IDs) |
| 3a | `isRelatedTo` → relationship is `closeMatch`, but ENA adds "known relationship to another specimen" (test 3) | True under P9 as written | accept: `narrowMatch` |
| 3b | `hasPart`/`isPartOf` → relationship accept only derivation; a verified part relation without derivation is dropped | True (row text) | accept: allow a verified part relation ("part of" / "has part") |
| 3c | `project` → project name `exactMatch` vs test 3 ("within which the sequencing was organised") | The owner's 1.4.3 ruling: once confirmed, same concept (test 2 comes before test 3) | **owner** (confirm the exception) |
| 4 | Role confirmation does not establish which affiliation; affiliation fallback can mix agents | True (row text "yields no value") | accept: affiliation only from the chosen agent; missing → submitter; GAL and identifier_affiliation need evidence the institution acted in that role |
| 5 | Missed guarded candidates: `isRelatedTo` → symbiont (Y/N), `isPartOf` → bio_material, `isRelatedTo` → specimen_voucher; depth stays external | Follows from 25A applied to relations; 28A excluded only `alternateIdentifier` → specimen_voucher | **owner** (scope of 25A for relations) |
| 6 | original_* rows require "held ex situ" beyond P5's gate; original location lacks paths and country check | True (row text vs P5 table) | accept: one gate (documented earlier collection of the same specimen/material; ENA's ex-situ use), paths and validation |
| 7 | Identifier rows: scalar extraction, host typed branch bypasses regex, proxy path and referent, sample same as serialisation (comma-separated) | True | accept |
| 8 | P12 citations missing on many rows; ResearchProject, QuantitativeValue, DefinedTermSet not pinned; termCode needs a term set | True | accept: pin the pages the rows use, cite pins, mark the rest "definition not pinned"; taxon rows need a namespaced id |
| 9 | Location paths (GeoCoordinates.address, AdministrativeArea, sea text, GeoShape elevation) | True | accept |
| 10 | cellType extraction, collecting institution conflicts/format, core description disposition `conditional` | True | accept |
| 11 | Rubric/skill still say relatedMatch; header owner-decision list; workbook answers name 1.4.5 | True; skill sync is Task 6 of the plan, workbook at the final version | accept |

The report links local files by absolute paths; they are rewritten to repo-relative links before any commit.
