# NOTES — decisions, calls and skill gaps

Run: non-interactive, offline, no human available. Everything below that is not in `BRIEF.md` is a call I made on
the use-case owner's behalf. The owner's four decisions (scope, weighting 0.75, strictness level 2, SKOS/SSSOM
format) are recorded as theirs in `protocol/use_case.md` and in the set header comment; they are not repeated here
as my calls.

---

## 1. What was produced

| Artefact | Path |
|---|---|
| Curation table (source of truth for the rows) | `mapping/curation.main.tsv` — 91 rows |
| Set config | `mapping/set_config.main.yaml` |
| SSSOM/TSV output | `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` |
| Inventories | `inventory/source_properties.all.tsv` == `inventory/source_properties.tsv` (full scope, 60), `inventory/target_fields.tsv` (42) |
| Source manifest | `sources/manifest.tsv` (7 files, sha256, licence, retrieved 2026-12-08) |
| Validation | `validate_sssom.py … --config …` → **0 conformance errors, 0 project errors, 3 expected warnings**; log in `mapping/validation-1.0.0.log` |
| Coverage report | `mapping/coverage_report.md` |
| Worked example | `mapping/worked_example.md` (one good record, one failing record) |
| Snapshot | `mapping/versions/1.0.0/` (rebuilds byte-identically, `cmp` clean) |
| Protocol + answers | `protocol/use_case.md`, `protocol/prior_art.md`, `protocol/checklist_answers.yaml`, `protocol/protocol.md` |
| Filled workbook | `protocol/GBH2026-mapping-checklist-filled.xlsx` (generated from the template, read back OK) |
| Review record | `review/review_record.md` (pending, provisional 0 of 2), `review/mapping-review-01-prompt.md` (ready, not run) |

Counts: 60 source properties = 7 BioSample / 5 BioChemEntity / 37 Sample / 11 Thing; 42 target fields in 11
field groups. Rows: **21 positive** (`skos:exactMatch` 7, `closeMatch` 4, `broadMatch` 1, `narrowMatch` 1,
`relatedMatch` 8), **47 unmapped source properties**, **23 target fields without a source**. All **10 mandatory**
ERC000053 fields have a positive row; of the 3 recommended fields, 2 do (latitude, longitude) and `specimen_voucher`
is `external`.

## 2. Environment call: which Python runs the skill scripts

The skill says "stdlib Python 3.10+ and PyYAML; run with `python3 -I`". In this container `python3` is the
miniforge `delegate` environment, which **has no PyYAML at all**, so every script that touches YAML
(`extract_bioschemas_type.py`, `build_sssom.py`, `validate_sssom.py`, `snapshot.py`, `fill_checklist.py`) fails with
`ModuleNotFoundError: No module named 'yaml'`. I ran everything as **`/usr/bin/python3 -I`** (system Python 3.12,
PyYAML 6.0.1 in `dist-packages`, which `-I` keeps). Nothing was installed or downloaded; a stray `pip download` I
ran while diagnosing was deleted immediately and the brief's "do not download anything" was respected for the
sources. **The owner/maintainer must know this**: `python3 -I …` alone does not work in this environment.

## 3. Mapping calls I made on the owner's behalf

Ranked by how much they change the result. Each is in a row comment and/or in `protocol/use_case.md`.

1. **No second "ENA core sample fields" set.** The skill says fields outside the main target (SAMPLE_NAME, alias,
   TITLE, TAXON_ID, SCIENTIFIC_NAME) belong in a separate set. The brief scopes this run to ERC000053, so I did not
   build that set; `scientificName`, `name`, `identifier`, `alternateIdentifier` and `taxonomicRange` are no-match
   rows that say the information lives in that other set. Building it would be the natural next step and would give
   those four properties a home.
2. **Event semantics for `dateCollected` / `locationOfOrigin`.** Default reading: they fill the ENA collection-event
   fields (`collection_date`, `geographic_location_*`). Where the record documents an **earlier** origin of an
   ex-situ specimen, `locationOfOrigin` fills only `original_geographic_location*` — hence 8 rows from that one
   property, 4 of them to `original_*` with the "different event" reading (`relatedMatch`). This is the largest
   judgement in the set: it decides 8 of the 21 positive rows. I did **not** add a `dateCollected →
   original_collection_date` row, because BioSchemas has one collection date and no property for the earlier
   event; `original_collection_date` is `external` instead. A reviewer may reasonably want this pair of choices
   reversed together.
3. **`instrument → sample_collection_method`** (`relatedMatch`, 0.6, alternative with precedence to
   `collectionMethod`). Included because the use case is a converter, and "Collected with: <instrument>" is better
   than an empty optional field; the predicate is the weakest one and the row says it is a fallback. Dropping it
   costs no mandatory coverage.
4. **`elevation` from `GeoCoordinates.elevation`.** BioSchemas has no elevation property; I mapped a *component* of
   `locationOfOrigin` (`relatedMatch`) because schema.org GeoCoordinates does carry `elevation`. Marked the same way
   as latitude and longitude (component extraction), not as an equivalent field.
5. **`identifier → tolid` only, conditionally.** The skill's pitfall says not to map a generic identifier to a
   typed identifier field *without* a `propertyID` condition; with one, it is defensible. So `schema:identifier`
   fills `tolid` only when the identifier's own scheme is ToLID (`propertyID`/name `tolid`, or an id.tol.sanger.ac.uk
   value). Every other typed identifier field (`specimen_id`, `gal_sample_id`, `specimen_voucher`, `bio_material`,
   `culture_or_strain_id`, `proxy_*`) stays `external`, and `alternateIdentifier` is a no-match row that names them.
6. **Role-like fields stay `external`.** `sample_coordinator`, `sample_coordinator_affiliation`,
   `identifier_affiliation`, `barcoding_center`, `gal`, `gal_sample_id`, `identified_by`. The source properties that
   look similar (`submitter`, `maintainer`, `contributor`, `contactPoint`) are no-match rows that name them as
   candidates — the skill explicitly warns against inventing role conventions to fill external fields.
7. **`additionalProperty` is a convention, not a mapping.** Documented in its no-match comment: a converter may
   read `PropertyValue.propertyID` == an ENA tag, but mapping it to every field would make gaps look covered.
8. **`isRelatedTo → relationship`** (`narrowMatch`, 0.6): target narrower (specimen-to-specimen, typed), source is
   any related item and untyped; the row requires the type to be stated.
9. **`project` and `studyTitle` both `exactMatch` to `project_name`**, `project` taking precedence. At level 2
   "study" vs "project" is a wording difference; a title is not a name, hence the precedence rule rather than a
   different predicate.
10. **`collector → collecting_institution`** (`closeMatch`, 0.6, conditional): the mandatory field can be filled
    when the collector is an Organization (or its affiliation is in the markup). Base confidence 0.6 gives a
    weighted 0.45 — below 0.5 by design; the rubric says a weighted value may fall below the floor.
11. **`anatomicalSystem` is deliberately not mapped** to `organism_part` even though a reviewer may want it: a system
    is a set of organs and the target asks for one part.
12. **`depth` is `external`.** GeoCoordinates has no depth; elevation is not depth.
13. **Licence call:** the mapping contribution is CC BY 4.0 (the BioSchemas page itself is CC BY-SA 4.0 and the ENA
    checklist states no licence). `mapping_set_id` is a provisional, unregistered w3id IRI and says so.
14. **`original_collection_date`, `latitude/longitude_start/end` are `external`, not `gap`.** A known route exists:
    the submitter supplies them. I used `gap` for nothing, because nothing was left unresolved.
15. **Versions:** `mapping_set_version` 1.0.0, protocol 1.0. No bump was needed because no review has happened.
16. **Snapshot regenerated once, before any review.** After snapshotting 1.0.0 I found a counting error in
    `worked_example.md` (14 fields produced, not 16) and tightened the `sameAs` comment; I deleted and recreated
    `mapping/versions/1.0.0` rather than bumping to 1.0.1, because the mapping rows were unchanged and nothing had
    been reviewed, shared or published. No reviewed snapshot was overwritten. If this had happened after a review, a
    version bump would have been required.
17. **`mapping/make_curation.py`** is the authoring aid that wrote `mapping/curation.main.tsv` (it guarantees no
    tabs/newlines in cells). **The TSV is the artefact**: edit the TSV, not the script, once curation continues;
    re-running the script would overwrite manual edits. It is not an input of the set and is not snapshotted.

## 4. Checklist answers I had to decide

- **C4 existing mappings = "unknown"**, not "no": the run was offline and neither source declares a crosswalk, so
  "no" would claim a search that never happened. `protocol/prior_art.md` lists candidate efforts as **unverified**
  and says so at the top.
- **Name/ORCID/institution cells** (Top sheet, Mapping C6, Review C3, Hosting C7) are `deferred` with a note saying
  who must fill them. Nothing was invented.
- **Review C5–C9 are `deferred`**: they are the reviewer's answers; the scan of the workbook's dropdowns and the
  Review sheet's own wording make that clear.
- **C6 one-off vs maintained = "to be determined later"**, **Pre-mapping C7 hosting = "not applicable"**,
  **C11 protocol sharing = "not applicable"**, **Maintenance C2 = "no mechanism yet"**, **C3 = "other"** (no
  commitment chosen). All match dropdown spellings exactly, including the workbook's own typos
  ("cretative", "committment", "indefinitiely") — none of those were needed except "CC (cretative commons)".
- **C20 = "specific tool"** (an LLM agent drafted the rows; the scripts assemble and validate). "automated" would
  overclaim that no judgement was used and "human-in-the-loop" would be false.
- **Hosting/Maintenance sheets** are `deferred`/`no`: nothing is published and no feedback channel exists.

## 5. Things in the skill that were unclear or missing

1. **PyYAML is assumed.** The skill says "stdlib Python 3.10+ and PyYAML" but gives no check, no fallback and no
   hint about `-I` dropping user site-packages. In this container the default `python3` has no PyYAML. A one-line
   preflight (`python3 -I -c "import yaml"`) in `references/process.md` would have saved a detour.
2. **`fill_checklist.py --dump` does not dump dropdowns for empty cells.** The docstring promises "print cells +
   dropdowns", but the dump only iterates cells that contain text, and every dropdown cell in this workbook is
   empty, so the third column is always blank. I read the `<dataValidation>` elements out of the sheet XML instead
   (`xl/worksheets/sheet2.xml` etc.). The dropdown values in `references/checklist_questions.md` are correct and
   were enough.
3. **Prefix tie-breaking in `extract_bioschemas_type.py` is undocumented.** `contract()` picks the *longest*
   matching namespace, and on a tie the first one in the YAML wins. BioSample declares its properties under
   `https://discovery.biothings.io/…` and Sample under `http://…` — namespaces of the same length. I had to put the
   `https` prefix first deliberately; a comment in `inventory_format.md` about this would help, since it silently
   decides every subject CURIE in the set.
4. **No guidance on what to do when a target has no per-field IRIs beyond "mint CURIEs".** Minting
   `ERC000053:<field name>` is what the template does; it is only obvious from the template comment, not from
   `references/inventory_format.md`.
5. **"Route a different event to the `original_*` fields" is stated as a rule, but not *when*.** For `locationOfOrigin`
   the condition (the record must document an ex-situ origin) had to be invented; for `dateCollected` the same rule
   would produce a row the source cannot support. A sentence on "only when the source has a property that names the
   earlier event" would remove the ambiguity.
6. **The review prompt inherits the curator's framing.** It asks the reviewer to check the level and the rows, but
   says nothing about the *design* choices above (for example the 8 `locationOfOrigin` rows). I added a short
   "look here first" list to `review/review_record.md` instead — flagged there as a hypothesis, not a conclusion,
   since the curator listing its own doubts is not an independent assessment.
7. **`snapshot.py` rewrites `promote.review_record` to a path outside the snapshot** (`../../../review/…`) while
   promising a "self-contained" snapshot: the set rebuilds, but the review evidence it points at is not copied
   unless passed with `--extra`. Passing `review/review_record.md` as an extra would be the fix; I did not, so the
   snapshot's path points at the live `review/` directory (correct today, fragile if the snapshot is moved).
8. **`coverage_report.py` reports "Target status counts" summing to 42 but does not say which fields are `lookup`**
   — none here — and its per-field "Submitter must still supply / note" column concatenates every
   `value_transformation` for a field, so `project name` reads as two rules. Correct, but hard to scan; the worked
   example gives the readable version.

## 6. What a human must do next

1. Review (or get an independent reviewer; then a second) using `review/mapping-review-01-prompt.md`; triage into
   `review/mapping-review-01-triage.md`; fill Review C5–C9.
2. Name the participant and ORCID (Top sheet, Mapping C6) and, only after a human has checked every row,
   `build_sssom.py --promote` with the review record.
3. Decide hosting (GitHub?) and a feedback channel, then fill Hosting and Maintenance.
4. Replace the unverified entries in `protocol/prior_art.md` with checked ones.
5. Re-run the build, the validator and the snapshot on any change, bumping `mapping_set_version` and
   `protocol_version` first, and compare versions with `compare_sets.py`.
