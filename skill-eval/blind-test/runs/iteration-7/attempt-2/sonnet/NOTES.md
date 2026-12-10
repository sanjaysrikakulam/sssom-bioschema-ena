# NOTES

Run: skill `sssom-crosswalk-mapping`, BioSchemas BioSample 0.2-DRAFT → ENA ERC000053. Offline, nothing downloaded.
Nobody could be asked, so every call below is mine (an AI agent's), not the owner's. Full questions with options:
`protocol/owner_questions.md`.

## Result
- Inventories: 60 source properties (7 own, 5 BioChemEntity, 37 Sample, 11 Thing); 42 target fields (10 mandatory,
  3 recommended, 29 optional).
- `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv`: 91 rows. Positive: 6 exact, 2 broad, 1 close,
  33 narrow, 1 related. No-match: 44 source properties, 4 target fields (3 external, 1 gap).
- `validate_sssom.py`: exit 0, 0 errors, 3 expected warnings (TODO creator, no author, no reviewer). sssom-py not
  installed (owner), so `sssom validate` was not run.
- All 10 mandatory target fields have a positive (conditional) row. Coverage: `mapping/coverage_report.md`.
- Snapshot `mapping/versions/0.1.0/` rebuilt in a temp dir: byte-identical (`cmp`). Source manifest checks OK.
- Workbook: `protocol/GBH2026-mapping-checklist-filled.xlsx`, `protocol/protocol.md`, answers in
  `protocol/checklist_answers.yaml` (`--check-only` OK, read back).
- Provenance: rows are `semapv:UnspecifiedMatching`; no author/reviewer; review provisional (0 of 2)
  (`review/review_record.md`). No names, ORCIDs or review outcomes were invented (TODO placeholders).

## Calls I made for the owner
- Licence: unspecified; set id provisional; target ids minted as `ERC000053:<field>` (Q1, Q2).
- Project conventions written under "assert" (`protocol/conventions.md`, capped at 0.60): typed identifiers, generic
  link `isRelatedTo`, generic role `contributor`, start/end from `GeoShape.line`, event routing (Q3, Q4, Q5, Q8).
- `locationOfOrigin`/`dateCollected` default to the ordinary fields; `original_*` only on confirmation (Q4).
- `studyTitle → project_name` as relatedMatch (Q6). Predicate calls at level 2 (Q7).
- `depth` is `gap`; `symbiont`, `gal`, `barcoding_center` are `external` (Q9).
- Checklist: Pre-mapping C20 "automated" (an AI drafted all rows); C13/C15 "yes"; hosting, licence URL, feedback
  plan, reviewers, hosting/maintenance phases `deferred` or "no" with notes naming who decides.
- Time taken (Mapping C8) not measured: `deferred`.

## Unclear or missing in the skill
- The skill allows only one row per subject–object pair, so alternative paths of one property (e.g.
  `Place.address` vs `Text`) have to go into one `value_transformation`.
- Joint semantics: I used `joint` for affiliation rows tied to a name row, while the name row is `alone`. The rubric
  does not say if the name row should then also be `joint`.
- The Top sheet needs a note for every `deferred` cell, which gives many repetitive notes; the checklist guidance
  does not say how to handle a whole not-yet-done phase column.
- No-match rows for sources have an empty `base_confidence`; the template does not say so, I followed the builder.
- The sources folder has no pin for the INSDC accession namespaces (BioSamples/ENA URLs) used for `sameAs →
  sample_same_as`; the row says "namespace not pinned".
- `bioschemas_Sample_type_v0.3-DRAFT.jsonld` was used for inherited ranges although the page is BioSample 0.2-DRAFT;
  the BioSchemas page and the JSON-LD may refer to different Sample versions (the extractor recorded ranges from both).
- The brief's list of nested types includes Taxon, Country, AdministrativeArea, AnatomicalStructure,
  AnatomicalSystem, which I checked only where a row needed them; Taxon is not used (taxonomic fields are in the ENA
  sample object, out of scope).
