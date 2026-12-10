# Glossary: columns, header keys and terms

A dictionary for anyone reading the mapping files: every column and key, what it means, where it comes from and a
short example. All examples are real values from the files (main set, version 1.7.0).

Codes in this file: **P1–P12** are the project's protocol rules (short summary in
[approach.md](approach.md#the-protocol-in-short), full text of P5–P12 in [protocol/conventions.md](../protocol/conventions.md));
**L1, L2, …** are entries in [learnings.md](learnings.md); **level 2** is the strictness level (see "Strictness
level" under [Terms](#5-terms)).

**Origin** says where a column comes from:
- **SSSOM**: a slot of SSSOM 1.0.0, checked against the pinned schema `sources/sssom_schema_v1.0.0.yaml`.
- **Extension**: a column this project adds to SSSOM as an extension slot (`gbhext:`). It is declared in the
  header, so SSSOM tools accept it.
- **Project**: used only by this project's scripts. It never appears in an SSSOM file.

**Set by** says who fills the column in:
- **curator**: written by hand in `mapping/curation.*.tsv`;
- **inventory**: copied from `inventory/*.tsv`;
- **config**: taken from `mapping/set_config.*.yaml`;
- **builder**: computed by `build_sssom.py`;
- **promote**: filled only by `build_sssom.py --promote`.

## 0. One row, read in full

The `sex` row, read as a sentence:

> The BioSchemas property **sex** (`subject_id`) is an **exact match** (`predicate_id`) to the ENA field **sex**
> (`object_id`): the same concept, at strictness level 2. Use it **with a conversion** (`disposition` = `conditional`): if the record gives a PATO link,
> write its label, for example "female" (`value_transformation`). It is the **only row** that fills that field
> (`combination` = `alone`), and we are **0.85 sure** it is right (`confidence`).

## 1. Mapping rows (`mapping/*.sssom.tsv`)

| Column | Origin · set by | Meaning | Example |
|---|---|---|---|
| `subject_id` | SSSOM · curator | The BioSchemas property the row starts from. `sssom:NoTermFound` when an ENA field has no source. | `bioschemastypesdrafts:sex` |
| `subject_label` | SSSOM · inventory | The property's name. | `sex` |
| `subject_category` | SSSOM · inventory | Where the property comes from: BioSample itself, or a parent type it inherits from. | `BioSample` (own); `Sample` for `studyID` (inherited) |
| `subject_type` | SSSOM · config | What kind of thing the subject is. Empty when the subject is NoTermFound. | `rdf property` |
| `predicate_id` | SSSOM · curator | How close the two meanings are (see SKOS in section 5). | `skos:exactMatch` (sex); `skos:closeMatch` (developmentalStage → lifestage); `skos:relatedMatch` (studyID → project name) |
| `object_id` | SSSOM · curator | The ENA field the row ends at. `sssom:NoTermFound` when the property has no ENA field. | `ERC000053:sex`; `sssom:NoTermFound` for `scientificName` |
| `object_label` | SSSOM · inventory | The field name as written in an ENA submission. | `sex`; `project name` |
| `object_category` | SSSOM · inventory | The ENA section the field belongs to. | `Organism characteristics` |
| `mapping_justification` | SSSOM · config | How the mapping was made. Always "unspecified" here, because no person has checked and curated every row yet (learnings L12). | `semapv:UnspecifiedMatching` |
| `confidence` | SSSOM · builder | How sure we are, from 0 to 1. It is `base_confidence`, times 0.75 for inherited properties. Empty on no-match rows. | sex: `0.85`; studyID: 0.6 × 0.75 = `0.45` |
| `base_confidence` | Extension · curator | How sure we are from the evidence alone, before the inheritance weight. Must be 0.5–1 (L7). | studyID: `0.6` |
| `mapping_cardinality` | SSSOM · builder | Counts partners on each side. The left number is how many properties feed this field; the right number is how many fields this property feeds (`n` = more than one). `1:0` = the property has no field; `0:1` = the field has no property (L4). | sex → sex: `1:1`; studyID → project name: `n:1` (project name has several sources); scientificName: `1:0` |
| `disposition` | Extension · curator | What you must do to use the row (L13). | sex: `conditional` (convert first); studyID: `lookup` (ask the ENA portal); depth: `external` (the submitter must supply it) |
| `combination` | Extension · curator | How rows that feed the same ENA field work together (P7). Empty on no-match rows. | sex: `alone`; studyID: `alternative` (used only when `project` is missing) |
| `value_transformation` | Extension · curator | From 1.7.0 a few words: the source path, the conversion, the one condition that selects the field, and a pointer to [converter-notes.md](converter-notes.md) (value handling). Up to 1.6.5 it also held the value handling. | sex: "Text -> as is when unambiguous; DefinedTerm -> name; URL -> term label" |
| `author_id` | SSSOM · promote | The person who curated the row (ORCID). Empty until a human has curated the set (P8). | *(empty)*; later e.g. `orcid:0000-…` |
| `reviewer_id` | SSSOM · promote | The person who reviewed the row (ORCID). Empty until then. | *(empty)* |
| `comment` | SSSOM · curator + builder | Why the match holds, or why there is none. The builder adds identity, range and inheritance notes. | sex: "Level 2 exactMatch (protocol P9): same concept, the sex of the organism the sample was obtained from. …" |

## 2. Set header (`#` lines at the top of each `.sssom.tsv`)

These describe the whole file. All of them are SSSOM slots; they are copied from `metadata` in the set config.

| Key | Meaning | Example |
|---|---|---|
| `curie_map` | Expands the short prefixes into full IRIs. | `ERC000053: https://www.ebi.ac.uk/ena/browser/view/ERC000053#` |
| `mapping_set_id` | A unique IRI for this mapping set. Not registered yet. | `https://w3id.org/gbh2026/mappings/bioschemas-biosample-to-ena-erc000053` |
| `mapping_set_version` | The set's version. It matches a frozen copy in `mapping/versions/`. | `1.6.4` |
| `mapping_set_title` | The set's name. | "BioSchemas BioSample (0.2-DRAFT) to ENA Tree of Life sample checklist (ERC000053)" |
| `mapping_set_description` | What the set covers and how its rows read. | "Rows read 'BioSchemas property (subject) → ENA checklist field (object)' …" |
| `license` | The licence of the mapping, confirmed by the participant (2026-12-10). | `https://creativecommons.org/licenses/by/4.0/` |
| `creator_label` | Who made the set. Still a placeholder. | `TODO: GBH2026 participant (add name and creator_id ORCID)` |
| `subject_source`, `subject_source_version` | The source schema, and which version of it. | `bioschemastype:BioSample/0.2-DRAFT` |
| `object_source`, `object_source_version` | The target checklist, and when it was retrieved. | `enabrowser:ERC000053`, "retrieved 2026-12-08 …" |
| `mapping_date` | The date the mappings were made. | `2026-12-08` |
| `mapping_tool`, `mapping_tool_version` | What made the mappings, and the skill version. | "LLM-assisted curation (Claude Code, model claude-opus-5-5); adversarial review rounds by Codex CLI …", `0.1.0` |
| `see_also` | Links to the two sources. | `https://bioschemas.org/types/BioSample/0.2-DRAFT` |
| `extension_definitions` | Declares the four extension columns, so SSSOM tools accept them. | `slot_name: disposition`, `property: gbhext:disposition`, `type_hint: xsd:string` |
| `comment` | Set-level notes, numbered (1)–(15). | (12): "Strictness level 2 (protocol 1.4, P9, with the single-value rule of 1.4.1-1.4.2; chosen by the use-case owner) …" |

## 3. Inventories (`inventory/*.tsv`, Project)

An inventory lists every property or field on one side. The builder reads them; they are not SSSOM.

| Column | Side | Meaning | Example |
|---|---|---|---|
| `id` | both | The identifier used in the SSSOM file. | `bioschemastypesdrafts:sex`; `ERC000053:sex` |
| `label` | both | The name. For ENA, the name used in a submission. | `sex`; `Latitude Start` |
| `category` | both | Source: where the property comes from. Target: the ENA section. | `BioSample`; `Organism characteristics` |
| `inherited` | both | Whether the property comes from a parent type. If `true`, the row's confidence is multiplied by 0.75. | sex: `false`; studyID: `true` |
| `declared_iri` | source | The full identifier given in the BioSchemas JSON-LD. | `https://discovery.biothings.io/ns/bioschemastypesdrafts/sex` |
| `html_iri` | source | The identifier the type page links to. Often empty. | keywords: `https://schema.org/keywords` |
| `markup_iri` | source | What the name becomes in real schema.org markup. | `http://schema.org/sex` |
| `ranges_jsonld`, `ranges_html` | source | The value types allowed, according to the JSON-LD and the page. | sex: `Text\|URL\|DefinedTerm` |
| `range_conflict` | source | `true` when the two lists of value types differ (11 properties). | scientificName: `true` (the page also lists `TaxonName`) |
| `requirement` | target | Whether ENA requires the field. | sex: `mandatory`; Latitude Start: `optional` |
| `multiplicity` | target | Whether the field takes one value or several. | sex: `single`; project name: `multiple` |
| `units` | target | The allowed units. | Latitude Start: `DD` (decimal degrees) |
| `regex` | target | The pattern a value must match. | Latitude Start: `[+-]?[0-9]+.?[0-9]*` |
| `n_values` | target | How many allowed values a pick-list field has. Empty for free text. | lifestage: `23` |
| `description` | both | The published definition. | ENA sex: "sex of the organism from which the sample was obtained" |

`inventory/ena_sample_core_fields.tsv` uses the target columns for the fields of the ENA sample object, which
sit outside the checklist. Example: `ENASAMPLEXSD:SAMPLE/SAMPLE_NAME/TAXON_ID`, `mandatory`.

## 4. Other project files (Project)

| File · column or key | Meaning | Example |
|---|---|---|
| `sources/manifest.tsv` · `file`, `url`, `retrieved` | Which source file, where it came from and when. | `bioschemas_BioSample_type_v0.2-DRAFT.html`, `https://bioschemas.org/types/BioSample/0.2-DRAFT`, `2026-12-08` |
| `sources/manifest.tsv` · `sha256` | A checksum, so anyone can check the file is unchanged. | `62c8f1f1…` |
| `sources/manifest.tsv` · `licence`, `note` | The source's licence, and why we use the file. | `CC-BY-SA 4.0 (bioschemas.org site footer)` |
| `set_config` · `inherited_weight` | The multiplier for inherited properties. | `0.75` |
| `set_config` · `require_subject_coverage`, `require_object_coverage` | Require a row for every property and every field, so none is forgotten. | `true` |
| `set_config` · `justification`, `subject_type` | The values written into those row columns. | `semapv:UnspecifiedMatching`, `rdf property` |
| `set_config` · `promote` | Who curated and who reviewed, used only by `--promote`. | *(empty until a human curates)* |
| `set_config` · `metadata` | The header keys in section 2. | `mapping_set_version: 1.7.0` |

## 5. Terms

| Term | Meaning | Example |
|---|---|---|
| SSSOM | A standard way to share mappings: a TSV table with a YAML header. Version 1.0.0 is pinned. | `mapping/*.sssom.tsv` |
| CURIE | A short identifier, `prefix:name`. The prefix expands through `curie_map`. | `ERC000053:sex` → `https://www.ebi.ac.uk/ena/browser/view/ERC000053#sex` |
| `sssom:NoTermFound` | A placeholder that means "nothing matches on the other side" (L3). | `scientificName → sssom:NoTermFound` |
| `skos:exactMatch` | The same concept. At level 2 the values may differ in form; the comment then says "Level 2 exactMatch" and names the difference. No-match rows also use it, by convention (L3). | sex → sex; `scientificName → NoTermFound` |
| `skos:closeMatch` | Value sets of the same kind that only overlap, so converting values can lose meaning. | developmentalStage → lifestage (free text → one of 23 values) |
| `skos:broadMatch` / `skos:narrowMatch` | The ENA field is broader / narrower than the property. Narrower includes a part or kind of the value (a component, a typed identifier) and a field that adds meaning (an earlier event, a start or end). | anatomicalStructure → organism part: `broadMatch`; locationOfOrigin → geographic location (latitude): `narrowMatch` |
| `skos:relatedMatch` | A different value, reached through a lookup or a confirmed alias. | studyID → project name (look the accession up at ENA) |
| SEMAPV | The vocabulary of values for `mapping_justification`. | `semapv:UnspecifiedMatching` |
| Positive row | A row with a real property and a real field. | sex → sex |
| No-match row | A row with `sssom:NoTermFound` on one side. | depth: `external` |
| Own / inherited property | Defined on BioSample itself, or taken over from Sample, BioChemEntity or Thing. | sex (own); studyID (from Sample) |
| Conventions P1–P12 | The project's rules: all summarised in `docs/approach.md`, P5–P12 written out in `protocol/conventions.md`. | P7: how rows for one field combine |
| Promotion | After a person has checked every row, `--promote` sets `ManualMappingCuration`, `author_id` and `reviewer_id`. | Not done yet |
| Snapshot | A frozen copy of one version. | `mapping/versions/1.6.4/` |
| Event routing | Which field a date, place or habitat feeds (P5): this sample's collection → the ordinary field; a documented earlier collection of the same specimen, held ex situ (zoo, garden, culture collection) → only `original_*`; another event → no collection field (L27). How a converter sorts several values (default, review, the submitter): [converter-notes.md, "Events and several values"](converter-notes.md#events-and-several-values). | The botanic-garden plant in `mapping/worked_example.md` |
| Strictness level | How strict the predicates are, chosen by the use-case owner: 1 (name + definition), 2 (+ value types), 3 (+ event, purpose, units, patterns). P9. | This set: level 2 |
| Version comparison | Old and new versions of a set side by side, with a report of every changed row (`compare_sets.py`). | `mapping/comparison/1.6.3_vs_1.6.4/` |
| Learnings L1, L2, … | Recorded questions and decisions, numbered in order. | `docs/learnings.md` L16: strictness levels |
