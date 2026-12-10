# Run notes

## What was produced

| File | What it is |
|---|---|
| `inventory/source_properties.tsv` | 60 BioSample 0.2-DRAFT properties (7 own, 5 BioChemEntity, 37 Sample, 11 Thing), extracted from the type page + JSON-LD |
| `inventory/target_fields.tsv` | 42 ERC000053 fields (10 mandatory, 3 recommended, 29 optional), extracted from the checklist XML |
| `mapping/curation.main.tsv` | 91 curated rows: 24 positive (23 distinct target fields) + 48 source no-match + 19 target no-match |
| `mapping/make_curation.py` | Reproducible generator for the curation TSV (edit this, not the TSV) |
| `mapping/set_config.main.yaml` | Set config; `inherited_weight: 0.75` |
| `mapping/bioschemas-biosample_to_ena-ERC000053.sssom.tsv` | Built SSSOM 1.0 set, version 0.1.0, 91 rows |
| `mapping/coverage_report.md` | Per-field status and the mandatory/recommended table |
| `mapping/worked_example.md` | One realistic record and where each value lands |
| `protocol/checklist_answers.yaml` | GBH2026 checklist answers (protocol version 1.0.0) |
| `protocol/protocol.md` | Rendered checklist protocol |
| `protocol/GBH2026-mapping-checklist-filled.xlsx` | Filled workbook |
| `protocol/use_case.md`, `protocol/prior_art.md`, `protocol/conventions.md`, `protocol/owner_questions.md` | Protocol, prior-art status, project conventions, decisions to confirm |
| `review/review_record.md` | Pending review record (0 of 2) |
| `sources/manifest.tsv` | 23 pinned source files with URL, retrieval date and sha256 (licences still `TODO` because none was supplied) |

## Validation

```
python3 -I .claude/skills/sssom-crosswalk-mapping/scripts/build_sssom.py mapping/set_config.main.yaml
  -> built ... (91 rows)
python3 -I .../validate_sssom.py mapping/bioschemas-biosample_to_ena-ERC000053.sssom.tsv \
  --config mapping/set_config.main.yaml
  -> 91 rows; conformance errors 0; total errors 0; warnings 4
```

Warnings are expected: `creator_label` is a TODO; the header comment mentions TODO; RDA T-Rec 2.1 `author` and
`reviewer` are missing because no person has signed. The reference validator `sssom-py` was **not** run: the owner
said not to install it, and neither `.venv/bin/sssom` nor `sssom` exists.

## Positive rows per predicate

- `skos:exactMatch`: 8
- `skos:closeMatch`: 1
- `skos:narrowMatch`: 15
- `skos:broadMatch`: 0
- `skos:relatedMatch`: 0
- Source no-match: 48; target no-match: 19 (all `external`, no `gap`).

## Mandatory ERC000053 fields

All 10 mandatory fields have a positive row:

| Field | Status | Main source |
|---|---|---|
| `organism_part` | conditional | `anatomicalStructure` |
| `lifestage` | conditional | `developmentalStage` (close) |
| `project_name` | direct | `studyTitle` (first), `project.name` (alternative) |
| `collected_by` | conditional | `collector` |
| `collection_date` | direct | `dateCollected` |
| `geographic_location_region_and_locality` | conditional | `locationOfOrigin` |
| `habitat` | conditional | `environmentalSystem` |
| `sex` | conditional | `sex` |
| `geographic_location_country_andor_sea` | conditional | `locationOfOrigin.address.addressCountry` |
| `collecting_institution` | conditional | `collector.affiliation` / organization collector |

Recommended fields: `geographic_location_latitude` and `geographic_location_longitude` positive (conditional,
joint); `specimen_voucher` external. All other fields are optional and mostly external.

## Calls made on the owner's behalf

The full list with background, options and recommendations is in `protocol/owner_questions.md` section B. In
short:

1. **Prior art**: `unknown`, not `no`; no search was possible offline and no crosswalk was supplied.
2. **Event routing**: `locationOfOrigin` / `dateCollected` feed the ordinary collection fields by default; they
   feed `original_*` only when a zoo/botanic-garden/culture-collection origin is documented. One value never fills
   both. Convention C1.
3. **Collector**: `collected_by` takes the collector's name; `collecting_institution` takes a Person's
   `affiliation.name` or an Organization collector's `name`. Convention C2.
4. **Generic relations**: under "assert", `isRelatedTo` feeds `sample_same_as`, `sample_derived_from`,
   `sample_symbiont_of` and `relationship` as conditional `narrowMatch` rows; identifiers come from the linked
   item, never the record. Convention C3.
5. **ToLID**: a `schema:identifier` `PropertyValue` with `propertyID` `ToLID`, issuer
   `id.tol.sanger.ac.uk`, identifies this sample's ToLID; base 0.50 because the key contract is project-written.
   Convention C4. `alternateIdentifier` is not part of the contract.
6. **Identifier fields not covered**: `specimen_id`, `gal_sample_id`, `proxy_voucher`, `proxy_biomaterial`,
   `bio_material`, `specimen_voucher`, `culture_or_strain_id` stay external; the sample record's own identifier
   is not the physical material's identifier. Convention C6.
7. **Start/end coordinates**: external; BioSample has one point/place, not an ordered path. No start/end rows.
8. **Project name precedence**: `studyTitle` first, `project.name` as an alternative.
9. **No second set**: the ENA sample-object fields (`TAXON_ID`, `SCIENTIFIC_NAME`, `TITLE`, `alias`,
   `DESCRIPTION`) are out of scope by the owner's answer; the source no-match comments say where those values
   live.
10. **Provenance/licence**: AI-drafted, `semapv:UnspecifiedMatching`; no invented people/ORCIDs; provisional
    unregistered `mapping_set_id`; licence `https://w3id.org/sssom/license/unspecified`.
11. **Checklist answers**: where no person/date exists, `TODO` or `deferred` with a note; Review/Hosting/
    Maintenance deferred because no review or publication has happened.

## Curator calls that a reviewer may want to revisit

- `collectionMethod → sample_collection_method` is `exactMatch` at level 2. The source says "conditions and
  methods of acquisition"; the target says "method employed". The comment names the difference; a reviewer could
  prefer `narrowMatch` if "conditions" is treated as added scope. Base 0.80, confidence 0.60 after the inherited
  weighting.
- `project → project_name` is `narrowMatch` (not exact) because the source `ResearchProject` is not explicitly the
  sequencing project. Base 0.70.
- `isRelatedTo` rows are the most speculative positive rows; they are low-confidence (base 0.55, 0.50) and each
  condition requires a per-record confirmation. If the owner's records do not annotate relation kinds, these
  should become `external`.
- The ToLID row relies on a project-written `PropertyValue.propertyID` convention. It is capped at 0.50 and
  listed as a designer's call; if the convention is not real, the row should be dropped and `tolid` left
  external.
- `collecting_institution` from a Person's affiliation assumes the affiliation is the institution to which the
  collector belongs; a missing affiliation leaves the field to the submitter.
- `geographic_location_region_and_locality` from a Place is `exactMatch` (whole Place written as text). A
  reviewer could treat the region/locality composition as a component (`narrowMatch`); the value is still the
  place, so exact is defensible at level 2.
- `geographic_location_country_andor_sea` uses `locationOfOrigin.address.addressCountry`; a Text location is not
  parsed for a country. Country-name normalization to the 294-value INSDC list is value handling, not part of the
  mapping.

## Anything unclear or missing in the skill

1. **`process.md` says "copy the structure from `references/checklist_questions.md` into
   `protocol/checklist_answers.yaml`".** `checklist_questions.md` is a prose/table summary, not a row-by-row
   mapping to workbook cells. The actual cells and dropdown spellings had to be read from
   `fill_checklist.py --dump`. This worked, but the reference is not sufficient on its own.
2. **Top-sheet note keying.** The notes are keyed by answer cell, but the Top sheet has five answer cells per row
   and one notes cell. `fill_checklist.py` joins several notes into `B2: … | C2: …`. This is documented in
   `references/checklist_questions.md`, but the phase/row semantics (e.g. D4 is "Institution", not "review date")
   are easy to mis-key; I initially put a date note in D4 and corrected it.
3. **No `gap` vs `external` rule for fields with a named system.** The rubric says `external` when the origin is
   known; I used `external` for every target field whose value comes from the submitter, the sampling-event
   record, the GAL/collection database, etc. The skill does not say whether "submitter" alone is a sufficiently
   named origin; I treated it as one, because the checklist is a submission form and the submitter is the
   expected origin.
4. **No explicit rule for a target field that is mandatory but has no source.** The skill says don't hide gaps,
   but a mandatory field with only an `external` row is still a mandatory field without a source. I recorded the
   external origin and reported it in the coverage report; a reviewer may want a stronger warning.
5. **`sssom-py` pre-mapping check.** The skill's default is to install it if neither `.venv/bin/sssom` nor
   `sssom` runs, but the owner said not to. The run used `validate_sssom.py` only, as the owner allowed.
6. **The `comment` header contains the word TODO** (because it says `creator_label` is a TODO), which triggers an
   extra `todo_placeholder` warning. The warning is harmless, but a cleaner header would avoid the word.
7. **`snapshot.py` does not rebuild or compare**, by design. I did the rebuild-and-`cmp` check manually (see
   below). The skill says to do this; it is easy to forget because the snapshot command succeeds without it.
8. **The skill's "target scope" default** is to build a second set for the rest of the submission object unless
   the task bounds the target. The brief bounds it to ERC000053, so no second set was built; the no-match
   comments name the ENA sample-object fields as the outside location.
9. **`mapping_set_id` and licence** are placeholders by design; both validators accept the unspecified licence,
   but only `validate_sssom.py` would catch a missing one. sssom-py was not available to confirm.
10. **No converter notes** were written, as the owner did not want them. The `value_transformation` column
    therefore contains paths and conditions only; value handling (multiple collectors, comma-separated sample
    accessions, country-name normalization, date truncation) is explicitly out of scope and should not be read
    into the mapping.

## Snapshot and reproducibility

Snapshot: `mapping/versions/0.1.0/`. The snapshot copies the config, curation, both inventories, the SSSOM schema,
the built set, the coverage report, the worked example, the checklist answers, the protocol documents, the review
record and the filled workbook. The rebuild check is recorded in the run output: copy the snapshot to a temp
directory, run `build_sssom.py` on its own config, and `cmp` the result with the snapshot's SSSOM file.
