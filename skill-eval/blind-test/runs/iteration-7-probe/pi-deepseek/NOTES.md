# Run notes — BioSchemas BioSample 0.2-DRAFT → ENA ERC000053

## What was produced

| File | What it is |
|---|---|
| `sources/manifest.tsv` | sha256 + URL + retrieval date for all 25 pinned sources (`manifest.py check` → OK) |
| `inventory/source_properties.all.tsv` | full source inventory: **60 properties** (7 own BioSample, 53 inherited: Sample 37, BioChemEntity 5, Thing 11) |
| `inventory/source_properties.tsv` | the in-scope copy (the owner's scope is the whole type, so it is identical) |
| `inventory/target_fields.tsv` | target inventory: **42 fields** (10 mandatory, 3 recommended, 29 optional) |
| `mapping/curation.main.tsv` | hand-curated table: 30 positive rows, 43 source no-match rows, 16 target external rows = **89 rows** |
| `mapping/set_config.main.yaml` | set config (inherited weight 0.75, curie map, metadata, extension definitions) |
| `mapping/bioschemas-biosample_to_ena-ERC000053.sssom.tsv` | built SSSOM/TSV, **89 rows, 0 validation errors** |
| `mapping/coverage_report.md` | per-target status; all 10 mandatory fields have a conditional positive row |
| `mapping/worked_example.md` | one realistic JSON-LD record and where each value goes |
| `protocol/use_case.md`, `prior_art.md`, `conventions.md`, `owner_questions.md` | protocol documents |
| `protocol/checklist_answers.yaml` | 81 answers; `fill_checklist.py --check-only` → OK |
| `protocol/protocol.md`, `protocol/GBH2026-mapping-checklist-filled.xlsx` | generated protocol and filled workbook (read back: 81/81 cells match) |
| `review/review_record.md` | review pending, **provisional (0 of 2)** |
| `mapping/versions/0.1.0/` | snapshot: outputs + every input + project documents; rebuilt from the copy and `cmp` byte-identical |

Predicates in the built set: `skos:exactMatch` 9 positive (plus the 43 no-match and 16 external rows, which the
method writes with `skos:exactMatch` and `sssom:NoTermFound`), `skos:narrowMatch` 20, `skos:closeMatch` 1.
Dispositions: 1 direct, 29 conditional, 43 no-match, 16 external. No `gap` and no `lookup`: every value that has
an origin outside the source has a nameable origin, and no main path needs an external service.

## Owner answers used as given (not re-asked)

Strictness **2**; conditional rows **assert**; source scope **all own + inherited**; target scope **ERC000053
only, no second set**; weighting **inherited × 0.75**; reviewers **none named**; converter notes **not wanted**;
sssom-py **not installed** (so `validate_sssom.py` only, as instructed). Licence **not chosen** → the SSSOM
unspecified licence IRI; the checklist says `no` and who decides.

## Calls made on the owner's behalf (all listed for confirmation)

Full questions with background, examples, options and recommendations are in **`protocol/owner_questions.md`**.
Summary:

1. **Ordinary vs original collection event (Q1).** `dateCollected` and `locationOfOrigin` go to the ordinary
   ERC000053 fields by default; the `original_*` row only when the record or submitter shows a zoo/botanic
   garden/culture-collection specimen and the value is its original event. One value never fills both. The two
   readings of "collected"/"originally collected" are the literal default; flagged. (`conventions.md` C1)
2. **ToLID key contract (Q2).** A ToLID is selected from `identifier`/`alternateIdentifier` only by
   `PropertyValue.propertyID=ToLID` or the `id.tol.sanger.ac.uk` namespace; `narrowMatch`, base 0.55 (the
   `propertyID` half is a project convention, so below the 0.60 cap). (`conventions.md` C2)
3. **Generic agent roles (Q3).** `contributor` → `identified_by` and `contactPoint` → `sample_coordinator`, plus
   their affiliations as `joint` rows, only for a Person whose role the record/submitter confirms; base 0.50,
   weighted 0.375. (`conventions.md` C3)
4. **Generic link relations (Q4).** `isRelatedTo`, `isPartOf`, `sameAs` feed `sample_symbiont_of`,
   `sample_same_as`, `sample_derived_from` only when the record/submitter confirms the relation and the linked
   item is a sample with an INSDC accession; `relationship` and `symbiont` stay `external` because their values
   are a relation kind / a Y/N role that no source slot records. (`conventions.md` C4)
5. **Physical-material identifiers (Q5).** `specimen_id`, `gal_sample_id`, `specimen_voucher`, `proxy_voucher`,
   `proxy_biomaterial`, `bio_material`, `culture_or_strain_id` are `external`, with
   `identifier`/`alternateIdentifier` named as candidates; no type label designates them, and routing by shape is
   forbidden. (`conventions.md` C5)
6. **Marine Event start/end (Q6).** `latitude_start`/`longitude_start`/`latitude_end`/`longitude_end` are
   `external` (sampling-event record). A `locationOfOrigin` geometry is not an ordered event track; a single
   point or an area cannot give start/end. I did **not** assert a `GeoShape.line` row.
7. **`depth` (Q7).** `external`; `additionalProperty` is transport and stays a no-match row even with a key
   convention. No positive row.
8. **`studyTitle` (Q8).** An `alternative` fallback for `project_name` after `project.name`, `exactMatch` 0.75.
9. **Provenance/licence/review (Q9).** AI-drafted rows stay `semapv:UnspecifiedMatching` with a TODO creator and
   no author/reviewer ORCID; the review is provisional (0 of 2); no promotion. The licence is the SSSOM
   unspecified IRI because the owner chose none.
10. **`external` vs `gap`.** Every target without a source path has a nameable outside origin (submitter,
    sampling-event record, GAL/ERGA, voucher/material collection, barcoding service), so all are `external`, none
    `gap`. If the owner disagrees with an origin, that field becomes `gap`.
11. **No second set.** The brief bounds the target to the ERC000053 field list. Organism/taxon values
    (`scientificName`, `taxonomicRange`) are recorded as no-match with the comment that they belong to the ENA
    sample object (`SCIENTIFIC_NAME`/`TAXON_ID`), not mapped to a second set.

## Things in the skill that were unclear or missing

- **No explicit guidance for a "the owner answered everything already" run.** The brief supplies the answers to
  all eight pre-mapping questions; the skill says not to re-ask, so I recorded them as the owner's and used the
  skill's defaults only for the licence IRI (because "no licence" is itself an answer).
- **Checklist `C9` dropdown splitting.** The template's list validation splits the "minor changes" route at a
  comma; the skill documents the workaround (answer "If no - minor changes needed -> update protocol" and put the
  second half in the note). I did not need it yet (review deferred), but it is a sharp edge.
- **`manifest.py add` and the filled workbook.** The skill says the workbook (an output) must not go into the
  manifest; that is clear, but there is no place in the manifest for the generated protocol/coverage outputs, so
  they are only recorded in the snapshot. That is consistent with the skill but worth stating.
- **`mapping_tool`/model naming.** The skill asks to name the agents and models; the environment exposes
  `PI_MODEL=blablador/deepseek-v4.1-flash-at-hzdr` and `PI_PROVIDER=bifrost`, which I used. There is no
  "model version" beyond that string.
- **Range conflicts in the source.** The extractor records `range_conflict=true` for `scientificName`,
  `associatedPhenotype`, `alternateIdentifier`, `keywords`, `instrument`, `environmentalSystem`, `sampleType`,
  `sampleProcess`, `isRelatedTo`, `hasPart`, `isPartOf`. The builder appends a range note to the affected rows;
  I did not "fix" the JSON-LD/page disagreement. The extra range `Sample` on `isRelatedTo`/`hasPart`/`isPartOf`
  is what makes the relation rows possible; the page omits it.
- **Identity notes.** Own BioSample properties are declared in the draft namespace
  (`https://discovery.biothings.io/ns/bioschemastypesdrafts/...`) while markup with the schema.org context
  expands to `http://schema.org/...`; the builder writes this into the comments. Inherited `Sample` properties
  have the declared IRI `http://discovery.biothings.io/ns/bioschemastypesdrafts/...` (note: **http**, not https)
  and an https HTML/schema.org IRI; those are recorded, not normalised.
- **The skill's "Transport" rule vs `additionalProperty`.** The rule is clear (no positive row even with a key
  convention), but the target has several fields (`depth`, `tolid`, …) that a provider might carry there. I kept
  the rule and named the candidate in the no-match comment; `depth` and the material identifiers stay external.
- **No prior-art source.** Offline with no supplied crosswalk, the skill says record the status as unknown; there
  is no template finding, so `prior_art.md` says so explicitly.
- **`sources/ena_sample_core_fields.tsv`** is shipped with the skill but the brief bounds the target to
  ERC000053, so it was not used. If a second set is added later, that asset and `xsd_paths.py` are the starting
  point.

## Checks run

- `python3 -I -c "import yaml"` failed for the default interpreter; used `/usr/bin/python3` (PyYAML 6.0.1)
  throughout, as the skill says.
- `manifest.py check sources/manifest.tsv` → manifest OK.
- Inventory counts: 60 source properties (7 own, 53 inherited), 42 target fields (10 mandatory, 3 recommended,
  29 optional) — match the source documents.
- `fill_checklist.py --check-only` → answers OK (81 cells).
- `build_sssom.py mapping/set_config.main.yaml` → 89 rows, only the expected TODO/author/reviewer warnings.
- `validate_sssom.py … --config …` → **0 errors** (3 expected warnings: TODO creator, missing author, missing
  reviewer).
- `coverage_report.py` → all 10 mandatory fields conditional; 16 target fields external.
- Filled workbook read back → 81/81 answer cells match the YAML.
- Snapshot `mapping/versions/0.1.0` copied to `/tmp/rebuild-check`, rebuilt from its own config, `cmp` with the
  snapshot output → **identical**.
- `setup_sssom_py.sh` was **not** run (owner said no; sssom-py is not installed).
- `--promote` was **not** run (no human curator/reviewer).
