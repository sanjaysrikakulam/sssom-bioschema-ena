# Triage of review 01 (self-check)

| # | Finding | Decision | Evidence | Fix (version) |
|---|---|---|---|---|
| 1 | Inheritance weighting x0.75 drops country and region rows to 0.45 | accepted | rubric: below 0.50 do not assert; BioSample page restates Sample definitions; weighting not decided by user | `inherited_weight: 1.0`, set comment (1) rewritten, protocol 1.0 -> 1.1, set 1.0.0 -> 1.1.0 |
| 2 | collector condition missing from value_transformation | accepted | ENA "who collected the specimen" vs ex-situ case (worked example B) | condition added first in value_transformation (1.1.0) |
| 3 | sex disposition direct | rejected | rubric: direct = copy, maybe reformat; Text is the usual value | none |
| 4 | locationOfOrigin -> isolation_source missed | rejected | would duplicate geography already in region/locality and lat_lon | none |
| 5 | ENA example vs regex | noted | `re.search(regex, "2008-01-23T19:23:10+00:00")` is False | none (report upstream) |
| 6-7 | identities, provenance | no issue | see review file | none |

Re-review on the diff 1.0.0 -> 1.1.0 (same agent): the diff changes only `confidence` of the 6 inherited positive rows
(now equal to base_confidence), the collector value_transformation, the inheritance note in 6 comments
("x 1.0"), and header metadata (version, tool, comment (1)). No predicate, object or no-match row changed.
Validator exit 0, 33 rows. No new findings.
