# Process: commands per phase

Paths assume the project layout in SKILL.md; `S=<skill dir>/scripts`.

## Pre-flight
`python3 -I -c "import yaml"` must succeed. `-I` ignores user site-packages, so a PyYAML installed with `pip --user`
does not count. If it fails, look for another local interpreter that has it (`/usr/bin/python3 -I -c "import yaml"`)
and use that one throughout. Don't download or install packages unless the user allows it; in an offline or
"no downloads" run, stop and report instead.

## Pre-mapping
1. Download sources into `sources/` (data only), or use the files the user gave you. Record each one:
   `python3 -I $S/manifest.py add sources/manifest.tsv <file> --url <URL> --retrieved <YYYY-MM-DD> [--licence …]`
   (the file path is relative to the manifest's folder: for `sources/checklist.xml` write `checklist.xml`;
   computes the sha256; the licence stays `TODO` until you have checked it), then
   `python3 -I $S/manifest.py check sources/manifest.tsv`.
2. Write `protocol/use_case.md` and `protocol/prior_art.md` (search for existing crosswalks; say why each doesn't fit).
   Ask the user for the strictness level (1 loose, 2 standard, 3 strict; `predicate_and_confidence_rubric.md`) and
   record it in the protocol, in the Pre-mapping C18 note and in the set header comment. A level the owner already
   stated (in the task, a brief or the project files) counts as their answer; keep it. Only if there is none and
   nobody can be asked, use level 3 and mark it as your call.
3. Copy the SSSOM schema (`assets/sssom_schema_v1.0.0.yaml`) to `sources/` or point the config at the asset.
4. Answers: copy the structure from `references/checklist_questions.md` into `protocol/checklist_answers.yaml`.
   Check them: `python3 -I $S/fill_checklist.py --template <checklist.xlsx> --answers protocol/checklist_answers.yaml
   --cells <skill>/assets/checklist_cells.yaml --check-only`. Every expected cell must be answered: use
   `"deferred"` + a note for later phases. `fill_checklist.py --template <xlsx> --dump` lists every question cell
   and every dropdown cell with its allowed values.

## Inventories
See `inventory_format.md`. Print the counts and compare them with the source documents.

## Mapping
1. `cp <skill>/assets/set_config.template.yaml mapping/set_config.main.yaml`, then fill in paths, `curie_map`,
   metadata and `inherited_weight`. Set `require_subject_coverage`/`require_object_coverage` to true for the main set.
2. `cp <skill>/assets/curation.template.tsv mapping/curation.main.tsv` and curate (rubric reference).
3. `python3 -I $S/build_sssom.py mapping/set_config.main.yaml`, then fix whatever it reports, until it builds.
4. `python3 -I $S/validate_sssom.py <out.sssom.tsv> --config mapping/set_config.main.yaml` → exit 0.
5. `python3 -I $S/coverage_report.py --config mapping/set_config.main.yaml [--config …core.yaml] --example
   mapping/worked_example.md --out mapping/coverage_report.md`.
6. Write `mapping/worked_example.md`: one success and one failing record.
7. Snapshot: `python3 -I $S/snapshot.py --dest mapping/versions/<v> --config mapping/set_config.main.yaml [--config …]
   --extra mapping/coverage_report.md --extra mapping/worked_example.md --extra protocol/checklist_answers.yaml
   --extra review/review_record.md` once that record exists (it is written at the first review). The snapshot's
   config points `promote.review_record` back at the live record; the extra keeps a copy as it was at this version.
8. Fill the Mapping sheet (platform, people, date, time, output file).

## Review
1. Fill the placeholders in `adversarial_review_prompt.md` → `review/mapping-review-NN-prompt.md`, then run
   the reviewer read-only.
2. Write `review/mapping-review-NN-triage.md` (finding → accepted/rejected + evidence → fix).
3. Minor route: bump versions in the configs and answers first, then edit the curation, rebuild, validate,
   regenerate the report, snapshot, and run a short re-review on the diff. Keep both versions for comparison:
   `python3 -I $S/compare_sets.py mapping/versions/<old>/<set>.sssom.tsv mapping/versions/<new>/<set>.sssom.tsv
   --out mapping/comparison/<old>_vs_<new>/<set>.diff.md`. For a table with one line per difference (to filter
   or process), add `python3 -I $S/diff_sssom.py OLD NEW --out <set>.diff.csv`.
4. Write `review/review_record.md`: reviewers (person or model), date, file and protocol versions, answers to
   Review C5–C8, route, and whether the decision is provisional.
5. Fill the Review sheet. Hosting/Maintenance: actual events, or `deferred` + note.

## Finish
`python3 -I $S/fill_checklist.py --template <xlsx> --answers … --cells … --xlsx-out protocol/<name>-filled.xlsx
--md-out protocol/protocol.md`. Rebuild from the latest snapshot inputs and `cmp` against the snapshot outputs.

## Optional extra checks before publishing
- `bash $S/setup_sssom_py.sh` (pinned sssom-py in `.venv`), then `.venv/bin/sssom validate <file>` (reference
  implementation; exit 1 and an `Error:` line on invalid files). It fills a missing `mapping_set_id` or `license`
  with a default before validating, so it does not report them; `validate_sssom.py` does.
- Executable conversion: express the `value_transformation` paths as a LinkML-Map TransformationSpecification
  (https://linkml.io/linkml-map/). SSSOM records the correspondences; LinkML-Map runs the conversion.
- Register the `mapping_set_id` (w3id) and publish in a mapping repository (RDA FAIR Mappings G-Rec 3/4).
