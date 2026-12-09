# Diffing two SSSOM files (`diff_sssom.py`)

`diff_sssom.py` compares two SSSOM/TSV files and writes **one line per difference** to a TSV or CSV file: a
plain table to sort and filter in a spreadsheet, or to process with `grep`, `cut` or pandas.
It reports differences in the header (metadata), the columns and the rows, and it names the field and gives the
old and new value of every changed cell.

The script is in the skill: `.claude/skills/sssom-crosswalk-mapping/scripts/diff_sssom.py`. It uses only the
standard library and PyYAML, like the other scripts (tested with Python 3.12).

`compare_sets.py` (next to it) writes a Markdown report for people to read, with predicate counts, and that is
what `mapping/comparison/` keeps. Use `diff_sssom.py` when you need a table that you can filter or process: every
difference, one per line, with the values written exactly as they are in the files.

## Command line

```
python3 -I .claude/skills/sssom-crosswalk-mapping/scripts/diff_sssom.py OLD.sssom.tsv NEW.sssom.tsv \
    [--out FILE] [--format tsv|csv] [--key COLS] [--ignore NAMES] [--strict]
```

| Parameter | Meaning | Default |
|---|---|---|
| `OLD`, `NEW` | The two SSSOM/TSV files. Differences are read as OLD → NEW. | required |
| `--out FILE` | Write the table to FILE. A name ending in `.csv` selects CSV. | the table goes to stdout |
| `--format tsv\|csv` | The output format. Overrides the file extension. | `csv` for `*.csv`, otherwise `tsv` |
| `--key COLS` | Comma-separated columns that identify a row in both files. Rows with equal keys are compared field by field. | `subject_id,object_id` |
| `--ignore NAMES` | Comma-separated column names or metadata keys to leave out, for example `mapping_date,comment`. A name applies to a column and to a metadata key of the same name, and a top-level key such as `curie_map` also covers its sub-keys. Key columns are never ignored. | nothing ignored |
| `--strict` | Compare every value literally (see "Forgiving comparison" below). | off: forgiving |

A short summary goes to stderr. For the 1.3.1 → 1.4.2 reference set, without `--ignore`, it is:

```
old: 92 rows, version 1.3.1; new: 92 rows, version 1.4.2 (rows matched on subject_id, object_id)
metadata: 3 keys changed; columns: 0 added, 0 removed; rows: 0 added, 0 removed, 15 changed (25 values)
```

When the forgiving comparison hid any values, a third line counts them, for example
`forgiving: 2 values equal after normalising (numbers by value, lists in any order); --strict lists them`.

**Exit status** follows `diff`: `0` means no differences, `1` means differences were found, and `2` is an
error. Errors are an unreadable or malformed file, a key column missing in one file, two rows in one file with
the same key, a column named twice in `--key`, or an `--out` file that cannot be written. The error message goes to stderr and no table is written. In a shell script with `set -e`, write
`diff_sssom.py … || [ $? = 1 ]` so that "differences found" does not stop the script.

## Forgiving comparison

By default a few differences in form are not reported, because SSSOM gives them no meaning:

| Where | Treated as equal | Based on |
|---|---|---|
| Numeric columns: `confidence`, `similarity_score`, and any extension column whose `type_hint` in `extension_definitions` is a number type (`xsd:double`, `xsd:decimal`, `xsd:integer`, …), e.g. this project's `base_confidence` | Numbers with the same value: `0.9` and `0.90`, `1` and `1.0` | SSSOM 1.0 types these slots as `double` |
| Multivalued columns: `author_id`, `author_label`, `reviewer_id`, `reviewer_label`, `creator_id`, `creator_label`, `curation_rule`, `curation_rule_text`, `subject_match_field`, `object_match_field`, `match_string`, `subject_preprocessing`, `object_preprocessing`, `see_also` | The same `\|`-separated items in another order: `a\|b` and `b\|a` (empty items are ignored) | The SSSOM 1.0 schema marks these slots as multivalued |
| Lists in the header (for example `see_also`, `extension_definitions`) | The same items in another order | As above |

Everything else is compared exactly. Only plain numbers are normalised (digits, an optional sign, decimal point
and exponent, e.g. `0.5` = `5e-1`); a value with spaces, `_`, `NaN` or `Inf` is compared as text, and a
`|` in any other column (for example in `comment`) is plain text. A difference in spacing or letter case always
counts. Lines that are reported show the values exactly as they are in the files. The summary counts the values
that were equal only after normalising, and `--strict` lists them as `value_changed` or `metadata_changed` lines.

Key columns are always compared exactly: with `--key subject_id,confidence`, `0.9` and `0.90` are two different
rows.

A file that starts with a UTF-8 byte order mark (BOM) is read as if the mark were not there, in both modes.

## How to read the output

Each line has nine columns:

| Column | What it holds |
|---|---|
| `change` | The kind of difference (see the next table). |
| `subject_id`, `subject_label`, `predicate_id`, `object_id`, `object_label` | Which mapping row the line is about. The values come from NEW, or from OLD for a removed row. They are empty on metadata and column lines. |
| `field` | The metadata key (nested keys written as `curie_map.ERC000053`) or the column name that differs. |
| `old_value`, `new_value` | The value in OLD and in NEW. Empty means the value is absent or empty in that file. |

| `change` | Meaning | `old_value` / `new_value` |
|---|---|---|
| `metadata_changed` | A key in the `#` header has a different value | old / new |
| `metadata_added`, `metadata_removed` | The key is only in NEW / only in OLD | empty / new, or old / empty |
| `column_removed`, `column_added` | A column of the mapping table is only in OLD / only in NEW | both empty |
| `row_removed` | A row whose key is only in OLD. One line per filled field. | old / empty |
| `row_added` | A row whose key is only in NEW. One line per filled field. | empty / new |
| `value_changed` | A row that is in both files; this field differs | old / new |

The lines come in this order: metadata (sorted by key), columns, removed rows, added rows, changed rows. Rows
keep their file order (OLD for removed rows, NEW for the others), and fields follow the column order of NEW, then
any columns that only OLD has. So all lines for one row are next to each other.

A few points to know:

- **Row order is not a difference.** Rows are matched by key, so moving a row produces no line.
- **A changed key is a removal plus an addition.** With the default key, a row whose `object_id` changed appears
  as `row_removed` (old object) and `row_added` (new object). A changed `predicate_id` is a `value_changed` line.
  With `--key subject_id,predicate_id,object_id` it becomes a removal plus an addition.
- **Added and removed rows list their filled fields** except the five identifying columns, which already sit in
  the identifying columns at the start of the line. A row with nothing else filled gets one line with an empty
  `field`.
- **A column that only one file has** gets a `column_added` or `column_removed` line, and then `value_changed`
  lines for each row that has a value in it (with the other side empty).
- **Values are written exactly** as they are in the files. Long text, tabs and newlines are kept, quoted by the CSV rules, so a CSV reader gets the values back exactly (tested with Python `csv`
  and pandas; spreadsheet programs not tested).
- **Metadata values that are lists** (for example `see_also`) are written as JSON. Dates are written as
  `YYYY-MM-DD`.
- **Duplicate keys stop the diff** (exit 2), because the rows cannot be matched. The message names the key. Use a
  longer `--key`.

## Example

From the repository root, to compare reference set 1.3.1 with 1.4.2, leaving out the long text columns:

```
cd mapping/comparison/1.3.1_vs_1.4.2
python3 -I ../../../.claude/skills/sssom-crosswalk-mapping/scripts/diff_sssom.py \
  bioschemas-biosample-0.2-draft_to_ena-erc000053.v1.3.1.sssom.tsv \
  bioschemas-biosample-0.2-draft_to_ena-erc000053.v1.4.2.sssom.tsv \
  --ignore comment,value_transformation,mapping_tool
```

Output (TSV, shown here as a table; exit status 1):

| change | subject_id | subject_label | predicate_id | object_id | object_label | field | old_value | new_value |
|---|---|---|---|---|---|---|---|---|
| metadata_changed | | | | | | mapping_set_version | 1.3.1 | 1.4.2 |
| value_changed | bioschemastypesdrafts:sex | sex | skos:exactMatch | ERC000053:sex | sex | predicate_id | skos:closeMatch | skos:exactMatch |
| value_changed | bioschemastypesdrafts:developmentalStage | developmentalStage | skos:closeMatch | ERC000053:lifestage | lifestage | predicate_id | skos:relatedMatch | skos:closeMatch |
| value_changed | bioschemastypesdraftshttp:dateCollected | dateCollected | skos:exactMatch | ERC000053:collection_date | collection date | predicate_id | skos:narrowMatch | skos:exactMatch |
| … | | | | | | | | |

Read the second line as: the row *sex → sex* is in both versions, and its predicate changed from `closeMatch` in
1.3.1 to `exactMatch` in 1.4.2. `--ignore comment` also hid the metadata key `comment`. Without `--ignore` the
same command lists 28 lines: 3 metadata changes and 25 changed values in 15 rows, the same 15 rows as
`compare_sets.py` reports in `bioschemas-biosample-0.2-draft_to_ena-erc000053.diff.md`.

To write CSV for a spreadsheet, add `--out /tmp/diff.csv`. To list only what changed in rows, filter the
`change` column, for example `awk -F'\t' '$1 == "value_changed"'` (on TSV output without multi-line values).

## Tests

`.claude/skills/sssom-crosswalk-mapping/tests/test_diff_sssom.py` (29 tests, run by `bash reproduce.sh` check 10)
covers: identical files, row order, changed values, added and removed rows, a changed key, `--key`, added and
removed columns, metadata changes with nested keys, `--ignore`, CSV and TSV output with tabs, newlines and quotes,
`--format`, the stderr summary, the forgiving rules and `--strict` (numbers, lists, header lists, columns where they must not apply), a BOM, the error cases (unreadable file, duplicate key, missing key column, repeated key column, unwritable `--out`) and the command-line entry point. The tool was also run on
the 1.3.1 → 1.4.2 snapshots of both mapping sets, and its counts match `compare_sets.py`.
