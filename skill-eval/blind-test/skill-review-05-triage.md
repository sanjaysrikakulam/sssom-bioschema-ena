# Skill review 05 (protocol 1.7.0 round): triage

Reviewer: a fresh Claude agent (general-purpose, read-only, prompt `skill-review-05-prompt.md`), used because the
Codex workspace was out of credits when the review started; it is the same model family as the author, so it is a
weaker independent check than Codex. Verdict: **ship after fixes**. Its report was returned in the session; the
findings and decisions are listed here.

| # | Severity | Finding | Decision |
|---|---|---|---|
| 1 | critical | Template, SKILL.md nested-path example, rubric test-3 latitude example and "polygon, box, circle" mirror the geographic transfer paths (held-out latitude/longitude, start/end) | accept: template uses a price component and an "other number" list; nested-path example `offers → priceSpecification → priceCurrency`; test-3 examples a download's format and a minor version; "an area" without GeoShape terms |
| 2 | critical | Roles section names the source's own agent properties ("maintainer", "contact", "contributor", "related to") and linked items "a voucher, a host" | accept: "curator", "editor", "creditedTo", "see also"; linked items "an earlier edition, the original of a reproduction" |
| 3 | major | Check question 1 still sends a differing role to `relatedMatch` | accept: selector → test 3; lookup or confirmed alias → test 6; else no row |
| 4 | major | "Conditions do not change the predicate" contradicts typed IDs at test 3 | accept: confirming vs selecting conditions |
| 5 | major | Ordered tests and "Decide each row" not linked; two names | accept: one linking sentence; heading names "the ordered tests" |
| 6 | major | Test 3 "kind"/"derivation" overlap tests 4 and 5 (sampleType, anatomy rows could flip) | accept: terms defined (kind, derivation, broader with exclusions = test 4, test 5 = each side has values the other lacks) |
| 7 | major | "One value never feeds both start and end" vs a line feeding both | accept: "one point or one date"; first and last points are different values |
| 8 | major | Examples that map one-to-one onto reference rows (creator → affiliation; identifier + propertyID ISBN; "passed through another holder"; project title confirmed as grant name; "which of an item's series"; "a responsible party before a contact") | accept: all replaced or removed |
| 9 | minor | Owner reading for parts has no default | accept: default narrowMatch; another reading only if the owner asks |
| 10 | minor | "More specific source property" too loose | accept: "one that names the same role or kind of relation" |
| 11 | minor | Two overlapping relation sections | accept: merged |
| 12 | minor | Test-record step: NONE spelling, path, columns, snapshot, reviewer | accept: `mapping/test_records.tsv`, NONE/LOOKUP and `confirmed` explained, `--extra`, review prompt `{TEST_RECORDS}` |
| 13 | minor | Start/end rule omits the range check | accept: "malformed or out-of-range point" |
| 14 | minor | Score bands reproduce reference scores | noted for the benchmark report (scores are not benchmarked) |
| 15 | minor | process.md misses nested types | accept |

Re-review: a Codex skill review of the fixed text (skill review 06) before the baseline is frozen.
