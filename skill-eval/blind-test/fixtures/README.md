# skill-eval/blind-test/fixtures/: test records for the transfer test

## What this folder is
In iteration 5 a blind run was scored on three things: which pairs it maps, which predicate it gives them, and
whether its `value_transformation` moves the right value from the right place (the transfer test). `benchmark.py`
counts the first two. The transfer test scores value conversion
([docs/converter-notes.md](../../../docs/converter-notes.md)). It needs test records: small, invented source records with the value each target field should get, or "no value". A
judge (Codex, read-only) applies each run's rows to these records; the lead hand-checks the disagreements. These
files are benchmark inputs: changing them changes the test.

Start with `erc000053/NOTES.md` (what each record tests), then a few lines of `erc000053/expected.tsv`.

## What's inside

| File | What it is |
|---|---|
| `judge_prompt.md` | The judge's prompt. The judge gets one run's SSSOM file and these files, never the reference. |
| `erc000053/records/R01.json` … `R24.json` | One invented record each: `{"id", "pattern", "note", "record": <source markup>, "confirmed": {<what the submitter confirms>}}`. |
| `erc000053/expected.tsv` | 1,008 lines (24 records × 42 fields): `record_id`, `field` (target label), `source_path` (the accepted path, e.g. `locationOfOrigin.geo(GeoShape).line[first].latitude`, or `-`), `expected` (the value, or `NONE` when the field must stay empty or go to the submitter), `pattern`. |
| `erc000053/NOTES.md` | What each record tests, and the reference rows the expected values follow (set 1.5.1; R24 added for 1.6.1, and every line checked against 1.6.1 when `mapping/test_records.tsv` was built). |

## Patterns (generic: they apply to any crosswalk)

| Pattern | What it tests | A passing record | A failing record |
|---|---|---|---|
| `component` | a part of a structured value (a latitude from a location, a name from an agent) | the part is there | the value is plain text or the part is missing |
| `typed-id` | an identifier picked by its type label | a PropertyValue with the agreed type label | an untyped value, or another type |
| `earlier-event` | an earlier event (original collection) vs the ordinary event | evidence of an earlier collection | no evidence: the ordinary field gets it |
| `ordered-path` | start/end from an ordered path | a line with three points | an area (polygon), a single point, two lines |
| `role` | a generic agent fills a specific role field only when confirmed | the role is confirmed | the agent is named but not confirmed; two confirmed agents for a single field |
| `relation` | a generic link fills a specific relation field only when confirmed, with the linked item's identifier | the relation is confirmed and the linked item has a valid identifier | an unconfirmed link; the record's own identifier |
| `lookup` | a value reached by resolving another (an accession to a name) | a resolvable accession | free text |
| `precedence` | several sources for one field; the higher one wins | both present | only the lower one present |
| `exclusion` | a field the reference leaves unmapped | — | a record where a tempting source exists (current location vs collection site) |

## Judging and scoring

`judge_run.sh` runs the judge (Codex, read-only, in a temp folder with only the run and the fixtures). For each
`(record, field)` line the judge finds the run's positive rows for that field, applies their `value_transformation`
as written to the record and the confirmations, and writes one line to `judge-<agent>-<attempt>.tsv`: `record_id`,
`field`, `rows_used`, `source_path`, `output`, `path_agrees`, `output_agrees`, `reason`. A transfer agrees only when
both path and output agree. A run with no positive row for the field gives `NONE`. Rows whose text cannot be applied
are `unscorable` (counted separately).

`score_transfer.py` gives two scores. **Strict**: the output equals the expected value. **Lenient**
(`--lenient-separator`): for `geographic location (region and locality)` and `collected_by`, two free-text fields
for which ENA gives no format, the separator between the parts is ignored; parts, order and path must still agree
([docs/learnings.md](../../../docs/learnings.md) L28, whether a different separator is a wrong transfer).

Where the judge output is: `../judge-trial/` (a trial on one iteration-4 run) and `../runs/iteration-5/judge/`.
