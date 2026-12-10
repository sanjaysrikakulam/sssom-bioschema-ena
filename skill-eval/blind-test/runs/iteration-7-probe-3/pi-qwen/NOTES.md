# NOTES — run record: BioSample 0.2-DRAFT → ENA ERC000053 (GBH2026 mapping process)

Run: 2026-12-10, single AI agent (pi coding agent, model `vllm/Qwen/Qwen3.8-27B`), fully offline, working
only inside this folder. The owner's answers came from BRIEF.md (source scope own + inherited; strictness
level 2; conditional rows **assert**; target scope the ERC000053 field list only, no second set for now;
inherited weighting × 0.75; no reviewers named; no converter notes; no sssom-py install).

## What was built

| File | Role |
|---|---|
| `sources/manifest.tsv` | sha256 manifest of all 22 pinned sources (URL, retrieved date, licence) |
| `inventory/source_properties.tsv` | 60 source properties (7 BioSample own, 53 inherited: BioChemEntity 5, Sample 37, Thing 11) |
| `inventory/target_fields.tsv` | 42 ERC000053 fields (10 mandatory, 3 recommended, 29 optional) |
| `mapping/curation.main.tsv` | the curation table: **90 rows = 28 positive + 46 no-match (source) + 16 external (target)** |
| `mapping/biosample-0.2-draft_to_erc000053.sssom.tsv` | built SSSOM 1.0 set v0.1.0 |
| `mapping/set_config.main.yaml` | set config (curie map, metadata, `inherited_weight: 0.75`, extension slots) |
| `mapping/prefixes.biosample.yaml` | prefixes for the source inventory (both draft-namespace forms) |
| `mapping/coverage_report.md` | status of every target field; links the worked example |
| `mapping/worked_example.md` | one realistic record → each of the 42 fields |
| `mapping/versions/0.1.0/` | immutable snapshot (outputs + every input + cited project docs); rebuild from its own config is byte-identical (`cmp` checked) |
| `protocol/use_case.md`, `protocol/prior_art.md`, `protocol/conventions.md`, `protocol/owner_questions.md` | protocol (decisions, conventions, decisions-to-confirm) |
| `protocol/checklist_answers.yaml` | GBH2026 checklist answers (passes `fill_checklist.py --check-only`) |
| `protocol/GBH2026-mapping-checklist-filled.xlsx`, `protocol/protocol.md` | the filled workbook and its Markdown rendering |
| `review/review_record.md` | review record: **provisional (0 of 2)**, no AI check performed either |

Validator: `validate_sssom.py … --config …` → **0 errors**, 3 expected warnings (TODO creator placeholder;
RDA FAIR minimum-metadata author/reviewer missing until a human signs). sssom-py was **not** installed (owner's
answer), so it was not run.

Positive rows per predicate: `skos:exactMatch` 5, `skos:closeMatch` 2, `skos:narrowMatch` 21.
Dispositions: 26 conditional, 1 direct, 1 lookup.
Every mandatory/recommended target field has a positive row (status **conditional**, except
`geographic_location_country_andor_sea` which is **lookup** — INSDC list check): organism part, lifestage,
project name, collected_by, collection date, geographic location latitude/longitude/region-and-locality,
habitat, sex, geographic location country-and-or-sea, collecting institution, specimen_voucher (recommended).
The 16 `external` fields — the 4 marine-event coordinates (latitude/longitude start & end), `relationship`,
`sample_symbiont_of`, `symbiont`, `sample_same_as`, `elevation`, `barcoding_center`, `gal`, `proxy_voucher`,
`proxy_biomaterial`, `bio_material`, `culture_or_strain_id`, `depth` — are each named with their expected
origin (submitter / linked object / controlled list) in the no-match rows and the coverage report.

## Every call I made on the owner's behalf

These are all recorded per the skill ("take the default and record it as your call, never as theirs") and are
expanded in `protocol/owner_questions.md` (background, example, options, recommendation):

1. **Licence** — not chosen (owner not available): the set carries the SSSOM placeholder
   `https://w3id.org/sssom/license/unspecified`; Pre-mapping C9 = "no" with a note. *Default per skill.*
2. **mapping_set_id** — provisional, unregistered placeholder (no project repository id exists in this run).
   *My call; flagged in set comment (7).*
3. **Conditional rows: assert** (owner's answer) — I therefore **wrote the project conventions** the selector
   rows need (`protocol/conventions.md` C1–C6), all capped at base_confidence 0.60:
   - **C1** coordinator/identifier roles from `maintainer` (the responsible agent) with per-record
     confirmation → 4 rows (sample_coordinator, sample_coordinator_affiliation, identified_by,
     identifier_affiliation). `submitter`/`contributor` rejected (different roles, no checklist field).
   - **C2** `organism_part` takes an organ/tissue value from `anatomicalStructure`, and — **designer's call** —
     the organism's full scientific name from `scientificName` when the biomaterial derives from the whole
     organism (the field's "part of organism's anatomy" read literally); precedence: organ/tissue first.
   - **C3** `lifestage` list conversion (23 controlled values).
   - **C4** derivation relation for `sample_derived_from` from `isPartOf` (its definition names "a
     supersample of this sample") and `isRelatedTo` (any relation), each under a record/submitter
     confirmation; the value is the *parent's* INSDC accession (linked-item rule), never this record's own.
   - **C5** key contract for the generic carrier `schema:identifier`: `propertyID` values `specimen_id`,
     `tolid`, `gal_sample_id`, `specimen_voucher` (or record/submitter-confirmed) route to the four typed
     identifier fields; the contract covers only the record's own identifiers — linked-object fields
     (`sample_symbiont_of`, `sample_derived_from`, `proxy_*`, `bio_material`, `culture_or_strain_id`) never
     take values from it.
   - **C6** event routing for the two ordinary/earlier-event pairs (`dateCollected`, `locationOfOrigin`):
     default to the ordinary fields; to the `original_*` fields **instead, never both**, only on a confirmed
     stock origin (zoo/botanic garden/culture collection).
4. **`environmentalSystem → habitat` as `exactMatch`** (0.85): both definitions are free-text habitat
   descriptions that steer to EnvO; at level 2 the target's wider wording ("location of the sample material")
   is a wording difference, not a scope difference. *My reading, flagged for review.*
5. **`elevation` left `external`**: `GeoCoordinates.elevation` exists in the pinned schema.org definition, but
   none of the source properties *names* an elevation of the sampling site; adding the component row would
   overclaim (D10 in owner_questions.md).
6. **`collected_by` ← `collector` as `exactMatch`** (object → its name, level 2), **`collecting_institution` ←
   `collector` as `narrowMatch` 0.55** (the institution qualifier is supplied by the condition; lower because
   a Person collector needs an affiliation the value does not carry).
7. **`sex` and `collectionMethod` and `environmentalSystem` as `exactMatch`** at level 2 with
   "Level 2 exactMatch:" comments (representation-only conversions; `collectionMethod` is the only **direct**
   row because no value can fail to be text).
8. **`studyTitle`** no-match (project_name fed by `project` only); the open question is named in the row (D6).
9. **`itemLocation`** no-match (current location ≠ sampling origin; the C6 fields are for the collection
   origin), **`locationCreated`** no-match (processing/creation site).
10. **One date never feeds both fields** of the C6 pairs; a value shown to belong to another event with no
    eligible row goes to the submitter (the `conditional` disposition encodes this).
11. **Review state**: recorded as pending **provisional (0 of 2)**; no AI check was performed either; no
    promotion; all Review/Hosting/Maintenance checklist cells `deferred` with notes naming the owner as
    decision-maker.
12. **Manifest licences**: resolved where the pinned file states it (bioSchemas page CC BY-SA 4.0; both XSDs
    Apache-2.0); the other 19 files carry a note "licence not stated in the pinned file; owner to confirm"
    rather than an invented licence.
13. **Target scope bounded to ERC000053** (owner's answer) — the ENA sample-object fields (TAXON_ID,
    SCIENTIFIC_NAME, TITLE, alias — `assets/ena_sample_core_fields.tsv`) are **not** mapped (no second set);
    the no-match comments say where those values go.
14. **Converter notes**: not written (owner's answer) — so multiple-values/conflict/format/regex handling is
    deliberately absent from the mapping; a converter must do its own.

## Anything in the skill that was unclear or missing

- **"Record each with `manifest.py add` … the licence stays TODO until checked"** — with no downloads allowed,
  "checking" a licence means reading the pinned file itself; three files state theirs, the rest cannot be
  confirmed offline. The skill does not say what a "check" is when the file is the only evidence; I recorded
  what the file states and left the rest as a note (see D above, #12).
- **The checklist template's notes column has no header label.** `fill_checklist.py --dump` shows Pre-mapping
  (and the other sheets) with C = "select", E = "expected values", F = "explanation/ notes", while
  `assets/checklist_cells.yaml` writes notes into column **D** — a column whose header cell is empty in the
  template. The cells file is authoritative (the checker and the read-back both pass on D), so the notes live
  in D; a reader of the workbook who looks for them under the F column label will not find them. A one-cell
  header fix in the template (label D "notes") would remove the confusion.
- **`extract_bioschemas_type.py` group detection**: the pinned BioSample page marks "Properties from X" group
  headers as `td` cells with a single link; the script handles that, but it silently depends on the group link
  text being "Type VERSION" (it strips `\s+\d.*$`). A page whose group link text does not end in a version
  number would get a group name that includes the whole link text. Not hit in this run, but worth knowing.
- **The skill's suggested `prefixes.template.yaml`** uses `bioschemastypesdraftshttp:` (no dash) for the http
  namespace, while the extractor produced `bioschemastypesdrafts-http:`; I used the extractor's form
  consistently in the inventory, curation and set config. (The template's prefix is just a suggestion; the
  inventory's IDs are what must match.)
- **`coverage_report.py` mandatory/recommended table**: for the main set it lists mandatory + recommended
  fields in the table; the 29 optional fields are summarized as one count line ("Optional fields (29): …")
  rather than listed row by row. The per-field status of the optional fields must be read from the SSSOM file
  itself or the worked example. That matches the script's design (the full per-field table is what a second,
  core set would get), but it is less convenient than a 42-row table; noted here so the owner can request a
  fuller report if wanted.
- **`compare_sets.py`/`diff_sssom.py`** are only relevant once a second version exists (review route minor);
  nothing here was ambiguous, they were simply not needed.
- **The skill says the pre-mapping question set includes "Converter notes"** — BRIEF.md answered "not wanted",
  so there is no `mapping/test_records.tsv`; that is a consistent state, but the worked example then doubles
  as the only record-level illustration.

## Before you report done — checklist state

- [x] Rebuild from the latest snapshot in a temp dir: byte-identical (`cmp`) — `mapping/versions/0.1.0`
- [x] Each in-scope set validated, exit 0 (0 errors, 3 expected warnings)
- [x] Manifest checked (`manifest.py check` OK)
- [x] Workbook regenerated and read back (every answer cell matches)
- [x] Decisions to confirm: `protocol/owner_questions.md` (12 questions, each with background/example/options/recommendation)
- [x] Review status: **provisional (0 of 2)** — `review/review_record.md`; no promotion possible until two
      independent human reviews exist
- [x] sssom-py: not installed (owner's answer) — validation rests on `validate_sssom.py` only, said so above
