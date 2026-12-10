# Run notes

This file records every call I made on the owner's behalf and anything in the skill or inputs that was
unclear or missing. The brief's owner answers (source scope, strictness level 2, assert conditional rows,
checklist-only target, inherited × 0.75, no reviewers, no converter notes, no sssom-py) are treated as the
owner's and are not re-asked.

## What was produced

| Path | What |
|---|---|
| `inventory/source_properties.all.tsv` | Full source inventory: 60 BioSample 0.2-DRAFT properties (7 own, 53 inherited). |
| `inventory/source_properties.tsv` | In-scope copy (all 60, same columns). |
| `inventory/target_fields.tsv` | ENA ERC000011 inventory: 30 fields (2 mandatory, 28 optional). |
| `mapping/curation.main.tsv` | 81 curation rows: 12 positive, 51 source no-match, 18 target external. |
| `mapping/set_config.main.yaml` | Set config (weighting 0.75, coverage both sides, metadata, extensions). |
| `mapping/bioschemas-biosample-0.2_to_ena-ERC000011.sssom.tsv` | Built SSSOM 1.0 set, 81 rows. |
| `mapping/coverage_report.md` | Per-target status report. |
| `mapping/worked_example.md` | One realistic record and where each value goes. |
| `protocol/use_case.md`, `protocol/prior_art.md`, `protocol/conventions.md` | Scope, prior art, project conventions. |
| `protocol/checklist_answers.yaml` | GBH2026 checklist answers (passes `--check-only`). |
| `protocol/GBH2026-mapping-checklist-filled.xlsx`, `protocol/protocol.md` | Filled workbook and protocol table. |
| `protocol/owner_questions.md` | Calls to confirm, with options and recommendations. |
| `review/review_record.md` | Pending review record, provisional (0 of 2). |
| `mapping/versions/0.1.0/` | Immutable snapshot of the set and all inputs. |
| `sources/manifest.tsv` | sha256 manifest of the 23 pinned sources; `manifest.py check` passes. |

Validator: `validate_sssom.py` exit 0 — 0 conformance errors, 0 project-rule errors, 3 expected warnings
(TODO creator label; missing RDA T-Rec 2.1 author and reviewer). sssom-py was not installed, as the
brief said.

## Calls made on the owner's behalf

1. **Prior art = unknown, not "no".** The run is offline and no crosswalk was supplied, so no search was
   possible. I did not claim there is none. (`protocol/prior_art.md`, checklist C4/C5.)
2. **Licence = unspecified.** No licence was chosen; I used
   `https://w3id.org/sssom/license/unspecified` and recorded C9 = "no" with a note that the owner
   decides. (`protocol/checklist_answers.yaml`.)
3. **Provisional mapping_set_id.** `https://w3id.org/gbh2026/bioschemas-biosample-0.2_to_ena-ERC000011`
   is shaped like a w3id but is **not registered**. The set comment says so.
4. **Minted target CURIEs.** ERC000011 publishes no per-field IRIs, so target ids are
   `ERC000011:<ENA FIELD NAME>` under a prefix that expands to the pinned XML URL. Documented in the set
   comment (point 3).
5. **Convention C1: `contributor` → `identified_by`.** The source has no taxonomist property; the
   submitter's confirmation supplies the role. `narrowMatch`, `conditional`, base 0.50 (confidence
   0.375 after weighting). This is the only generic-agent selector row asserted.
6. **Convention C2: `cellType` split between `cell_type` and `cell_line`.** The source definition names
   both kinds; the project fixes which target receives which. Two `narrowMatch`, `conditional` rows at
   0.55/0.60.
7. **Convention C3: three location components from `locationOfOrigin`.** `lat_lon`, country and
   region/locality are `narrowMatch` components (0.70–0.75); `Text` is not parsed because value handling
   and converter notes were not wanted.
8. **Convention C4: linked-object identifiers stay external.** `bio_material`, `culture_collection` and
   `specimen_voucher` are not fed from the record's own `identifier`/`alternateIdentifier`; generic
   `isPartOf`/`hasPart` links state no relation kind and no INSDC identifier, so the fields stay
   `external` with the candidates named.
9. **`environmentalSystem` → `isolation_source` is `broadMatch`.** The target includes physical and
   geographical sources, so it is broader than a habitat description (0.65). Not `exactMatch`.
10. **`anatomicalStructure` → `tissue_type` is `narrowMatch`.** The source says "organ or tissues"; the
    target names tissue only (0.70). Not `exactMatch`.
11. **Level-2 `exactMatch` rows.** `sex`, `developmentalStage`, `dateCollected` and `collector` are
    exact because the only difference is representation (DefinedTerm/URL → label, QuantitativeValue →
    value+unit, Date → ISO text, Person/Organization → name). Each comment starts "Level 2 exactMatch:".
12. **18 target fields are `external`, none `gap`.** The ENA submitter is a known origin for all of them.
    No second set was built for the ENA sample-object fields (owner's target scope).
13. **No converter-facing key contract was written for `additionalProperty`.** It is transport; under
    the rubric it stays a no-match row even under "assert". Its values are submitter input.
14. **Version and date.** `mapping_set_version` = `protocol_version` = `0.1.0`; date = 2026-12-10 (run
    date). No later review version was invented.
15. **Workbook people cells are TODOs.** No participant name, institution or ORCID was invented. Review,
    hosting and maintenance cells are `deferred` with notes; the mapping and pre-mapping cells record
    what actually happened and who (AI-assisted) did it.

## Anything unclear or missing in the skill / inputs

1. **ENA label vs field name.** The inventory contract says the `label` is "the attribute tag used in
   submissions"; `extract_ena_checklist.py` uses the XML `<LABEL>`, which for ERC000011 sometimes has
   spaces and parentheses (`collection date`, `geographic location (country and/or sea)`) while `<NAME>`
   is the submission tag (`collection_date`). I kept the extractor's output and used it consistently in
   the inventory and SSSOM labels; the objective ids use `<NAME>`. This inconsistency should be resolved
   in the skill (label = `<LABEL>` or `<NAME>`?).
2. **`checklist_questions.md` C9/C10.** C9 is a yes/no/other and C10 is a URI, but a "no" still needs a
   licence URI in the SSSOM header. I used the SSSOM "unspecified" IRI and explained it in the note. The
   skill could say explicitly that C10 may hold that placeholder.
3. **`subject_type` in the header vs rows.** The skill's pitfall says a header value also types the
   `sssom:NoTermFound` sentinel; the template still shows `subject_type` as an optional header key. I put
   it in the config's row field (the builder writes it only on real-subject rows) and left it out of the
   header. The template could make this clearer.
4. **No pre-mapping answer for "prior art" in an offline run.** The skill's default is "unknown"; the
   checklist still asks C4/C5 as if a search were possible. I recorded the limitation in
   `protocol/prior_art.md` and C5.
5. **Selector handling for a mixed *property*** (not a generic key/value carrier): `cellType` names
   several kinds in its own definition. The rubric's "Selected values from generic carriers" section is
   written for carriers with a type label/key; I applied the same ordered-test logic (test 3) and wrote a
   project convention (C2). The skill could say whether a mixed property's kind split is a selector in
   the same sense.
6. **External vs gap for ordinary submitter fields.** The rubric says `external` when the origin is
   known (the submitter or another system), `gap` when unresolved. For an ENA checklist, essentially
   every unmapped field is submitter input, so I used `external` for all 18. A note in the skill on
   whether "the submitter will type it" counts as a named origin would remove the ambiguity.
7. **Curation template is header-only.** `assets/curation.template.tsv` has no example row, so the
   `value_transformation` punctuation (`||` vs `;`) and the expected level of detail are only described
   in prose. I followed SKILL.md phase 3 and the rubric's examples.
8. **No target version number for ENA.** The skill anticipates this ("retrieval date + hash"); I used
   the retrieval date and `sources/manifest.tsv`. No issue, but the checklist's Top-sheet "Document
   version" cell has no natural value for the target; I left it to the protocol/set versions.
9. **`fill_checklist.py --check-only` and the Review route.** The Review C9 dropdown is split by commas;
   the skill's note explains the quirk, but because no review has happened I used `deferred` (which
   bypasses the dropdown check) rather than a route string. That is correct for a pending review but
   worth an explicit example in the skill.
10. **sssom-py absent.** The brief says it is not installed and not to install it. I ran only
    `validate_sssom.py`; the skill's "when sssom-py is installed" gate is therefore not met, and I say
    so rather than claiming a reference-validator pass.

## Quality checks performed

- `manifest.py check sources/manifest.tsv` → OK (23 files).
- `build_sssom.py mapping/set_config.main.yaml` → built 81 rows.
- `validate_sssom.py ... --config ...` → exit 0, 0 errors (3 expected warnings).
- `coverage_report.py` → every target field has a status (12 conditional, 18 external).
- `fill_checklist.py --check-only` → answers OK; workbook written and read back; `protocol/protocol.md`
  generated.
- Snapshot `mapping/versions/0.1.0/`; rebuilt from the snapshot's own config in a temp dir and compared
  byte-for-byte (`cmp`).
- Rebuilt the workbook from the final answers and read it back.

## Review status

**Provisional (0 of 2).** No human reviewer is named; no review has happened. `mapping_justification`
is `semapv:UnspecifiedMatching`, `author_id` and `reviewer_id` are empty. Review, hosting and maintenance
checklist cells are `deferred` with notes. `build_sssom.py --promote` was **not** run and must not be
until a human has checked every row and a second person has reviewed the set with real ORCIDs.
