# mapping/versions/

One frozen snapshot per released version of the mapping, in folders named by version number (`<major>.<minor>.<patch>`).
Never edit anything inside a snapshot.

A snapshot holds the built `.sssom.tsv` files, the curation tables and set configs, the coverage report, the
worked example, `conventions.md`, `checklist_answers.yaml`, the review record, the extracted inventory and the SSSOM schema
as they were at that version. Early snapshots hold fewer of these files (for example, `conventions.md` from 1.2.0, the review record from 1.3.0).

To change the mapping: raise `mapping_set_version` in `mapping/set_config.*.yaml`, rebuild, snapshot the new version, and add
a comparison under `mapping/comparison/`. The exact steps are in `AGENTS.md`.

See also: [../comparison/README.md](../comparison/README.md), [../../AGENTS.md](../../AGENTS.md)
