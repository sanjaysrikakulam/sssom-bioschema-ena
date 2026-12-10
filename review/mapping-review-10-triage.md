# Mapping review 10 (re-review 1.5.1 → 1.5.2 → 1.6.0, protocol 1.7.0): triage

Review: [mapping-review-10-codex.md](mapping-review-10-codex.md) (Codex, read-only; prompt
[mapping-review-10-prompt.md](mapping-review-10-prompt.md)). Verdict: **major changes**, no critical finding; both
validators passed on all four frozen files; hashes, answers, comparison and coverage reports regenerated identically.
Q42-A and Q46-A are implemented as recorded; round-09 findings 3 and 4 are fixed, the others partly.

Both fix rounds of this cycle are used (1.5.1, 1.5.2), so these findings go to the use-case owner. The curator's
checks and proposed fixes are below; nothing is applied until the owner decides.

| # | Finding | Checked | Proposed |
|---|---|---|---|
| 1 | P5: the ordinary rows still send a documented earlier value "only to the original_* rows", without the new two-part gate; a re-sampled wild-caught specimen's earlier date would be lost; headers omit the ex-situ requirement | True: M23 and M34–38 keep the 1.5.1 wording; the header note (8) too | one routing rule in all rows and headers: earlier value passing both parts → original_* only; earlier value without ex-situ provenance → review; add a two-date fixture |
| 2 | P7/P10 relationship: "more specific property exists" vs "actually carries the claim"; one clause per specimen vs several compatible claims | True (wording) | fallback when the specific property is absent or does not carry the claim; dedupe by specimen identity + relation kind; compatible claims about one specimen joined in one clause; ambiguous identity → review |
| 3 | Owner: `sameAs` comment says a page can *resolve* to an accession, the transformation only extracts | True (M71 comment vs value_transformation) | extraction only from accession-bearing URLs (comment fixed); a resolving branch would be a lookup (test 6) |
| 4 | Owner: Q46-A defensible as a project interpretation; say so in the headers; one sentence implies the endpoints used to be closeMatch | True: P9 note "(1.5.0–1.5.2)" can be read to cover the endpoints | headers say "project interpretation"; sentence corrected |
| 5 | Country / AdministrativeArea citations; age: single numeric value, unitCode vs unitText conflict; gazetteer and reverse-geocoding labelled as lookup fallbacks | True | pin schema.org Country and AdministrativeArea (or cite as not pinned); row texts as proposed |
| 6 | Release record: frozen review summary round count, B8 version, header history, licence "pending participant confirmation"; example: Madagascar via structured country, "near Oxford" text → submitter, host registration and alias uniqueness as assumptions | True | apply in the next version |

Route: owner decides whether to run a third fix round (1.6.1) for items 1–6. No pair, predicate or score would change.
