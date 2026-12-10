# NOTES — how this run was made, what I decided, and where the skill was unclear

Project: BioSchemas **BioSample 0.2-DRAFT** → ENA sample checklist **ERC000056**, following
`sssom-crosswalk-mapping` (GBH2026 mapping process). Everything was done offline; nothing was downloaded.

## Outputs

| Artefact | Where |
|---|---|
| Curated table (312 rows) | `mapping/curation.main.tsv` (drafting helper: `mapping/gen_curation.py`; the TSV is authoritative) |
| SSSOM set | `mapping/bioschemas-biosample_to_ena-erc000056.sssom.tsv` |
| Set config | `mapping/set_config.main.yaml` |
| Inventories | `inventory/source_properties.tsv` (60), `inventory/target_fields.tsv` (273) |
| Coverage report | `mapping/coverage_report.md` |
| Worked example | `mapping/worked_example.md` |
| Immutable snapshot (with all inputs) | `mapping/versions/0.1.0/` |
| Protocol / use case / prior art / conventions | `protocol/use_case.md`, `protocol/prior_art.md`, `protocol/conventions.md` |
| Checklist answers + filled workbook + protocol.md | `protocol/checklist_answers.yaml`, `protocol/GBH2026-mapping-checklist-filled.xlsx`, `protocol/protocol.md` |
| Review record (pending, 0 of 2) | `review/review_record.md` |
| Decisions to confirm | `protocol/owner_questions.md` |
| Source manifest (URL, date, sha256, licence TODO) | `sources/manifest.tsv` |

Numbers: 60 source properties (7 own BioSample, 53 inherited: BioChemEntity 5, Sample 0.3-DRAFT 37, Thing 11);
273 target fields (2 mandatory, 271 optional). 312 rows = 29 positive (`skos:exactMatch` 6, `skos:closeMatch` 4,
`skos:narrowMatch` 18, `skos:relatedMatch` 1) + 37 source no-match + 246 target no-match (238 `external`, 8 `gap`).
Both mandatory fields are covered (`collection date`, `geographic location (country and/or sea)`).
`validate_sssom.py --config` → **0 errors**, 3 expected warnings (TODO creator label; missing author and reviewer).
Rebuild from the snapshot in a temp dir is byte-identical (`cmp`). The workbook's 81 answer cells read back
exactly.

Interpreter: `python3 -I` has no PyYAML in this environment, so every script was run with
`/usr/bin/python3 -I` (PyYAML 6.0.1), which the skill allows.

## Calls I made on the owner's behalf

The brief's answers were treated as the owner's (strictness 2, conditional rows asserted, checklist-only target,
inherited × 0.75, no reviewers named, no converter notes, no sssom-py). Everything below is mine; the substantive
ones are written up as questions with options and a recommendation in `protocol/owner_questions.md`. This list is
the complete record.

1. **Prior art unknown.** No search was possible offline and no crosswalk was supplied, so Pre-mapping C4 is
   `unknown` (per the skill), not `no`. Recorded in `protocol/prior_art.md`.
2. **Target scope kept to the checklist.** No second set for the ENA sample-object fields; the source properties
   whose value belongs there (`scientificName`, `taxonomicRange`, `studyID`, `submitter`, ...) say so in their
   no-match comments.
3. **29 positive rows, all conditions asserted.** The selections (`narrowMatch` from components, typed identifiers,
   host/food context, specific events) follow the skill's rubric and the owner's "assert" answer. The seven
   conventions those rows rely on are written in `protocol/conventions.md` (C-1 to C-7), and the key-contract rows
   are capped at 0.60 as required.
4. **`subject_type` left out of the header.** The template suggests `rdf property`, but the pinned SSSOM 1.0
   schema's `subject_type` enum has only `owl class` / `owl object property` / ... values, and a header value would
   also type the `sssom:NoTermFound` sentinel (a skill pitfall). Omitting it keeps the column empty and conformant
   (see "unclear" below).
5. **Declared IRIs kept as the JSON-LD states them.** The 7 BioSample properties are declared under the `https`
   drafts namespace; the inherited Sample properties are declared under the `http` variant, while markup under
   `"@context": "https://schema.org"` expands to `http://schema.org/<name>`. The inventory records all forms and the
   builder appends the identity note; I did not "fix" the scheme. A `bioschemastypesdraftshttp` prefix had to be
   added to `curie_map`.
6. **Ranges: JSON-LD is authoritative (level 2 cares about value types).** Eleven properties have a range conflict
   between page and JSON-LD; the builder adds the range note, and my decisions follow the JSON-LD
   (`alternateIdentifier` includes `PropertyValue`, `keywords` includes `URL`/`DefinedTerm`, `isRelatedTo` includes
   `Sample`, ...). Related trap: the asset prefix file maps `bioschemastypesdrafts` to `https` only, while the
   Sample JSON-LD declares its namespace with `http`.
7. **`external` vs `gap`.** An ENA checklist is filled in by the submitter, so "no counterpart" is `external` with
   the origin named (submitter, farm records, sequencing/analysis pipeline, collection catalogue). Eight fields with
   a near-miss candidate are `gap`: `altitude`, `depth`, `environmental medium`, `local environmental context`,
   `purpose of sampling`, `host scientific name`, `host taxid`, `host age`. `bio_material` is `external` (the
   parent material's catalogue identifier; a linked object, not the sample's own identifier).
8. **Two rows where BioSchemas has almost no evidence are still asserted, deliberately weak (0.50):** `citation` →
   `relevant electronic resources` (`relatedMatch`), `dateProcessed` → `culture isolation date` (`narrowMatch`,
   specific-event condition). Both are in `owner_questions.md` with a "drop" option.
9. **`scientificName` gets no positive row.** The sample's own organism name belongs in the ENA sample object
   (TAXON_ID/SCIENTIFIC_NAME), outside the bounded target; `host scientific name` is a different referent. This is
   the most visible consequence of the owner's target-scope answer and is flagged in the coverage report.
10. **Place components.** `locationOfOrigin` feeds six target fields (lat/long joint, country/sea via the INSDC
    list = the only `lookup` row, region+locality, elevation, feature name). `altitude` is not fed from
    `GeoCoordinates.elevation` because that is height above sea level.
11. **`additionalProperty` and `description` stay no-match (transport).** No key convention is written for
    `additionalProperty`, per the skill's transport rule; the comment says what it could carry and why it does not.
12. **No converter notes, no test records** (owner's answer). Value handling is out of scope; the worked example
    states this.
13. **Licence and identity.** No licence chosen → `https://w3id.org/sssom/license/unspecified`; `mapping_set_id` is
    a provisional unregistered w3id IRI. Source licences are `TODO` in the manifest (not checked offline).
14. **People and review.** No names, ORCIDs or outcomes invented: `creator_label` and the people cells are `TODO`;
    justification stays `semapv:UnspecifiedMatching`; the Review sheet and `review/review_record.md` are
    `deferred` / provisional (0 of 2). `--promote` was not run.
15. **Snapshot regenerated once, same version.** After the first snapshot I added two "definition not pinned" notes
    to the `associatedDisease`/`associatedPhenotype` comments (schema.org `MedicalCondition` page and the draft
    `Phenotype` class are not in `sources/`). Version 0.1.0 had not been reviewed or published, so I deleted and
    recreated the snapshot directory rather than bump to 0.1.1; the final snapshot rebuilds byte-identically.
16. **Workbook notes wording restored.** I briefly reworded some checklist notes, then restored
    `protocol/checklist_answers.yaml` from the snapshot so the live file and the snapshot copy stay identical.
    Notes therefore keep a harmless "deferred: …" prefix on some Review/Hosting rows.

## Where the skill was unclear or missing

1. **`subject_type` vs the pinned schema.** `assets/set_config.template.yaml` suggests `subject_type: rdf
   property`, but the pinned SSSOM 1.0 schema's `subject_type` enum does not contain it (only `owl …` values), and
   a header value also types `sssom:NoTermFound` (SKILL.md pitfall). The skill does not say what to put there for
   RDF-property-to-field mappings. I left it out; a sentence in the template/skill would settle it.
2. **No no-match example row.** `assets/curation.template.tsv` is only a header. The two sentinel forms
   (`subject_id = sssom:NoTermFound` for a target field, `object_id = …` for a source property) are easy to
   invert; I did, and the builder caught it. One example row per form in the template would prevent that.
3. **Bulk no-match rows are not addressed.** With 273 target fields, "every entity decided" means ~250 `external`
   rows. `references/process.md` does not say whether group-level reasons are acceptable or how much field-specific
   text is expected. I used the field's own description plus a per-group origin sentence, with per-field overrides
   where a candidate exists.
4. **`inventory_format.md` and the prefix file:** the asset `prefixes.template.yaml` gives one namespace per
   prefix, but the BioSchemas JSON-LD declares the same namespace with both `http` and `https` in different files.
   The extractor silently mints a second prefix (`bioschemastypesdraftshttp`), and the config then needs it. Worth
   documenting, since the skill also warns about the http/https/draft mismatch.
5. **The source inventory's `declared_iri` vs `markup_iri` note is verbose for inherited properties.** Every
   inherited Sample property gets an identity note saying "declared as http://…; markup … expands to
   http://schema.org/…". That is faithful but dominates the comment column; the skill could say whether the note
   belongs only when the forms actually differ in meaning.
6. **`coverage_report.py`'s note column** shows the no-match comment for a target with no source and the
   `value_transformation` for positive rows, but the mandatory table has no "empty for this record" signal beyond
   the status. Not a problem, just a limited view.
7. **Strictness level has no dedicated checklist cell.** The skill says to record it in the Pre-mapping C18 note and
   the set header comment; C18's question is "what are the relationships … (semantic terms to be used)". I put
   "using a vocabulary" plus a note naming level 2 and the recording in the header. A dedicated question would be
   clearer for reviewers.
8. **`fill_checklist.py --dump` is not mentioned in `process.md`** (only in SKILL.md's table and
   `checklist_questions.md`); it is the easiest way to see the dropdowns, worth a line in the phase-1 commands.
9. **No guidance for a target with no per-field IRIs beyond "mint CURIEs".** I used
   `ERC000056:https://www.ebi.ac.uk/ena/browser/api/xml/ERC000056#<FIELD NAME>`. A worked example of a target
   namespace in `inventory_format.md` would make this reproducible across runs.
10. **`assets/ena_sample_core_fields.tsv`** is supplied for the optional second set, which the owner declined; no
    issue, but the brief did not mention it, so I only used it to confirm what is outside the checklist.

## What a person still has to do

1. Check every row (or the ones flagged in `protocol/owner_questions.md`), then have two independent reviewers
   assess the same file + protocol version; record them in `review/review_record.md`.
2. Fill real names/ORCIDs and the institution/role cells; choose a licence; decide hosting and maintenance.
3. If the set is published: register the `mapping_set_id`, bump `mapping_set_version` and `protocol_version`, run
   `build_sssom.py --promote` (two real ORCIDs + review record naming both), validate, snapshot, and compare with
   `compare_sets.py` if a previous version exists.
4. Check the source licences (`sources/manifest.tsv` currently says `TODO: check the licence`).
