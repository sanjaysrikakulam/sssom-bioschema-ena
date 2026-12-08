# Glossary: columns, header keys and terms

This file lists every column and key in the project files: what each one means, and where it comes from.

The **Origin** column uses these values:
- **SSSOM**: a slot of SSSOM 1.0.0, checked against the pinned schema `sources/sssom_schema_v1.0.0.yaml`.
- **Extension**: a project column added to SSSOM as an extension slot (`gbhext:`), declared in
  `extension_definitions`.
- **Project**: used only by this project's scripts. It never appears in an SSSOM file.

## 1. Mapping rows (`mapping/*.sssom.tsv`)

The builder writes these columns. A curator writes only the ones marked *curated*, in `mapping/curation.*.tsv`.
The builder derives the others from the inventories and `set_config`.

| Column | Origin | Set by | Meaning |
|---|---|---|---|
| `subject_id` | SSSOM | curated | The BioSchemas property, as a CURIE (e.g. `bioschemastypesdrafts:sex`), or `sssom:NoTermFound` when an ENA field has no source. |
| `subject_label` | SSSOM | inventory | The property name. |
| `subject_category` | SSSOM | inventory | The group the property comes from on the type page: `BioSample` (own), `Sample`, `BioChemEntity` or `Thing` (inherited). |
| `subject_type` | SSSOM | set_config | The kind of entity. Here it is `rdf property` (an SSSOM `entity_type_enum` value), and empty when the subject is NoTermFound. |
| `predicate_id` | SSSOM | curated | How the meanings relate: `skos:exactMatch`, `closeMatch`, `broadMatch`, `narrowMatch` or `relatedMatch`. No-match rows use `skos:exactMatch` by convention (learnings L3, L9). |
| `object_id` | SSSOM | curated | The ENA field (e.g. `ERC000053:sex`, or `ENASAMPLEXSD:SAMPLE/SAMPLE_NAME/TAXON_ID` in the core set), or `sssom:NoTermFound`. |
| `object_label` | SSSOM | inventory | The ENA attribute tag used in a submission. |
| `object_category` | SSSOM | inventory | The ENA field group (e.g. `Collection event information`). |
| `mapping_justification` | SSSOM | set_config | How the mapping was made. Every row has `semapv:UnspecifiedMatching`, because the rows were drafted by an AI and no person has curated them yet (learnings L12, protocol P8). |
| `confidence` | SSSOM | builder | A score from 0 to 1 that the row is correct. It equals `base_confidence`, × 0.75 for inherited properties. It is empty on no-match rows. |
| `base_confidence` | Extension | curated | The evidence score before weighting, from 0.5 to 1. Rows below 0.5 are not asserted (learnings L7). It is empty on no-match rows. |
| `mapping_cardinality` | SSSOM | builder | `1:1`, `1:n`, `n:1` or `n:n`, counted over positive rows only. `1:0` for a property with no target; `0:1` for a field with no source (learnings L4). |
| `disposition` | Extension | curated | What it takes to use the row (learnings L13). For positive rows: `direct`, `conditional` or `lookup`. For no-match rows: `no-match`, `external` or `gap`. |
| `combination` | Extension | curated | How rows that feed the same field work together (protocol P7): `alone`, `alternative` or `joint`. It is empty on no-match rows. |
| `value_transformation` | Extension | curated | How a value moves: the path, the conversion and the condition. Entries are separated by ` \|\| `. |
| `author_id` | SSSOM | promote | The person who curated the row (ORCID). It stays empty until a human curates the set (P8). |
| `reviewer_id` | SSSOM | promote | The person who reviewed the row (ORCID). It stays empty until then. |
| `comment` | SSSOM | curated + builder | Why the correspondence holds, or the reason for a no-match. The builder appends notes on identity, range and inheritance. |

## 2. Set header (`#` lines at the top of each `.sssom.tsv`)

These are copied from `metadata` in `mapping/set_config.*.yaml`. All of them are SSSOM slots.

| Key | Meaning here |
|---|---|
| `curie_map` | Prefix → IRI expansions for every CURIE in the file. |
| `mapping_set_id` | A unique IRI for the set. It is not registered yet (`w3id.org/gbh2026/…`). |
| `mapping_set_version` | The set version, e.g. `1.3.1`. It matches a frozen snapshot in `mapping/versions/`. |
| `mapping_set_title`, `mapping_set_description` | The name, and a short description of what the set covers and how its rows read. |
| `license` | The licence of the mapping, CC BY 4.0. Declared but not confirmed yet (README). |
| `creator_label` | The creator. Currently a `TODO` (participant name and ORCID). |
| `subject_source`, `subject_source_version` | The BioSchemas type and the version it was taken from. |
| `object_source`, `object_source_version` | The ENA checklist, and when it was retrieved. |
| `mapping_date` | The date the mappings were asserted. |
| `mapping_tool`, `mapping_tool_version` | Who or what made the mappings (agents, models, review rounds), and the skill version. |
| `see_also` | Links to the source and target pages. |
| `extension_definitions` | Declares the four extension slots, each with an IRI and a type. |
| `comment` | Set-level notes, numbered (1)–(11): provenance, weighting, combination, events, identifiers, the no-match note. |

## 3. Inventories (`inventory/*.tsv`)

These are project files that describe each side. The builder reads them; they are not SSSOM.

| Column | Side | Meaning |
|---|---|---|
| `id` | both | The CURIE used in the SSSOM file. |
| `label` | both | The name. For ENA, the submission tag. |
| `category` | both | Source: the group the property comes from (own or inherited). Target: the ENA field group. |
| `inherited` | both | `true`/`false`. On the source side it triggers the × 0.75 weighting. |
| `declared_iri` | source | The IRI declared in the BioSchemas JSON-LD. |
| `html_iri` | source | The IRI linked from the type page. |
| `markup_iri` | source | What real schema.org markup expands the name to. |
| `ranges_jsonld`, `ranges_html` | source | The expected value types, from the JSON-LD and from the page. |
| `range_conflict` | source | Set when the two range lists differ (11 properties). |
| `requirement` | target | `mandatory`, `recommended` or `optional`. |
| `multiplicity` | target | `single` or `multiple` values. |
| `units` | target | Allowed units, joined with `\|`. |
| `regex` | target | The pattern a value must match. |
| `n_values` | target | The number of allowed values in a controlled list. Empty when the field is free text. |
| `description` | both | The definition, as published. |

`inventory/ena_sample_core_fields.tsv` uses the target columns for the ENA sample object fields (TAXON_ID and
others), which are outside the checklist.

## 4. Other project files

| File | Columns or keys | Meaning |
|---|---|---|
| `sources/manifest.tsv` | `file`, `url`, `retrieved`, `sha256`, `licence`, `note` | Pins each source file: where it came from, when, its checksum and its licence. |
| `mapping/set_config.*.yaml` | `inherited_weight` | The weight for inherited properties (0.75). |
| | `require_subject_coverage`, `require_object_coverage` | Every property and every field must have a row. |
| | `justification`, `subject_type` | The row values described in section 1. |
| | `promote` | Settings for `--promote` (author, reviewer, review record). |
| | `metadata` | The header keys in section 2. |

## 5. Terms

| Term | Meaning |
|---|---|
| SSSOM | Simple Standard for Sharing Ontological Mappings. A TSV with a YAML header; version 1.0.0 is pinned. |
| CURIE | A compact IRI, `prefix:local`, expanded with `curie_map`. |
| `sssom:NoTermFound` | Stands in for "no counterpart in the other source" (learnings L3). |
| SKOS match predicates | `exactMatch` (same meaning), `closeMatch` (near enough for most uses), `broadMatch` / `narrowMatch` (the object is broader / narrower), `relatedMatch` (linked but not equivalent, e.g. one part of a structured value). |
| SEMAPV | The vocabulary used for `mapping_justification` values. |
| Positive row | A row with a real subject and a real object. |
| No-match row | A row with `sssom:NoTermFound` on one side. |
| Own / inherited property | Declared on BioSample itself, or taken over from Sample, BioChemEntity or Thing. |
| Conventions P1–P8 | The project rules in `protocol/conventions.md` (P5: events, P6: identifiers, P7: combination, P8: provenance). |
| Promotion | `build_sssom.py --promote`: after a human has curated every row, sets `ManualMappingCuration`, `author_id` and `reviewer_id`. |
| Snapshot | A frozen copy of a version, in `mapping/versions/<v>/`. |
| Learnings L1–L13 | Questions and decisions, recorded in `docs/learnings.md`. |
