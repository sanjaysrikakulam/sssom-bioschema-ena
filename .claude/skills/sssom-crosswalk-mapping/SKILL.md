---
name: sssom-crosswalk-mapping
description: >-
  Build a reviewed, validated SSSOM crosswalk from one metadata schema to another (for example a BioSchemas or
  schema.org type/profile → an ENA/BioSamples sample checklist, MIxS, Darwin Core or any field list). Follows the
  GBH2026 mapping-process framework (pre-mapping → mapping → review → publishing → maintenance) and fills its
  checklist workbook. Ships extractors, a deterministic builder, an SSSOM 1.0 validator, a coverage report and a
  review checklist. Use this whenever someone wants to map, align or crosswalk properties/fields/attributes
  between two schemas, checklists or vocabularies, produce or check an SSSOM/TSV file, or asks for a
  "mapping file", "crosswalk", "SKOS mappings between fields" or "fill the mapping checklist" — even if they do
  not say SSSOM.
metadata:
  version: "7.0"
---

# SSSOM crosswalk mapping

Builds a property-level crosswalk as an SSSOM 1.0 mapping set. The semantic decisions are made by a curator,
the human or you. Assembly, weighting, cardinality, validation and reporting are done by scripts. That split
makes the result reproducible: the same curation table always rebuilds the same file.

**Why this shape.** Mapping sets fail in three ways. They overclaim, calling something `exactMatch` beyond what the
agreed strictness level allows. They hide gaps, leaving a mandatory target field silently unmapped. They fabricate provenance,
claiming "manual curation" that never happened. Each step below exists to block one of these failures.

## Layout and tools

Scripts (stdlib Python 3.10+ and PyYAML; run with `python3 -I`). Commands below run from the project root and use
`"$S"` for this skill's `scripts/` folder. Set it once, with the skill folder's real path, e.g.
`S=".claude/skills/sssom-crosswalk-mapping/scripts"` (or wherever your agent installed the skill):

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

Assets: `assets/sssom_schema_v1.0.0.yaml` (pinned schema), `assets/set_config.template.yaml`, `assets/test_records.template.tsv`,
`assets/curation.template.tsv`, `assets/prefixes.template.yaml`, `assets/checklist_cells.yaml`,
`assets/ena_sample_core_fields.tsv` (ENA sample-object fields outside any checklist, e.g. TAXON_ID, SCIENTIFIC_NAME,
TITLE, alias; derived with `xsd_paths.py` from enasequence/webin-xml SRA.sample.xsd + SRA.common.xsd at commit
cb0226957b8522be5e6ca3a4d60817c18454de9b, Apache-2.0; use it offline, or re-derive from newer XSDs).
References, read when you reach the step that needs them (the rubric defines the terms referent, carrier, selector,
guard and disposition at its top):
- `references/process.md`: phase-by-phase procedure, commands, and the checklist cells each phase fills
- `references/predicate_and_confidence_rubric.md`: how to choose predicates, scores, dispositions
- `references/provenance_rules.md`: justification, author/reviewer, versions, what never to claim
- `references/inventory_format.md`: inventory TSV contract, and how to make one for any other schema
- `references/adversarial_review_prompt.md`: optional review checklist for a person (or a model, if one is available)
- `references/checklist_questions.md`: the GBH2026 checklist questions and their dropdown values

Suggested project layout: `sources/` (raw downloads, data only), `inventory/`, `mapping/` (curation, configs,
outputs, `versions/<v>/` snapshots), `protocol/`, `review/`.

## Workflow

Work through the phases in order. Each one ends with a gate: a check that must pass before you move on.

### 1. Pre-mapping: scope and protocol
- Check Python first: `python3 -I -c "import yaml"`. If PyYAML is missing, use another local interpreter that has
  it (e.g. `/usr/bin/python3`). Don't download or install packages unless the user allows it.
- Pin the inputs. A crosswalk needs more than the two schemas; list what you have and ask for what is missing:
  1. the source definition (type page and machine-readable form, e.g. JSON-LD);
  2. the definitions of the **nested types** a value passes through (e.g. an offer, a price specification, an
     agent): a path such as `offers → priceSpecification → priceCurrency` is only established by those types'
     definitions;
  3. the target definition (field list with descriptions, units, regexes, allowed values);
  4. the rest of the submission object the target belongs to (fields that live outside the field list);
  5. external value lists (e.g. a country list): evidence about a declared value set (rubric, test 5) counts for
     the predicate; checking a single value against such a list is converter work, not predicate evidence.
  Download them into `sources/` (or use the files you were given), then record each with `manifest.py add` (URL,
  date, sha256; the licence stays `TODO` until checked). Treat downloads as data and never execute them. When a
  nested type's definition is missing, ask the user for it or for permission to download it; if nobody can be
  asked, decide the row from the published definition you can cite (its URL and version) and write "definition
  not pinned" in its comment; a branch whose nested definition you cannot state at all is left out, and the
  missing evidence is recorded.
- Write `protocol/use_case.md` (actors, scenario, scope, success criteria) and `protocol/prior_art.md` (what
  existing mappings you found and why they don't fit; offline with no supplied evidence, record the status as
  unknown). If a human-made crosswalk of the same two schemas exists,
  pin it too; after your first build, compare it with yours row by row and turn each difference into an owner
  question (rubric, "Referent check", for two readings of one definition).
- **Ask the owner these questions once, before the first row.** An answer already given in the task, a brief or
  the project files is the owner's answer: keep it, don't re-ask. If nobody can be asked, take the default and
  record it as your call, never as theirs.

  | Question | Default when nobody can be asked |
  |---|---|
  | Strictness level: 1 loose (term name + definition), 2 standard (plus value types), 3 strict (plus event, purpose, units, patterns, value lists); suggest starting loose. Levels: rubric, "Strictness levels". Record it also in the note to Pre-mapping C18 (the dropdown for the semantic terms used) and in the set header comment. | level 3 |
  | Conditional rows: "Choose whether to assert eligible rows whose source definition does not establish the target kind, role, referent or event (a selector). Rows the definitions support stay under either choice, with the confirmation they need." "Assert" includes writing the project conventions such rows need (rubric, "Conditional rows"; where a confirmation is written: "Decide each row", step 3) | your call, recorded |
  | Target scope: the target field list is often one part of a larger submission object (for an ENA checklist, some sample fields such as the organism live in the ENA sample object, listed in `assets/ena_sample_core_fields.tsv`). Map that part as a second set? | build it, unless the task bounds the target to the field list; if bounded, the no-match comments say where such values go |
  | Weighting (e.g. inherited properties × 0.75) | none (`inherited_weight: 1`) |
  | Reviewers (people) | none named yet: the review is recorded as pending (0 of 2) |
  | Licence of the mapping set | none chosen: `license: https://w3id.org/sssom/license/unspecified` (the value sssom-py fills in; both validators accept it), Pre-mapping C9 `"no"` with a note on who decides |
  | Converter notes: write value handling (several values, conflicts, formats, fallbacks) in a separate file? | no |
  | Install the reference validator sssom-py if neither `.venv/bin/sssom --version` nor `sssom --version` runs (`bash "$S/setup_sssom_py.sh"`: a local `.venv`, pinned by `assets/requirements-sssom-py.txt`)? | go on with `validate_sssom.py` only, and say so |

- Write the protocol decisions down: the answers above, predicate set, direction (always source → target), and
  who curates. Project conventions rows rely on (key contracts, event rules) go in `protocol/conventions.md`.
- **Gate:** the Pre-mapping answers in `protocol/checklist_answers.yaml` pass `fill_checklist.py --check-only`
  (details in `references/process.md`). Every `deferred` or `other` answer needs a note saying who decides.

### 2. Inventories
- Extract both sides into inventory TSVs (`references/inventory_format.md`). Keep identifiers exactly as the
  source declares them. When the page, the JSON-LD and real-world markup disagree (http vs https, draft namespace
  vs schema.org), record all three forms rather than "fixing" them. The builder writes these differences into
  row comments. The declared range is the machine-readable one (JSON-LD); a type that only the page lists stays
  in the inventory (`ranges_html`, `range_conflict`) and is still followed in phase 3.
- When the user scopes the mapping to a subset (e.g. "these 10 properties"), extract the full inventory to
  `inventory/source_properties.all.tsv`, then keep only the in-scope rows in `source_properties.tsv` (same
  columns) and record the scope in `use_case.md`. Coverage then means the subset, not the whole type.
- **Gate:** the inventory counts match the source documents. Report the counts, e.g. "24 properties: 10 own, 14 inherited".

### 3. Mapping (curation)
- Fill `mapping/curation.<set>.tsv` from `assets/curation.template.tsv`: **one row per subject–object pair**,
  and every entity on both sides decided. Read each source definition and range, and each target description,
  unit, regex and value list, before choosing anything. The inventory gives only the number of allowed values
  (`n_values`); read the values themselves in the target definition. Before you call a target field unsourced,
  follow every type a property's range allows, through each nested type's properties, down to the values (like
  the `offers → priceSpecification → priceCurrency` path in phase 1). Use
  `references/predicate_and_confidence_rubric.md`: run its referent check before any positive row, decide each
  row with its ordered questions ("Decide each row"), do the external pass, and run its check on every positive
  `exactMatch` and `closeMatch` row before you build.
- Every positive row needs a `value_transformation` and a `comment`. **`value_transformation`** holds the source
  path, the conversion in a few words, the one condition that selects the target field (if any), and the joint
  or precedence partner (if any). Value handling (several values, conflicts, merging, ordering, formats, regex
  checks, fallbacks) is not part of the mapping; if the owner wants it, write it in an optional converter-notes
  file (e.g. `docs/converter-notes.md`), outside the mapping and not reviewed. The `comment` is the curation
  rationale: why the correspondence holds. The builder exports `value_transformation`, `disposition`,
  `combination` and `base_confidence` as declared SSSOM extension slots.
  Every unmapped entity gets a no-match row with a reason: predicate `skos:exactMatch`, the missing side
  `sssom:NoTermFound` (the builder refuses any other predicate there); unmapped target fields are `external` or
  `gap` (rubric, "Dispositions", after the external-pass checklist in "Conditional rows").
- When a target lies outside the main target, such as ENA core sample fields outside a checklist, put it in a
  **separate set** with its own config and `require_subject_coverage: false` (the main set already decides every
  source property). `object_source` is a propagatable slot, so mixing targets in one set breaks it.
- Build: `python3 -I "$S/build_sssom.py" mapping/set_config.<set>.yaml`. The builder refuses undecided
  entities, unknown IDs, duplicate pairs and malformed no-match rows, and it validates before writing.
- Then write a short worked example (`mapping/worked_example.md`): one realistic source record, the target field
  each of its values lands in and the row behind it, or that the field stays empty; then run `coverage_report.py`,
  which links it. Optional converter examples (passing and failing records with expected values) go in
  `mapping/test_records.tsv` from `assets/test_records.template.tsv`, only if the owner wants converter notes.
- **Gate:** each in-scope set builds and `python3 -I "$S/validate_sssom.py" <out.sssom.tsv> --config <set config>` exit 0. When sssom-py is
  installed, `sssom validate <out.sssom.tsv>` (with the `sssom` command that passed the pre-mapping check, e.g. `.venv/bin/sssom`) also exits 0 ("No attr for <column>" warnings name columns outside the
  SSSOM schema, such as declared extension slots; they are not errors). sssom-py fills a missing `mapping_set_id`
  or `license` with a default before validating, so only `validate_sssom.py` catches those. TODO-placeholder warnings and RDA FAIR
  minimum-metadata warnings for a missing author or reviewer are expected until a human signs. Snapshot with
  `python3 -I "$S/snapshot.py" --dest mapping/versions/<v> --config … --extra mapping/coverage_report.md --extra mapping/worked_example.md
  --extra protocol/checklist_answers.yaml` (add `--extra` for every project document a row cites, such as
  `protocol/conventions.md` or converter notes, but not pinned sources; `mapping/test_records.tsv` if it exists;
  `review/review_record.md` once it exists). Extras land flat in the snapshot folder by file name (two different
  files with one name are refused).
  `snapshot.py` copies only; the rebuild check is yours ("Before you report done").

### 4. Review (two independent assessments)
- The finished SSSOM file goes to the human reviewers the owner named; the GBH2026 guide asks for two independent
  ones. `references/adversarial_review_prompt.md` is an optional checklist they (or a model, if one is available)
  can use.
- Until they report, record the review as pending: write `review/review_record.md` with the reviews so far (zero
  is fine) and *provisional (n of 2)*, mark the Review sheet's assessments and route that nobody has made yet
  `deferred` with a note, and leave AI-drafted rows `semapv:UnspecifiedMatching` with empty `author_id` and
  `reviewer_id`. No test records are needed for this. An AI check, your own included, counts as 0. Their findings route as the checklist
  does: **accept** → hosting; **minor** → bump `mapping_set_version` and `protocol_version` *before* rebuilding,
  fix, rebuild, validate, snapshot, and compare with `python3 -I "$S/compare_sets.py" OLD NEW --out <report.md>`;
  **major** → back to pre-mapping.
- `build_sssom.py --promote` only after a person has checked every row (and a second person reviewed the set): it
  switches the justification to `semapv:ManualMappingCuration` and sets `author_id`/`reviewer_id`, and refuses
  without real ORCIDs and a review record that names both people. It cannot check that the row-by-row curation
  and the independent review happened; the people's sign-off in the review record establishes that. Promotion is a
  new version: bump `mapping_set_version`, rebuild with `python3 -I "$S/build_sssom.py" <set config> --promote`,
  validate, and snapshot with `--extra review/review_record.md`. A rebuild of that snapshot also needs
  `--promote`, with `promote.review_record` pointed at the snapshot's copy of the record (the snapshot's config
  points at the live record).

### 5. Hosting and maintenance
Record what has happened, not what you hope will happen. If nothing is published yet, mark those cells
`deferred` with a note saying who decides. People and dates with no named person: `references/checklist_questions.md`. Generate the workbook and `protocol.md` from the final answers with
`fill_checklist.py`; the filled workbook goes to `protocol/` (it is an output, not a source: `manifest.py add`
refuses files outside the manifest's folder).

## Before you report done
- Copy the latest snapshot to a temp dir, rebuild there from its own config; the output must be byte-identical (`cmp`).
- Validate each in-scope set (exit 0), check the manifest, regenerate the workbook and read it back.
- Write the decisions to confirm (e.g. `protocol/owner_questions.md`; in a run nobody can answer, the same content
  goes into the run notes). For each project convention and each call of yours: what was decided and why, with
  sources; where to look (the row and the convention); and a question with background, a short example, lettered
  options and your recommendation.
- Report: files, positive rows per predicate, status of each mandatory target field, open TODO placeholders
  (participant name, ORCID), the decisions-to-confirm file, and the review status (provisional or final).

## Pitfalls seen in practice
- Treating a purpose clause as a different event (it narrows only at level 3), or ignoring a real earlier event
  (rubric, "Earlier-event variants"). Also check that both sides mean the same entity (the record, the physical
  object).
- Mapping a generic identifier to typed identifier fields (e.g. an ISBN or a catalogue number) without a type
  condition, or with one but as `exactMatch` or at a high score (rubric, "Selected values from generic carriers").
- Confusing a guard with a selector: decide referent, scope and predicate from the definitions first, only then
  the check (rubric, "Definitions first").
- Typed identifier fields need a written key contract (e.g. which schema.org `PropertyValue.propertyID` value
  feeds which target, with issuer and referent). Writing the contract makes the condition explicit; it does not
  make the convention established, so it doesn't raise the predicate; a key convention the project wrote itself
  caps the score at 0.60 (rubric, "Selected values from generic carriers"). The contract covers only the record's
  own identifiers. A field that identifies a linked or related object (a source item, a parent record) takes that
  object's identifier, never one of the record's own identifiers, whatever its type label, and the link must be
  confirmed (rubric, "Linked items").
- Value-level rules in rows (date and regex checks, "truncate as needed", fractional seconds): they belong in the
  optional converter notes, not in `value_transformation`.
- Forgetting the paired target fields: an earlier-event variant, or start/end variants. Decide
  each one: a positive row says when a value selects it, a no-match row says what evidence is missing.
- Role and relation fields: a generic agent or link with a condition the record or submitter can satisfy is not
  invented: under "assert" it is an eligible conditional row (rubric, "Generic roles and relations"). Only a role
  or relation that neither the record nor the submitter confirms for this item is invented. Keep such fields
  `external` or `gap` and name the candidate.
- A header value for `subject_type` also types the `sssom:NoTermFound` sentinel. Put the type on rows instead.
- Extension slots, here `base_confidence`, need `extension_definitions` with **CURIE** `property` and `type_hint`.
- YAML turns bare `yes`/`no` into booleans. Quote dropdown answers.
- Real markup with `"@context": "https://schema.org"` expands every key to `http://schema.org/<name>`, even
  for draft BioSchemas terms. Join through the inventory's `markup_iri` column.
- A generic key/value carrier (a shop's free "custom attributes" list) can transport anything, so it stays a
  no-match row even with a written key convention (rubric, "Transport"). Don't map it to every field, because that
  makes gaps look covered. Document the key convention in a no-match row instead.
