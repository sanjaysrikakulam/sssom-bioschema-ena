# Process: commands per phase

Paths assume the project layout in SKILL.md; `S=<skill dir>/scripts`.

## Pre-flight
`python3 -I -c "import yaml"` must succeed. `-I` ignores user site-packages, so a PyYAML installed with `pip --user`
does not count. If it fails, look for another local interpreter that has it (`/usr/bin/python3 -I -c "import yaml"`)
and use that one throughout. Don't download or install packages unless the user allows it; in an offline or
"no downloads" run, stop and report instead.

## Pre-mapping
1. Download sources into `sources/` (data only), or use the files the user gave you: the source and target
   definitions, the definitions of nested types a value passes through, the rest of the submission object, and
   value lists for checks (SKILL.md, "Pin the inputs"). A nested type you cannot pin is decided from its published
   definition you can cite (URL, version), with "definition not pinned" in the row comment; a branch whose nested
   definition you cannot state is left out and the gap recorded. Record each file:
   `python3 -I $S/manifest.py add sources/manifest.tsv <file> --url <URL> --retrieved <YYYY-MM-DD> [--licence …]`
   (the file path is relative to the manifest's folder: for `sources/checklist.xml` write `checklist.xml`;
   computes the sha256; the licence stays `TODO` until you have checked it), then
   `python3 -I $S/manifest.py check sources/manifest.tsv`.
2. Write `protocol/use_case.md` and `protocol/prior_art.md` (search for existing crosswalks; say why each doesn't fit;
   offline with no supplied evidence, record the status as unknown).
   Ask the owner the pre-mapping questions in SKILL.md, phase 1 (strictness level, conditional rows, target scope,
   weighting, reviewers, licence, converter notes, sssom-py), each once, and record the answers (or your calls, with the
   defaults) in the protocol before mapping starts.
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
   metadata and `inherited_weight`. Set `require_subject_coverage`/`require_object_coverage` to true for the main set;
   a second set (e.g. the rest of the submission object) sets `require_subject_coverage: false`.
2. `cp <skill>/assets/curation.template.tsv mapping/curation.main.tsv` and curate (rubric reference).
   Decide each row with the rubric's ordered steps ("Decide each row"): referent, scope and components; then the
   predicate from the definitions at the chosen level; only then whether a check confirms or selects. Then do
   the external pass over every target still `external`/`gap` (rubric, "Conditional rows"). `value_transformation`
   is defined in SKILL.md, phase 3. Optional, only if the owner wants converter notes: converter examples in
   `mapping/test_records.tsv` (from `<skill>/assets/test_records.template.tsv`).
3. `python3 -I $S/build_sssom.py mapping/set_config.main.yaml`, then fix whatever it reports, until it builds.
4. `python3 -I $S/validate_sssom.py <out.sssom.tsv> --config mapping/set_config.main.yaml` → exit 0.
5. Write `mapping/worked_example.md`: one record, and for each of its values the target field it lands in (and the
   row), or that the field stays empty.
6. `python3 -I $S/coverage_report.py --config mapping/set_config.main.yaml [--config …core.yaml] --example
   mapping/worked_example.md --out mapping/coverage_report.md` (it links the example written in step 5).
7. Snapshot: `python3 -I $S/snapshot.py --dest mapping/versions/<v> --config mapping/set_config.main.yaml [--config …]
   --extra mapping/coverage_report.md --extra mapping/worked_example.md --extra protocol/checklist_answers.yaml`,
   plus `--extra` for every project document a row cites (e.g. `protocol/conventions.md`; not pinned sources);
   extras land flat in the snapshot folder by file name;
   add `--extra mapping/test_records.tsv` if that file exists, and `--extra review/review_record.md` once that record exists (phase 4 writes it, as a pending record with zero reviews if none has happened yet). The snapshot's
   config points `promote.review_record` back at the live record; the extra keeps a copy as it was at this version.
   `snapshot.py` only copies: rebuild from the copy and `cmp` yourself (SKILL.md, "Before you report done").
8. Fill the Mapping sheet (platform, people, date, time, output file).

## Review
1. Give the finished SSSOM file (with the curation, inventories, sources and protocol) to the human reviewers;
   `adversarial_review_prompt.md` is an optional checklist for them.
2. Write `review/review_record.md`: reviewers, date, file and protocol versions, answers to Review C5–C8, route,
   and "provisional (n of 2)" until two people have reported (an AI check counts as 0). Before any review, write it
   as pending (0 of 2), with the assessments and route not yet made marked `deferred` + note on the Review sheet;
   AI-drafted rows stay `semapv:UnspecifiedMatching` with empty `author_id`/`reviewer_id`.
   Promotion (SKILL.md, phase 4): a new version built with `build_sssom.py <config> --promote` and snapshotted with
   `--extra review/review_record.md`; rebuilding it needs `--promote` and the snapshot's copy of the record.
3. Minor route: bump versions in the configs and answers first, then edit the curation, rebuild, validate,
   regenerate the report and snapshot. Keep both versions for comparison:
   `python3 -I $S/compare_sets.py mapping/versions/<old>/<set>.sssom.tsv mapping/versions/<new>/<set>.sssom.tsv
   --out mapping/comparison/<old>_vs_<new>/<set>.diff.md`. For a table with one line per difference (to filter
   or process), add `python3 -I $S/diff_sssom.py OLD NEW --out <set>.diff.csv`.
4. Fill the Review sheet. Hosting/Maintenance: actual events, or `deferred` + note.

## Finish
`python3 -I $S/fill_checklist.py --template <xlsx> --answers … --cells … --xlsx-out protocol/<name>-filled.xlsx
--md-out protocol/protocol.md`. The filled workbook stays in `protocol/`, not in `sources/manifest.tsv` (`manifest.py add`
refuses files outside the manifest's folder). Rebuild from the latest snapshot inputs and `cmp` against the snapshot outputs.

## Optional extra checks before publishing
- `bash $S/setup_sssom_py.sh` (pinned sssom-py in `.venv`), then `.venv/bin/sssom validate <file>` (reference
  implementation; exit 1 and an `Error:` line on invalid files). It fills a missing `mapping_set_id` or `license`
  with a default before validating, so it does not report them; `validate_sssom.py` does.
- Executable conversion: express the `value_transformation` paths as a LinkML-Map TransformationSpecification
  (https://linkml.io/linkml-map/). SSSOM records the correspondences; LinkML-Map runs the conversion.
- Register the `mapping_set_id` (w3id) and publish in a mapping repository (RDA FAIR Mappings G-Rec 3/4).
