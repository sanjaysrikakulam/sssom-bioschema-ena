# mapping/

## What this folder is
The mapping itself: which BioSchemas BioSample property corresponds to which ENA ERC000053 field, and how.
It is written in SSSOM (Simple Standard for Sharing Ontological Mappings), a table format where each row is one
mapping, with a predicate saying how the two terms relate. A predicate is the relation word, such as
`skos:exactMatch` (same meaning) or `skos:relatedMatch` (related). It is an **AI draft**: no person has reviewed it
yet (review decision: provisional, 1 of 2).

## What's inside
| File or folder | What it is | How to read it / what to expect |
|---|---|---|
| `curation.main.tsv`, `curation.core.tsv` | The curation tables: where the decisions are made, one row per mapping. "main" is the checklist set, "core" the extra set for ENA sample fields outside the checklist. | Open in a spreadsheet. Read `subject_id` (source property), `predicate_id`, `object_id` (target field), `base_confidence` (the evidence score, 0 to 1; a mapping row needs 0.5 or more), `disposition` (what to do to use the row), `value_transformation` and `comment`. This is the file to edit. |
| `set_config.main.yaml`, `set_config.core.yaml` | Settings for each set: input files, set version (`mapping_set_version`), and the weight for inherited properties. | A short text file. Open in a text editor. |
| `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` | The built main mapping file. | Open in a spreadsheet; lines starting with `#` are header metadata. One row per mapping. `confidence` is `base_confidence` times 0.75 for inherited properties. Rows with `sssom:NoTermFound` mean "no counterpart". Generated: never edit by hand. |
| `bioschemas-biosample-0.2-draft_to_ena-sample-core.sssom.tsv` | The built extra set. | Same layout. Generated. |
| `coverage_report.md` | Status of every target field and what the submitter must still supply. | Read the summary at the top, then the per-field tables. Generated. |
| `worked_example.md` | An invented BioSchemas record run through the mapping, and one that fails. | Read it to see what a row does in practice. |
| `versions/` | Frozen snapshots of each released version. | See its README. |
| `comparison/` | Older and newer versions side by side, with change reports. | See its README. |

## Start here
1. Read `coverage_report.md` for the overall picture.
2. Read `worked_example.md` to see the mapping used on one record.
3. Open the main `.sssom.tsv` in a spreadsheet; use `../docs/glossary.md` for the columns.
4. Look in `curation.main.tsv` for the comment that explains a row.

## See also
[versions/](versions/README.md), [comparison/](comparison/README.md), [protocol/conventions.md](../protocol/conventions.md), [docs/glossary.md](../docs/glossary.md), [AGENTS.md](../AGENTS.md)
