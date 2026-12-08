# Process: commands per phase

Paths assume the project layout in SKILL.md; `S=<skill dir>/scripts`.

## Pre-mapping
1. Download sources into `sources/` (data only). Record them:
   `python3 -I $S/manifest.py hash sources/*`, write `sources/manifest.tsv`
   (`file, url, retrieved, sha256, licence, note`), then `python3 -I $S/manifest.py check sources/manifest.tsv`.
2. Write `protocol/use_case.md` and `protocol/prior_art.md` (search for existing crosswalks; say why each doesn't fit).
   Ask the user for the strictness level (1 loose, 2 standard, 3 strict; `predicate_and_confidence_rubric.md`) and
   record it in the protocol, in the Pre-mapping C18 note and in the set header comment. Keep a level the project
   already records. If there is none and nobody can be asked, use level 3 and mark it as your call.
3. Copy the SSSOM schema (`assets/sssom_schema_v1.0.0.yaml`) to `sources/` or point the config at the asset.
4. Answers: copy the structure from `references/checklist_questions.md` into `protocol/checklist_answers.yaml`.
   Check them: `python3 -I $S/fill_checklist.py --template <checklist.xlsx> --answers protocol/checklist_answers.yaml
   --cells <skill>/assets/checklist_cells.yaml --check-only`. Every expected cell must be answered: use
   `"deferred"` + a note for later phases.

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
   --extra mapping/coverage_report.md --extra mapping/worked_example.md --extra protocol/checklist_answers.yaml`.
8. Fill the Mapping sheet (platform, people, date, time, output file).

## Review
1. Fill the placeholders in `adversarial_review_prompt.md` → `review/mapping-review-NN-prompt.md`, then run
   the reviewer read-only.
2. Write `review/mapping-review-NN-triage.md` (finding → accepted/rejected + evidence → fix).
3. Minor route: bump versions in the configs and answers first, then edit the curation, rebuild, validate,
   regenerate the report, snapshot, and run a short re-review on the diff. Keep both versions for comparison:
   `python3 -I $S/compare_sets.py mapping/versions/<old>/<set>.sssom.tsv mapping/versions/<new>/<set>.sssom.tsv
   --out mapping/comparison/<old>_vs_<new>/<set>.diff.md`.
4. Write `review/review_record.md`: reviewers (person or model), date, file and protocol versions, answers to
   Review C5–C8, route, and whether the decision is provisional.
5. Fill the Review sheet. Hosting/Maintenance: actual events, or `deferred` + note.

## Finish
`python3 -I $S/fill_checklist.py --template <xlsx> --answers … --cells … --xlsx-out protocol/<name>-filled.xlsx
--md-out protocol/protocol.md`. Rebuild from the latest snapshot inputs and `cmp` against the snapshot outputs.

## Optional extra checks before publishing
- `pip install sssom && sssom validate <file>` (reference implementation) where pip is available.
- Executable conversion: express the `value_transformation` paths as a LinkML-Map TransformationSpecification
  (https://linkml.io/linkml-map/). SSSOM records the correspondences; LinkML-Map runs the conversion.
- Register the `mapping_set_id` (w3id) and publish in a mapping repository (RDA FAIR Mappings G-Rec 3/4).
