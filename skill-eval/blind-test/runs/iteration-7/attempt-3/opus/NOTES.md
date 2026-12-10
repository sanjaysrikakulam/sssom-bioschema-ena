# Run notes: BioSchemas BioSample 0.2-DRAFT → ENA ERC000053

Run date 2026-12-10. Curator: AI agent (Claude Code, model claude-opus-5-5), using the skill
`sssom-crosswalk-mapping`. Nobody could be asked. All work stayed inside this folder; nothing was downloaded.

## Outputs
| What | Where |
|---|---|
| Source pins (sha256, URL, date; licence TODO) | `sources/manifest.tsv` (`manifest.py check`: OK) |
| Inventories | `inventory/source_properties.tsv` (60: 7 own BioSample, 5 BioChemEntity, 37 Sample, 11 Thing), `inventory/target_fields.tsv` (42: 10 mandatory, 3 recommended, 29 optional) |
| Curation table | `mapping/curation.main.tsv` (88 rows; written once by `tools/write_curation.py`, the TSV is the artefact) |
| Set config | `mapping/set_config.main.yaml` |
| SSSOM file | `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (v0.1.0) |
| Validator run | `mapping/validation_report.txt`: 0 errors, 3 expected warnings (TODO creator, author and reviewer missing) |
| Coverage report, worked example | `mapping/coverage_report.md`, `mapping/worked_example.md` |
| Snapshot | `mapping/versions/0.1.0/` (rebuilt in a temp dir from its own config: byte-identical, `cmp` OK) |
| Protocol | `protocol/use_case.md`, `prior_art.md`, `conventions.md`, `owner_questions.md`, `checklist_answers.yaml`, `protocol.md` |
| Filled workbook | `protocol/GBH2026-mapping-checklist-filled.xlsx` (answers pass `--check-only`; read back with `--dump`) |
| Review record | `review/review_record.md`: provisional (0 of 2) |

Positive rows: 47 (`exactMatch` 5, `narrowMatch` 39, `broadMatch` 2, `closeMatch` 1, `relatedMatch` 0).
No-match rows: 40 source properties, 1 target field (`depth`, external).
Mandatory fields: 9 conditional (organism part, lifestage, project name, collected_by, collection date, region and
locality, habitat, sex, collecting institution), 1 lookup (country and/or sea); none external or gap.

## The owner's answers (from BRIEF.md, recorded as theirs)
Source scope own + all inherited; strictness level 2; conditional rows: assert; target = ERC000053 field list only;
inherited × 0.75; no reviewers named; no converter notes; no sssom-py (only `validate_sssom.py` was run).

## Calls I made on the owner's behalf (each also in `protocol/owner_questions.md` with options)
1. **Licence**: none chosen; `https://w3id.org/sssom/license/unspecified`; Pre-mapping C9 "no".
2. **mapping_set_id**: a provisional, unregistered w3id IRI.
3. **Prior art**: status "unknown" (offline, nothing supplied); no search was possible.
4. **`locationOfOrigin` / `dateCollected` event reading**: default to the ordinary collection fields; `original_*`
   fields only when the record or submitter documents a zoo/garden/culture-collection specimen with an earlier
   origin (conventions §1). The literal word "originally" in the BioSchemas definition is flagged as a second reading.
5. **Start/end coordinates** only from a `GeoShape.line` with confirmed point order (§2).
6. **Key contract** for typed own identifiers via `identifier.propertyID` (`gal_sample_id`, `specimen_id`, `tolid`,
   `specimen_voucher`), score capped at 0.50 (§3); `alternateIdentifier` read only for `sample same as`.
7. **Linked samples** via `isPartOf` / `isRelatedTo` with confirmed relation kinds and INSDC accession namespaces
   (BioSamples, ENA browser, identifiers.org; named from their documentation, not pinned) (§4).
8. **Role confirmations**: `contributor` → identified_by / sample coordinator / barcoding center (+ affiliations,
   joint); `maintainer` → GAL (§5).
9. **`biologicalRole` → `symbiont`** (Y/N, project role list, 0.50) (§6) and **`cellType` → `culture_or_strain_id`**
   (named cell lines only, 0.55) (§7).
10. **`additionalProperty`** treated as transport (no positive row) (§8); hence `depth` is `external` (submitter).
11. **Predicate calls** listed in owner question Q10 (collectionMethod narrow; anatomical → organism part broad;
    lifestage close; project exact with studyTitle fallback; collector exact despite sample vs specimen).
12. **BioChemEntity properties** are on the type page as inherited although the hierarchy shown is
    Thing > Sample > BioSample; I kept them as inherited (weighted × 0.75), as the page lists them.
13. **`external` vs `gap`**: `depth` is `external` because the submitter's collection record is a known origin.
14. **Checklist cells**: hosting, licence URL, protocol sharing, all Review/Hosting cells and most Maintenance cells
    are `deferred` with notes; Maintenance C2 "no mechanism yet", C4/C5 "no" (true today); Pre-mapping C13 "other"
    (draft BioSchemas type over schema.org), C20 "other" (AI-drafted, human review pending); Mapping C8 time taken
    "not measured" (I have no reliable figure).
15. **Worked example** uses an invented illustrative record (no real BioSample markup was supplied); it is labelled
    as invented.

## Not done / open
- Participant name, institution and ORCID: `TODO` everywhere (never invented). `creator_label` is a TODO.
- No human review (0 of 2); rows stay `semapv:UnspecifiedMatching`; `--promote` not run. No AI review was run either
  (it would count as 0).
- Source licences in `sources/manifest.tsv` are `TODO` (not checked offline).
- Nested types not pinned but named in rows or no-match comments: schema.org `Role` (as an example of a role
  confirmation), Grant, MedicalCondition, TaxonName, Phenotype, CreativeWork, ImageObject, Action, Enumeration;
  only `Role` touches positive rows (as one way to confirm a role; the submitter is the other).

## What in the skill was unclear or missing
- **external vs gap**: the submitter is a "known origin" for almost any field, so the line between `external` and
  `gap` is thin; an example of a field that should stay `gap` despite a submitter would help.
- **Coverage status hides weakness under "assert"**: 39 of 42 targets are `conditional`, whether the row is a 0.85
  exactMatch or a 0.50 selector row resting on a project convention. The report does not show scores per field; a
  reader may take "conditional" as well covered.
- **`lookup` for a static code list**: the rubric says lookup "whenever the main path needs an external service"; it
  is unclear whether converting ISO 3166 codes to INSDC country names through a list counts. I used `lookup`.
- **Groups outside the shown hierarchy** (BioChemEntity on the BioSample page) are not addressed; the extractor
  marks them inherited, which is how they were weighted.
- **Record vs specimen identifiers**: the "Linked items" rule assumes it is clear which object a field identifies;
  ERC000053's specimen-level fields can be either the record's own or a parent's identifier. The skill gives no
  pattern for exclusive alternative rows; I used `alternative` with mutually exclusive conditions.
- **Pre-mapping C7/C11 dropdowns** have no "deferred" item; `fill_checklist.py --check-only` accepts `deferred` with
  a note, but the workbook cell then holds a value outside its dropdown list.
- **Mapping C8 (time taken)** has no guidance for an AI run without measured time.
- **Worked example**: "one realistic source record" gives no guidance when no real record is supplied offline.
- **Curation authoring**: no helper or guidance for writing a long TSV safely (tabs/newlines in free text); I used a
  small one-off script.
- **subject_type**: the pitfall says "put the type on rows instead", while the config key `subject_type` does exactly
  that; the wording reads as if the config key were the problem.
