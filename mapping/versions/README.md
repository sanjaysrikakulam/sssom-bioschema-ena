# mapping/versions/

## What this folder is
One **snapshot** per released version of the mapping: a frozen copy of everything needed to rebuild that version.
Folders are named by version number (for example `1.4.2`). **Never edit anything inside a snapshot.**

## What's inside
| Entry | What it is | How to read it / what to expect |
|---|---|---|
| `<version>/` (one per release) | The snapshot. It holds the built `.sssom.tsv` files, curation tables and set configs, `coverage_report.md`, `worked_example.md`, `checklist_answers.yaml`, an `inventory/` copy and, from 1.1.0 on, the SSSOM schema. Later ones also hold `conventions.md` and `review_record.md`. | Open the same files as in `../` but frozen at that version. Early snapshots hold fewer files (for example, `conventions.md` appears from 1.2.0 and the review record from 1.3.0). Check a folder with `ls` to see what it has. |
| `1.0.0/` | The first snapshot, kept as made. | Has its own `README.md` that explains a known defect: its config paths do not resolve from inside it. From 1.1.0 on, snapshots rebuild on their own. |

The newest version is the one in `../` (the live files). `bash reproduce.sh` checks that they are equal.

## Start here
1. Pick a version and open its `coverage_report.md` for a summary.
2. To see what changed between versions, go to `../comparison/` instead of reading snapshots side by side.

## To make a new version
Raise `mapping_set_version` in `mapping/set_config.*.yaml`, rebuild, snapshot, and add a comparison. The exact steps are in `AGENTS.md`.

## See also
[comparison/](../comparison/README.md), [mapping/](../README.md), [AGENTS.md](../../AGENTS.md)
