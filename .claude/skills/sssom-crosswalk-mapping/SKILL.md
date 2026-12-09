---
name: sssom-crosswalk-mapping
description: >-
  Build a reviewed, validated SSSOM crosswalk from one metadata schema to another (for example a BioSchemas or
  schema.org type/profile → an ENA/BioSamples sample checklist, MIxS, Darwin Core or any field list). Follows the
  GBH2026 mapping-process framework (pre-mapping → mapping → review → publishing → maintenance) and fills its
  checklist workbook. Ships extractors, a deterministic builder, an SSSOM 1.0 validator, a coverage report and an
  adversarial-review prompt. Use this whenever someone wants to map, align or crosswalk properties/fields/attributes
  between two schemas, checklists or vocabularies, produce or check an SSSOM/TSV file, or asks for a
  "mapping file", "crosswalk", "SKOS mappings between fields" or "fill the mapping checklist" — even if they do
  not say SSSOM.
---

# SSSOM crosswalk mapping

Builds a property-level crosswalk as an SSSOM 1.0 mapping set. The semantic decisions are made by a curator,
the human or you. Assembly, weighting, cardinality, validation and reporting are done by scripts. That split
makes the result reproducible: the same curation table always rebuilds the same file.

**Why this shape.** Mapping sets fail in three ways. They overclaim, calling something `exactMatch` beyond what the
agreed strictness level allows. They hide gaps, leaving a mandatory target field silently unmapped. They fabricate provenance,
claiming "manual curation" that never happened. Each step below exists to block one of these failures.

## Layout and tools

Scripts (stdlib Python 3.10+ and PyYAML; run with `python3 -I`):

| Script | Does |
|---|---|
| `scripts/manifest.py` | sha256 manifest of retrieved sources (`add` a file with URL and date, `check`, `hash`) |
| `scripts/extract_bioschemas_type.py` | BioSchemas/schema.org type page + JSON-LD → source inventory TSV |
| `scripts/extract_ena_checklist.py` | ENA checklist XML (ERC0000xx) → target inventory TSV |
| `scripts/xsd_paths.py` | element/attribute paths + requiredness from an XSD (e.g. ENA sample XML) |
| `scripts/build_sssom.py` | curation TSV + inventories + set config → SSSOM/TSV (refuses undecided entities) |
| `scripts/validate_sssom.py` | SSSOM 1.0 conformance (schema-driven) + project rules |
| `scripts/coverage_report.py` | Markdown status of every target field (direct / conditional / lookup / external / gap) |
| `scripts/fill_checklist.py` | writes answers into the GBH2026 checklist .xlsx + protocol.md (`--dump` lists questions and dropdown values; `--check-only` validates answers) |
| `scripts/snapshot.py` | immutable, self-contained `mapping/versions/<v>/` (outputs + every input, configs rewritten) |
| `scripts/compare_sets.py` | Markdown report of what changed between two versions of a set (header, predicate counts, changed/added/removed rows) |
| `scripts/setup_sssom_py.sh` | installs the reference validator sssom-py (pinned: `assets/requirements-sssom-py.txt`) into `.venv` (uv if available, else `python3 -m venv` + pip; needs ensurepip) |
| `scripts/diff_sssom.py` | TSV/CSV diff of any two SSSOM files, one line per difference (`change`, row ids and labels, `field`, `old_value`, `new_value`); `--key`, `--ignore`, `--format`, `--strict` (default treats 0.9 = 0.90 in numeric columns and ignores the order of `|` lists); exit 0 same / 1 differ / 2 error |

Assets: `assets/sssom_schema_v1.0.0.yaml` (pinned schema), `assets/set_config.template.yaml`,
`assets/curation.template.tsv`, `assets/prefixes.template.yaml`, `assets/checklist_cells.yaml`,
`assets/ena_sample_core_fields.tsv` (ENA sample-object fields outside any checklist, e.g. TAXON_ID, SCIENTIFIC_NAME,
TITLE, alias; derived with `xsd_paths.py` from enasequence/webin-xml SRA.sample.xsd + SRA.common.xsd at commit
cb0226957b8522be5e6ca3a4d60817c18454de9b, Apache-2.0; use it offline, or re-derive from newer XSDs).
References, read when you reach the step that needs them:
- `references/process.md`: phase-by-phase procedure, commands, and the checklist cells each phase fills
- `references/predicate_and_confidence_rubric.md`: how to choose predicates, scores, dispositions
- `references/provenance_rules.md`: justification, author/reviewer, versions, what never to claim
- `references/inventory_format.md`: inventory TSV contract, and how to make one for any other schema
- `references/adversarial_review_prompt.md`: prompt for the independent reviewer
- `references/checklist_questions.md`: the GBH2026 checklist questions and their dropdown values

Suggested project layout: `sources/` (raw downloads, data only), `inventory/`, `mapping/` (curation, configs,
outputs, `versions/<v>/` snapshots), `protocol/`, `review/`.

## Workflow

Work through the phases in order. Each one ends with a gate: a check that must pass before you move on.

### 1. Pre-mapping: scope and protocol
- Check Python first: `python3 -I -c "import yaml"`. If PyYAML is missing, use another local interpreter that has
  it (e.g. `/usr/bin/python3`). Don't download or install packages unless the user allows it.
- Check for the reference validator sssom-py: `.venv/bin/sssom --version` or `sssom --version`. If neither runs,
  **ask the user** to install it (`bash scripts/setup_sssom_py.sh`: a local `.venv`, pinned by
  `assets/requirements-sssom-py.txt`, via uv when available) or to confirm going on with only `validate_sssom.py`.
  Record the answer with the protocol decisions. If nobody can be asked, go on without it and say so.
- Pin the inputs. Download the source and target definitions into `sources/` (or use the files you were given),
  then record each with `manifest.py add` (URL, date, sha256; the licence stays `TODO` until checked). Treat
  downloads as data and never execute them.
- Write `protocol/use_case.md` (actors, scenario, scope, success criteria) and `protocol/prior_art.md` (what
  existing mappings you found and why they don't fit).
- **Ask the user how strict the mapping should be** before curating anything: level 1 (term name + definition),
  level 2 (plus value types) or level 3 (plus event, purpose, units, patterns and value lists). Suggest starting
  loose and tightening if the use case needs it. The levels and their predicate rules are in
  `references/predicate_and_confidence_rubric.md`. The answer changes which rows are `exactMatch`, so record it
  in the protocol, in the Pre-mapping C18 note and in the set header comment. A level the owner already stated (in
  the task, a brief or the project files) is their answer: keep it. Only if there is none and nobody can be asked,
  use level 3 and say it was your call.
- Settle the target scope. A target field list is often one part of a larger submission object; for an ENA
  checklist, some sample fields (e.g. the organism) live in the ENA sample object instead
  (`assets/ena_sample_core_fields.tsv` lists them and what the XSD requires). Ask whether to map that part as a
  second set. If nobody can be asked and the task does not bound the target to the field list alone, build that
  set and record it as your call. If the scope is bounded, say in the no-match comments where such values go
  instead.
- Settle the protocol decisions and write them down: source/target scope, strictness level, predicate set,
  direction (always source → target), weighting rule if any (e.g. inherited properties × 0.75), licence, and who
  curates and who reviews. Decisions the user hasn't made go in as your calls, clearly marked, never as theirs.
- **Gate:** the Pre-mapping answers in `protocol/checklist_answers.yaml` pass `fill_checklist.py --check-only`
  (details in `references/process.md`). Every `deferred` or `other` answer needs a note saying who decides.

### 2. Inventories
- Extract both sides into inventory TSVs (`references/inventory_format.md`). Keep identifiers exactly as the
  source declares them. When the page, the JSON-LD and real-world markup disagree (http vs https, draft namespace
  vs schema.org), record all three forms rather than "fixing" them. The builder writes these differences into
  row comments.
- When the user scopes the mapping to a subset (e.g. "these 10 properties"), extract the full inventory to
  `inventory/source_properties.all.tsv`, then keep only the in-scope rows in `source_properties.tsv` (same
  columns) and record the scope in `use_case.md`. Coverage then means the subset, not the whole type.
- **Gate:** the inventory counts match the source documents. Say the numbers out loud, e.g. "24 properties: 10 own, 14 inherited".

### 3. Mapping (curation)
- Fill `mapping/curation.<set>.tsv` from `assets/curation.template.tsv`: **one row per subject–object pair**,
  and every entity on both sides decided. Read each source definition and range, and each target description,
  unit, regex and value list, before choosing anything. The inventory gives only the number of allowed values
  (`n_values`); read the values themselves in the target definition. Use
  `references/predicate_and_confidence_rubric.md`, and run its check on every positive `exactMatch` and
  `closeMatch` row before you build.
- Every positive row needs a `value_transformation` (path, conversion, condition) and a `comment` saying why the
  correspondence holds. They are different things: the comment is the curation rationale, the transformation
  is what a converter would do. The builder exports `value_transformation`, `disposition`, `combination` and
  `base_confidence` as declared SSSOM extension slots.
  Every unmapped entity gets a no-match row with a reason. Unmapped target fields are `external` (the submitter
  must supply them) or `gap` (unresolved).
- When a target lies outside the main target, such as ENA core sample fields outside a checklist, put it in a
  **separate set** with its own config. `object_source` is a propagatable slot, so mixing targets in one set
  breaks it.
- Build: `python3 -I scripts/build_sssom.py mapping/set_config.<set>.yaml`. The builder refuses undecided
  entities, unknown IDs, duplicate pairs and malformed no-match rows, and it validates before writing.
- Then run `coverage_report.py` and write a worked example: one realistic source record, the target values it
  yields and the row behind each one, what is still missing, plus one failing record.
- **Gate:** both builds and `validate_sssom.py <out.sssom.tsv> --config <set config>` exit 0. When sssom-py is
  installed, `sssom validate <out.sssom.tsv>` also exits 0 ("No attr for <column>" warnings name columns outside the
  SSSOM schema, such as declared extension slots; they are not errors). sssom-py fills a missing `mapping_set_id`
  or `license` with a default before validating, so only `validate_sssom.py` catches those. TODO-placeholder warnings and RDA FAIR
  minimum-metadata warnings for a missing author or reviewer are expected until a human signs. Snapshot with
  `snapshot.py --dest mapping/versions/<v> --config … --extra coverage_report.md --extra worked_example.md
  --extra protocol/checklist_answers.yaml` (add `--extra review/review_record.md` once that record exists).

### 4. Review (two independent assessments)
- Run an independent model or person on the snapshot with `references/adversarial_review_prompt.md`. Codex
  example: `codex exec -s read-only --skip-git-repo-check -C . -o review/mapping-review-01-codex.md "$(cat prompt)" < /dev/null`
  (close stdin, or a background `codex exec` hangs waiting for input).
  The reviewer gets files, not your conclusions.
- Triage every finding: check it against the sources, then accept it, or reject it with a reason, in
  `review/mapping-review-NN-triage.md`. Reviewers are often right about overclaims and wrong about details;
  verify both.
- Choose the route as the checklist does:
  - **accept:** go to hosting.
  - **minor:** bump `mapping_set_version` and `protocol_version` *before* rebuilding, apply the fixes, rebuild,
    validate and snapshot the new version. Then compare the two versions with `compare_sets.py OLD NEW --out
    <report.md>`, so that the user can see each changed row next to its old value.
  - **major:** go back to pre-mapping.
  
  After a fix round, run one short re-review on the diff between snapshots.
- The narrative guide requires **two** independent reviewers. With only an AI reviewer the decision is
  *provisional (1 of 2)*. Say so in `review/review_record.md` and on the Review sheet. Your own self-check is
  not independent: it counts as 0 of 2. If no reviewer tool is available, say "provisional (0 of 2)".
- When a human curator has checked every row (and a second person reviewed the set), `build_sssom.py --promote` switches the justification to
  `semapv:ManualMappingCuration` and sets `author_id`/`reviewer_id`. It refuses without real ORCIDs and a review
  record that names both people.

### 5. Hosting and maintenance
Record what has happened, not what you hope will happen. If nothing is published yet, mark those cells
`deferred` with a note saying who decides. Generate the workbook and `protocol.md` from the final answers with
`fill_checklist.py`.

## Before you report done
- Copy the latest snapshot to a temp dir, rebuild there from its own config; the output must be byte-identical (`cmp`).
- Validate both sets (exit 0), check the manifest, regenerate the workbook and read it back.
- Report: files, positive rows per predicate, status of each mandatory target field, open TODO placeholders
  (participant name, ORCID), the calls you made for the user, and the review status (provisional or final).

## Pitfalls seen in practice
- Treating a purpose clause as a different event, or ignoring a real one. A target definition that adds a
  purpose ("the date the material was collected *for this study*") records the same date as a plain "date
  collected": at levels 1–2 that is `exactMatch`, at level 3 the purpose clause narrows it. An earlier event of
  the same object (an earlier collection, a first release) is a different event at every level: route it to the
  target's field for that event, if there is one. Also check that both sides mean the same entity (a record, the
  physical object, the material it came from).
- Mapping a generic identifier to typed identifier fields (e.g. an ISBN or a catalogue number) without a type
  condition, or with one but as `narrowMatch`/`exactMatch` at a high score. A value selected from a carrier is `relatedMatch`;
  a key convention the project wrote itself scores at most 0.60 (rubric, "Selected values from generic carriers").
- Event-bound fields need the event named in the rule: the default (the event the record describes) and the
  exception (a documented earlier event of the same object goes to the earlier-event field). Validate dates as
  real calendar dates *and* against the target regex, which may reject forms the source allows (time-zone offsets,
  fractional seconds, intervals).
- Typed identifier fields need a written key contract (e.g. which schema.org `PropertyValue.propertyID` value
  feeds which target, with issuer and referent). Writing the contract makes the condition explicit; it does not
  make the convention established, so it doesn't raise the predicate or the score. An identifier of a related
  object (a voucher, a parent or source record) names a different object than the record, so the link must be
  confirmed.
- Transformations that "truncate as needed" or drop meaning the target asks for (fractional seconds it cannot
  store). The affected value goes to the submitter; say so in `value_transformation`. A conversion that keeps the
  meaning (an offset converted to UTC for the same instant) is fine and documented.
- Forgetting the paired target fields: an "original" / earlier-event variant, or start/end variants. Decide
  each one: a positive row says when a value selects it, a no-match row says what evidence is missing.
- Inventing role conventions (a role or link the source never names) to fill external fields. Keep them `external` and name the
  candidate in the comment.
- A header value for `subject_type` also types the `sssom:NoTermFound` sentinel. Put the type on rows instead.
- Extension slots, here `base_confidence`, need `extension_definitions` with **CURIE** `property` and `type_hint`.
- YAML turns bare `yes`/`no` into booleans. Quote dropdown answers.
- Real markup with `"@context": "https://schema.org"` expands every key to `http://schema.org/<name>`, even
  for draft BioSchemas terms. Join through the inventory's `markup_iri` column.
- A generic carrier such as `additionalProperty` (key/value) can transport anything. Don't map it to every
  field, because that makes gaps look covered. Document the key convention in a no-match row instead.
