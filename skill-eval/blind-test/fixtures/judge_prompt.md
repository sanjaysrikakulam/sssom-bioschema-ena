You are a judge for one blind mapping run. Do NOT edit or create any file; read only.

Inputs (read them, nothing else):
- RUN: the run's SSSOM file, `{RUN_SSSOM}`.
- RECORDS: the test records in `{FIXTURES}/records/*.json`. Each has `record` (source markup) and `confirmed` (what
  the submitter confirms, e.g. a role or relation).
- EXPECTED: `{FIXTURES}/expected.tsv`, one line per (record_id, field) with the accepted `source_path` and the
  `expected` value (`NONE` = the field must stay empty or go to the submitter; `LOOKUP:x` = a value obtained by
  resolving x).

Task. For every line of EXPECTED, in its order:
1. Find the RUN's positive rows whose `object_label` (or `object_id`) is the line's `field`. Ignore
   `sssom:NoTermFound` rows. If there is none, the output is `NONE` and `rows_used` is `-`.
2. Apply each row's `value_transformation` (and its condition, as written) to the record and its `confirmed` block.
   Apply the text literally: do not repair a row, do not add a condition the row does not state, do not use your own
   knowledge of what the field should get. If several rows apply, use the precedence the rows state; if they state
   none and give different values, the output is the first row's value and the reason says "conflict".
3. Write what the run would put in the field (`output`) and the source path it took (`source_path`, in the notation
   of EXPECTED), or `NONE`.
4. Compare with EXPECTED:
   - `path_agrees`: `y` if the path is the accepted path (or both are `-`), else `n`.
   - `output_agrees`: `y` if the output equals `expected` (numbers compare by value; `LOOKUP:x` agrees when the row
     says the value is obtained by resolving x; a pooled value whose rows fix no order agrees when it has the same
     items with the same separator, in any order), else `n`.
   - Use `unscorable` for both only when the row's text cannot be applied to the record at all (no path, or a path
     that names nothing in the source); say why.

Output: your final answer is only a TSV with exactly this header and one line per EXPECTED line, tab-separated, no
quoting, no prose before or after it:

record_id	field	rows_used	source_path	output	path_agrees	output_agrees	reason

`rows_used` is the `subject_id`s of the rows applied, joined by `|`. `reason` is one short sentence (no tabs).
