# mapping/versions/

## What this folder is
One **snapshot** per released version of the mapping: a frozen copy of everything needed to rebuild that version.
Folders are named by version number; the highest number is the current version (list them with
`ls mapping/versions/`).
**Never edit anything inside a snapshot.** To see what changed between two versions, use
[../comparison/](../comparison/README.md) instead of opening two snapshots side by side.

## What's inside
Every snapshot holds the two built `.sssom.tsv` files, the curation tables and set configs, `coverage_report.md`,
`worked_example.md`, `checklist_answers.yaml` and an `inventory/` copy. Later snapshots hold more:

| From version | Also holds |
|---|---|
| 1.0.0 | Its own `README.md`: a known defect, its config paths do not resolve from inside it. From 1.1.0 on, snapshots rebuild on their own. |
| 1.1.0 | `sssom_schema_v1.0.0.yaml` (the pinned SSSOM schema) |
| 1.2.0 | `conventions.md` (the protocol rules) |
| 1.3.0 | `review_record.md` |
| 1.5.0 | `manifest.tsv` (the pinned sources) |
| 1.6.2 | `test_records.tsv` |

`bash reproduce.sh` checks that the built `.sssom.tsv` files in `../` equal those of the newest snapshot (check 6)
and that the newest snapshot rebuilds byte for byte from its own inputs (check 7). The live
`protocol/checklist_answers.yaml` and `review/review_record.md` may be ahead of their copies in the newest
snapshot (owner decision).

## Start here
Pick a version and open its `coverage_report.md` for a summary.

## To make a new version
Raise `mapping_set_version` in `mapping/set_config.*.yaml`, rebuild, snapshot with `snapshot.py`, and add a
comparison. The exact steps are in [AGENTS.md](../../AGENTS.md) ("Versions and reproducibility").
