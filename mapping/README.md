# mapping/

## What this folder is
The mapping itself: which BioSchemas BioSample property corresponds to which ENA ERC000053 field, with which predicate and under which condition.
It is written in SSSOM (Simple Standard for Sharing Ontological Mappings), a table format with one mapping per row.
Each row has a predicate, the word for how the two terms relate, such as `skos:exactMatch` (same meaning) or
`skos:narrowMatch` (the ENA field is narrower).

Current version **1.7.2** (protocol 1.8.1). 1.7.1 removed the row `identifier → tolid` (a project decision,
[docs/learnings.md](../docs/learnings.md) L33); 1.7.2 sets the remaining `alternateIdentifier → tolid` row's
`combination` to `alone`. It is a **draft**: no person has reviewed it yet (review decision:
provisional, 1 of 2; see [review/](../review/README.md)).

| Set | Content |
|---|---|
| main (ERC000053) | Every BioSample property and every ERC000053 field: positive rows, source properties without a field, and fields left to the submitter (`external`) |
| core | The ENA sample-object fields outside the checklist (e.g. TAXON_ID) |

Row and predicate counts for each set are at the top of [coverage_report.md](coverage_report.md) (generated).

## What's inside
| File or folder | What it is | How to read it |
|---|---|---|
| `curation.main.tsv`, `curation.core.tsv` | The curation tables, where the decisions are made: one row per mapping. "main" is the checklist set, "core" the extra set. **These are the files to edit.** | Open in a spreadsheet. Read `subject_id` (source property), `predicate_id`, `object_id` (target field), `base_confidence` (the evidence score, 0 to 1; a mapping row needs 0.5 or more), `disposition` (direct, conditional, lookup, or why there is no match), `value_transformation` (source path, short conversion, the condition that selects the field) and `comment` (why the row holds). |
| `set_config.main.yaml`, `set_config.core.yaml` | Settings for each set: input files, `mapping_set_version`, and the weight for inherited properties (0.75). | Text file. |
| `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` | The built main mapping file. Generated: never edit by hand. | Open in a spreadsheet; lines starting with `#` are the header. `confidence` is `base_confidence` × 0.75 for inherited properties. `sssom:NoTermFound` means "no counterpart". |
| `bioschemas-biosample-0.2-draft_to_ena-sample-core.sssom.tsv` | The built core set. Generated. | Same layout. |
| `coverage_report.md` | The status of every target field, and what the submitter must still supply. Generated. | Read the summary at the top, then the per-field tables. |
| `worked_example.md` | Invented BioSchemas records: which field each value feeds under which row, and records that fail a condition. | Shows what a row does in practice. The values written are illustrations of converter output; no converter was run. |
| `test_records.tsv` | Test cases the skill asks for (added in 1.6.2, extended since): invented records, some taken from `skill-eval/blind-test/fixtures/erc000053/` and some added for reviews, each line with the value a converter should write to one target field. They are converter examples: the values follow [docs/converter-notes.md](../docs/converter-notes.md). No script runs them. | Columns: `record_id`, `pattern` (what the line tests, e.g. typed-id, earlier-event), `record` (the source record as one line of JSON), `confirmed` (what the submitter confirms, or `-`), `field`, `expected` (a value, `NONE` or `LOOKUP:<service>:<input>`) and `note`. Format: [the skill's template](../.claude/skills/sssom-crosswalk-mapping/assets/test_records.template.tsv). |
| `versions/` | Frozen snapshots, one per released version. | See [its README](versions/README.md). |
| `comparison/` | Pairs of versions side by side, with a report of every changed row. | See [its README](comparison/README.md). |

## Start here
1. Read `coverage_report.md` for the overall picture.
2. Read `worked_example.md` to see which field each value of one record feeds.
3. Open the main `.sssom.tsv` in a spreadsheet, with [docs/glossary.md](../docs/glossary.md) at hand for the columns.
4. Look in `curation.main.tsv` for the comment that explains a row.

## See also
[protocol/conventions.md](../protocol/conventions.md) (the rules the rows follow), [AGENTS.md](../AGENTS.md) (how to change a row)
