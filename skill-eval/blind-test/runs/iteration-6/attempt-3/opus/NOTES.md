# NOTES: BioSchemas BioSample 0.2-DRAFT → ENA ERC000053 (set 0.1.0, protocol 0.1.0, 2026-12-10)

## What was produced
| File | What |
|---|---|
| `sources/manifest.tsv` | sha256, URL, retrieval date and licence status of the 23 supplied sources plus `SOURCES.tsv` (`manifest.py check`: OK) |
| `inventory/source_properties.tsv` | 60 source properties: 7 own (BioSample), 53 inherited (Sample 0.3-DRAFT 37, BioChemEntity 5, Thing 11). Matches the type page's four "Properties from …" tables |
| `inventory/target_fields.tsv` | 42 ERC000053 fields: 10 mandatory, 3 recommended, 29 optional |
| `mapping/curation.main.tsv` | the curated table (89 rows) |
| `mapping/set_config.main.yaml` | set config (weighting 0.75, metadata, extension slots) |
| `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` | built SSSOM/TSV, 89 rows |
| `mapping/coverage_report.md`, `mapping/worked_example.md` | status of every target field; one record traced field by field |
| `mapping/versions/0.1.0/` | immutable snapshot; rebuilt in a temp dir from its own config → byte-identical (`cmp`) |
| `protocol/` | `use_case.md`, `prior_art.md`, `decisions.md`, `conventions.md`, `checklist_answers.yaml`, `protocol.md`, `GBH2026-mapping-checklist-filled.xlsx` |
| `review/review_record.md` | pending review record: provisional (0 of 2) |

Validator run: `validate_sssom.py … --config mapping/set_config.main.yaml` → conformance errors 0, total errors 0,
3 warnings (expected: TODO in `creator_label`; RDA minimum-metadata author and reviewer missing until people sign).
sssom-py was not run (owner: not installed, don't install).

Positive rows: 47 (`narrowMatch` 40, `exactMatch` 4, `broadMatch` 2, `closeMatch` 1); dispositions: 46 conditional,
1 direct. No-match rows: 39 source properties without a target; 3 target fields `external` (symbiont,
barcoding_center, depth); no `gap`.

Mandatory fields (all **conditional**): organism_part (anatomicalStructure, then anatomicalSystem; broadMatch),
lifestage (developmentalStage; closeMatch), sex (sex; exactMatch), collected_by (collector; exactMatch),
collecting_institution (collector's affiliation; narrowMatch), collection_date (dateCollected exactMatch, then
dateCreated), geographic_location_country_andor_sea, geographic_location_region_and_locality (locationOfOrigin
components; narrowMatch), habitat (environmentalSystem; exactMatch), project_name (project, then studyTitle;
narrowMatch, submitter confirms the sequencing project). None is `direct`: each needs a name to exist, a list to
be met, event routing or a submitter confirmation.

Open placeholders: participant name, institution and ORCID (Top sheet B3–C5, Mapping C6, set `creator_label`);
licence of the mapping set; source licences still `TODO` for the JSON-LD files, the ENA checklist XML, the SSSOM
schema and the schema.org pages (the pages link https://schema.org/docs/terms.html, which is not pinned).

Review status: **provisional (0 of 2)**. Rows are `semapv:UnspecifiedMatching`, `author_id`/`reviewer_id` empty;
`--promote` was not run.

## The owner's answers I used (from BRIEF.md, not re-asked)
Source scope own + all inherited; strictness level 2; conditional rows asserted; target = the ERC000053 field list
only (no second set for the ENA sample object); inherited × 0.75; no reviewers named; no converter notes; no
sssom-py.

## Calls I made on the owner's behalf (also in `protocol/decisions.md`, D1–D13)
1. **Licence of the set**: none chosen; `https://w3id.org/sssom/license/unspecified`; Pre-mapping C9 = "no".
2. **Set id**: `https://w3id.org/gbh2026/mappings/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv`,
   provisional, unregistered.
3. **Minted target ids**: `ERC000053:<field name>` under the checklist URL + `#`; `object_source`
   `enachecklist:ERC000053`.
4. **Source ids as declared**: BioSample terms https namespace, Sample 0.3 terms http namespace (two prefixes),
   schema.org `http://schema.org/`; differences with the page and real markup left in the row comments.
5. **Project selector conventions K1–K5** (`protocol/conventions.md`): `PropertyValue.propertyID` labels `ToLID`
   and `gal_sample_id`; INSDC/BioSamples URL namespaces for `sample_same_as`; relation kinds of `isPartOf` /
   `hasPart` / `isRelatedTo` and roles of `contributor` / `maintainer` confirmed by the submitter; event routing to
   `original_*`. Rows that rest on them score 0.50–0.60 (weighted 0.375–0.45).
6. **`additionalProperty` not mapped** (generic key/value carrier, no key contract written) → depth, symbiont
   `external`.
7. **Two readings of `locationOfOrigin`** ("originally collected"): literal reading = the collection site of this
   sample → ordinary fields; `original_*` fields only when an earlier origin elsewhere is shown. Same for
   `dateCollected`.
8. `developmentalStage` "when the sample was created" = time of collection.
9. `collectionMethod` → `sample_collection_method` `narrowMatch` (source also covers "conditions").
10. Elevation kept at 0.70 with the WGS 84 vs mean-sea-level caveat.
11. Precedence orders for the fields with several rows (D11).
12. `name`, `description`, `scientificName`, `taxonomicRange` → no-match, pointing at the ENA sample object.
13. Hosting, protocol sharing, feedback plan, maintenance commitment: `deferred`; Maintenance C2 "no mechanism yet",
    C4/C5 "no" (facts, not plans).
14. Source licences: set only where the pinned file states one (BioSchemas page footer CC BY-SA 4.0; ENA XSD headers
    Apache-2.0); the rest stay TODO.
15. `sources/SOURCES.tsv` itself recorded in the manifest as a project file.
16. Snapshot extras: also `protocol/conventions.md` and `protocol/decisions.md`, because row comments and
    transformations cite them.
17. Mapping C8 (time taken): "one AI agent session; duration not measured" (not estimated).

## Unclear or missing in the skill
1. **"Assert" fills nearly every field with low-score conditional rows.** Under "assert" the rubric sends every
   checkable candidate to a positive row, so `isPartOf` feeds 4 fields and `isRelatedTo` 4, each at 0.50, and the
   coverage report shows 38 targets "conditional", the same label as an exactMatch that only needs a name check. The
   report does not separate rows that rest on the definitions from rows that rest on a project convention or a
   submitter confirmation. A column for "selector rows" (or the base score) in the mandatory table would make that
   visible.
2. **How far to go with linked items and generic roles** is not bounded: nothing says when a generic link with a
   submitter-supplied relation kind is too thin to assert. I stopped at the floor (0.50) and wrote it down, but two
   curators could reasonably differ here.
3. **Earlier-event rows with no source evidence at all.** BioSchemas has no property for an earlier origin, so the
   `original_*` rows depend wholly on the submitter. The rubric allows them ("base about 0.60") but does not say
   whether a variant the source can never signal should rather be `external`.
4. **Inventory descriptions of inherited Sample properties** come from the type page (schema.org-style text) and
   sometimes differ from the Sample JSON-LD comments (e.g. `additionalProperty`, `instrument`); the skill does not
   say which wins. I read both.
5. **Checklist cells with no person**: the skill says never invent names but not what to write in the Top sheet
   name/ORCID cells for phases that did happen. I used `TODO: …` (accepted by `--check-only`, but not flagged as
   a warning either, unlike `creator_label`).
6. **Pre-mapping C7 "what type of hosting will be used"** asks for a plan, while the skill says to record only what
   happened. I answered `deferred`.
7. **Licences of sources whose licence is on another, unpinned page** (schema.org pages link a terms page): no rule
   says whether the link counts as checked. Left TODO.
8. **Where to put project conventions**: the rubric points to `protocol/conventions.md` in an example but the
   snapshot command in SKILL.md does not list it as an extra; I added it.
9. Minor: `set_config.template.yaml` requires `object_source` as a CURIE, which needs an extra prefix for the
   checklist's folder; easy once read, but the template's ENA example would help.
10. Environment, not the skill: compound shell commands (`mkdir && cp …`) needed approval here, so some steps were
    run one by one.
