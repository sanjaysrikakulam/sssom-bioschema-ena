# Skill review 06 (Codex, fix round of review 05): triage

Review: [skill-review-06-codex.md](skill-review-06-codex.md) (Codex, read-only; prompt
[skill-review-06-prompt.md](skill-review-06-prompt.md)). Verdict: **ship after fixes**. Review-05 items 2, 3, 4, 9,
10, 11, 13 and 15 fixed; 1, 5, 6, 7, 8 and 12 partly. This is the skill's second and last fix round; further findings
go to the owner.

| # | Severity | Finding | Decision |
|---|---|---|---|
| 1 | critical | Endpoint, one-agent-per-role and linked-item rules (skill + brief) decide transfers of held-out pairs | partly accept: the rules are owner rulings the skill is meant to teach (generalisable), so they stay; the affected pairs are registered in `exposure-1.6.0.tsv` (endpoints already as pair; affiliations, linked-item fields, relationship as transfer) |
| 2 | major | Loan-date purpose example and date pitfalls cue the collection-date rows; the propertyID key contract cues typed-ID transfers | partly accept: purpose example changed to a non-date one ("language … for this edition"); the date-validation pitfalls and the key contract are general method kept since iteration 1, so the date and typed-ID pairs are registered as transfer exposures |
| 3 | major | Rubric shortcuts can bypass the ordered tests (test 1 mixed with selection; components before test 2; selectors to "3 or 6"; one-sided subsumption check; "adds meaning" vs validation) | accept: test 1 is a gate; conditions classified first, then tests 2–6 once in order; whole-value re-encoding before components; selectors go through tests 3–6 (overlap still test 5); subsumption only when one side alone has extra kinds, else overlap; validation/format/serialisation is not added meaning; review prompt checks `relatedMatch` where test 3 applies |
| 4 | major | Literal readings could change rows (overlap rows, exact rows, typed IDs external, sameAs alias, single-value rule vs a line, silence vs conflict) | accept where text-level: owner-approved key contracts allowed (kind, issuer, referent); verified identifier extraction from a namespace URL = selection, resolving = lookup; "silence → default event" defined; "one value never feeds both" removed from the earlier-event bullet (the point/date rule stays in "Referent check"); a documented earlier value failing the target's limit → review. Lossy-conversion authorisation stays as written (submitter or review) |
| 5 | major | Offline fallback "decide from the published definition" without evidence | accept: cite URL and version; a branch whose definition cannot be stated is left out and the gap recorded (consistent with owner decision 26A) |
| 6 | major | Test records: snapshot command, NONE conflation, LOOKUP form, "fix the row, not the record" | accept: one snapshot command with `mapping/` paths and the extra in SKILL.md and process.md; NONE with a note (empty / submitter / review); `LOOKUP:<service>:<input>`; expectations from definitions and owner decisions, correct whichever side is wrong |
| 7 | minor | "Shown with" already names the relation; examples intro says one domain; template comment lines | accept: generic "see also" link; intro names the domains; template says `#` lines are comments and demonstration rows are replaced |

Scoring change made with this triage: `benchmark.py` now keeps exposure kinds apart (recall without pair
exposures, agreement without pair and predicate exposures; transfer exposures only for transfer scores), tests first.
