# NOTES — calls, deviations and open items

Project: BioSchemas `BioSample` 0.2-DRAFT → ENA sample checklist ERC000053, SSSOM 1.0.0.
Run: 2026-12-09, non-interactive, offline, Python `/usr/bin/python3 -I` (the default `python3` here has no PyYAML).

## Deliverables

| Path | What |
|---|---|
| `inventory/source_properties.tsv` | 60 BioSchemas properties (7 BioSample own, 5 BioChemEntity, 37 Sample 0.3-DRAFT, 11 Thing) |
| `inventory/target_fields.tsv` | 42 ERC000053 fields (10 mandatory, 3 recommended, 29 optional) |
| `mapping/curation.main.tsv` | 89 curation rows (34 positive, 43 source no-match, 12 target external) |
| `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` | built set, version **0.1.2**, 89 rows |
| `mapping/coverage_report.md` | per-field status, mandatory/recommended table, unmapped sources |
| `mapping/worked_example.md` | one passing and one failing record with the row behind each value |
| `mapping/test_records.tsv` | 53 expected-value lines covering 10 patterns |
| `mapping/set_config.main.yaml` | set config (metadata, weighting 0.75, coverage rules) |
| `mapping/versions/0.1.0/`, `0.1.1/`, `0.1.2/` | immutable snapshots (0.1.2 is the current one) |
| `mapping/comparison/0.1.0_vs_0.1.1/`, `0.1.1_vs_0.1.2/` | Markdown + CSV diffs between versions |
| `protocol/checklist_answers.yaml`, `protocol/protocol.md`, `protocol/GBH2026-mapping-checklist-filled.xlsx` | GBH2026 checklist answers, generated protocol, filled workbook |
| `protocol/use_case.md`, `protocol/prior_art.md`, `protocol/conventions.md` | use case, prior art, project-written conventions C1–C9 |
| `sources/manifest.tsv` | sha256, URL and retrieval date of every source (licences left `TODO`) |
| `review/review_record.md`, `review/mapping-review-01-prompt.md` | review **pending**, prompt ready for an independent reviewer |

Validator: `validate_sssom.py … --config …` → 0 conformance errors, 0 project errors, 3 expected warnings
(TODO creator label; RDA FAIR minimum metadata missing author and reviewer, deliberately not faked).
`sssom-py` was **not** run: it is not installed and the brief forbids network access.

## Calls made on the owner's behalf

The brief settled scope, confidence rules, strictness level (2), format, conditional rows (assert), predicates,
generic roles/relations and locations. These were the remaining calls; each is recorded as the curator's in the
protocol/rows, not as the owner's.

1. **sssom-py not run.** The skill says to ask; nobody could be asked. Only `validate_sssom.py` was used.
   `scripts/setup_sssom_py.sh` was not run (offline).
2. **Target scope stays the ERC000053 field list.** The brief says "all ERC000053 fields", so no second set was
   built for the ENA sample-object fields (`TAXON_ID`, `SCIENTIFIC_NAME`, `TITLE`, `DESCRIPTION`, `alias`). The
   no-match comments for `scientificName`, `taxonomicRange`, `name`, `description` name those fields instead.
3. **Licence: CC BY 4.0**, provisional, for the mapping output. The owner has not decided; this is recorded in
   Pre-mapping C9/C10 with a note and in the set header (comment point 7).
4. **Review status: provisional (0 of 2).** No reviewer available. Review/Hosting/Maintenance answers are
   `deferred` with notes naming who decides. No name, ORCID or review outcome was invented. `--promote` was not
   run.
5. **Interpreter:** `/usr/bin/python3 -I` (PyYAML 6.0.1); the default `python3 -I` has no `yaml`.
6. **Versions 0.1.1 and 0.1.2.** Two rounds of self-check fixes, each with the version bumped before the
   rebuild, a re-validation, a new snapshot and a comparison report:
   - **0.1.1** — six single-row targets were labelled `alternative` instead of `alone` (`collected_by`,
     `original_collection_date`, `original_geographic_location`, `sample_derived_from`, `sample_symbiont_of`,
     `tolid`); the `joint` rows did not name their partner rows inside `value_transformation`; the country/sea
     list has **294** entries, not 293. (`mapping/comparison/0.1.0_vs_0.1.1/`; 14 values changed, no rows
     added/removed.)
   - **0.1.2** — `collectionMethod → sample_collection_method` was downgraded from `exactMatch` to
     `narrowMatch` (the target takes the method part of the source's "conditions and methods of acquisition"),
     base 0.85 → 0.75, disposition `conditional`, with a condition for condition-only values; the `habitat`
     comment now explains why the target's looser "location of the sample material" wording still records a
     habitat (it asks for EnvO terms); the `studyID` no-match comment was corrected (a study accession is a
     submission-level property, not a sample-object field). (`mapping/comparison/0.1.1_vs_0.1.2/`; 8 values
     changed, no rows added/removed.)

### Mapping judgements that were mine (the rubric allowed more than one reading)

- `anatomicalStructure` and `anatomicalSystem` → `organism_part` are **`broadMatch`** (the target also admits
  substances and excludes cells, so it is wider), with the organ/tissue row preferred. `exactMatch` would
  overclaim.
- `studyTitle` → `project_name` is `exactMatch` (title vs name is wording, and in INSDC a study is the project);
  `project.name` (a component of the Project object) is `narrowMatch` and second in precedence. This rests on the
  INSDC study = project convention, which is not stated in either definition; base 0.80 and the comment say so.
- `collecting_institution` is taken from the same chosen collector agent (affiliation / organization address) and
  is `joint` with `collected_by`; a missing affiliation goes to the submitter, never to another agent.
- `sample_coordinator`, `sample_coordinator_affiliation` (from `submitter`) and `gal` (from `maintainer`) are
  role selectors: asserted with base 0.55/0.55/0.50 because the owner chose "assert".
- `specimen_id` (from `identifier`, `alternateIdentifier`) and `tolid` (from `identifier`) are identifier
  selectors per C4, base 0.50/0.55, all ≤ the 0.60 cap.
- Relation rows come from `isRelatedTo` and `sameAs` only; `hasPart`/`isPartOf` have the same generic "related
  items" description, so routing them too would duplicate three claims × three targets for no extra evidence.
  They are no-match rows whose comments say so. A reviewer may prefer explicit rows for them; that is a
  deliberate, documented choice, not an omission.
- Start/end positions are asserted from `Place.geo → GeoShape.line` under C2 (base 0.55, joint, order confirmed).
  The alternative would have been to leave the four fields `external`; the owner's decision 5 (assert selectors)
  and decision 8 (ordered line only) together point at the conditional row.
- `additionalProperty` is **not** used as a transport: it stays a no-match row (C9), and the external comments
  name it as the fallback with the key a provider would have to agree.
- `collectionMethod` → `sample_collection_method` is `narrowMatch`, not `exactMatch`: the source records
  "conditions **and** methods of acquisition" and the target only the method, so the target takes a kind of what
  the source records; a condition-only value (a permit, an access statement) goes to the submitter.
- `environmentalSystem` → `habitat` stays `exactMatch`: the target's looser "description of the location of the
  sample material" wording still asks for EnvO terms and records the same habitat; a value that is only a
  geographic place belongs to the geographic_location_* rows, not here.
- `itemLocation`, `locationCreated`, `sampleType`, `sampleProcess`, `depth` etc. are no-match/external, with the
  owner's decisions 8 and 9 applied literally.

## Things in the sources worth knowing

- **ERC000053 `collection_date` / `original_collection_date` regex rejects its own example.** The description
  gives `2008-01-23T19:23:10+00:00` but the regex allows only `([+-][0-9]{1,2})?` (no `+hh:mm`) and no fractional
  seconds. The rows convert an offset to the same instant in UTC/Z and send fractional seconds to the submitter.
- The checklist XML has **no version number**; it is pinned by retrieval date + sha256 (`object_source_version`).
- Counts read from the XML: 294 country/sea values, 55 GAL values, 23 lifestage values, 2 symbiont values.
- Range conflicts recorded by the extractor: `scientificName` (JSON-LD `Text|DefinedTerm` vs page
  `DefinedTerm|Text|TaxonName`), `associatedPhenotype` (Phenotype prefix spelling), `keywords` (JSON-LD
  `Text|URL|DefinedTerm` vs page `Text`), `instrument`, `environmentalSystem`, `sampleType`, `sampleProcess`,
  `isRelatedTo`/`hasPart`/`isPartOf` (JSON-LD adds `Sample`), `alternateIdentifier` (`Text|URL|PropertyValue` vs
  `Text`). The builder writes these into the row comments.
- The `Sample` JSON-LD declares its properties in the **http** scheme of the BioSchemas draft namespace
  (`http://discovery.biothings.io/ns/bioschemastypesdrafts/…`) while `BioSample`'s JSON-LD uses **https**; markup
  with `"@context": "https://schema.org"` expands to `http://schema.org/…`. Both prefixes are in `curie_map`
  (`bioschemastypesdrafts`, `bioschemastypesdraftshttp`) and the builder adds identity notes.
- ENA checklist attributes have no per-term IRIs: target ids are minted as `ERC000053:<FIELD/NAME>` (prefix
  `ERC000053`, namespace `https://www.ebi.ac.uk/ena/browser/view/ERC000053#`), the label is the ENA attribute TAG.
  This is stated in the set comment.
- `GeoShape.line` points are "latitude/longitude pairs" separated by whitespace (schema.org V30.1, pinned),
  which is what the ordered-path rows and the test record `O1` use.

## Where I had to interpret or fill gaps in the skill

1. **Review record vs first snapshot.** The skill's snapshot command lists `review/review_record.md` as an extra
   "once that record exists", but phase 4 creates it *after* the phase-3 snapshot. I snapshotted 0.1.1 with the
   pending review record and the prepared prompt, and the live record names the same version.
2. **Snapshots keep their own protocol copy.** The first 0.1.x snapshot copies of
   `protocol/checklist_answers.yaml` carry the note wording of the moment they were taken (0.1.0's copy names
   0.1.0, 0.1.1's names 0.1.0 in one note because the note was corrected afterwards). Snapshots are immutable,
   so they were not edited; the current snapshot 0.1.2 and the live workbook/`protocol/protocol.md` agree. The
   mapping output is unaffected — each snapshot rebuilds byte-identically.
3. **Test-record patterns.** `assets/test_records.template.tsv` lists `component | typed-id | earlier-event |
   ordered-path | role | relation | lookup | precedence | exclusion`. A plain unconditional copy is not in that
   list, so the simple copies (sex, habitat, …) are labelled `alone` (the combination value). Everything else uses
   the listed labels.
4. **Checklist C20 (manual/automated).** None of the dropdown values describes LLM-drafted rows that no human has
   checked; I answered `other` with a note rather than claiming `human-in-the-loop`.
5. **Checklist Pre-mapping C4 (existing mappings).** Offline, no registry search was possible, so `unknown` (not
   `no`), with `protocol/prior_art.md` explaining what was and was not checked.
6. **Top-sheet people cells.** The framework assumes a named participant with an ORCID; no human is named here, so
   those cells are `deferred` with notes instead of a placeholder name, and the set header keeps
   `creator_label: "TODO: participant name …"` (the validator warns, as intended).
7. **Coverage report notes column.** For target fields with positive rows the report prints the
   `value_transformation` text (the row comments are not shown); that is the script's design, not a missing
   comment.
8. **`external` vs `gap`.** All 12 undecided target fields have a known origin (the submitter), so they are
   `external`; no `gap` rows were needed.
9. **Subject type.** `subject_type: rdf property` is set for real subject rows only; the builder leaves it empty
   on the `sssom:NoTermFound` sentinel rows, as the skill warns.

## Set-header details

- `mapping_tool_version: 0.1.0` is the version of the **tooling run** (the skill's scripts), not the mapping set
  version; `mapping_set_version` is 0.1.2.
- `mapping_set_id` points at `/0.1.2` and is provisional (not registered with w3id).
- No-match rows carry `subject_type` only when the subject is a real property (the builder leaves the
  `sssom:NoTermFound` sentinel untyped).

## Open items (for the use-case owner / a human curator)

1. Independent review (two assessments) — the set is **provisional (0 of 2)**. Prompt: `review/mapping-review-01-prompt.md`.
2. Real curator and reviewer names/ORCIDs, then `build_sssom.py … --promote` (after a human checks every row).
3. Confirm the licence (CC BY 4.0 was the curator's provisional choice) and decide hosting/publication.
4. Decide maintenance commitment and feedback mechanism.
5. Source licences in `sources/manifest.tsv` are `TODO` (checked by neither the brief nor this run).
6. `sssom-py` validation and, if wanted, a LinkML-Map executable conversion of `value_transformation`.
7. The generic link properties `hasPart`/`isPartOf` are not routed (see above); if a reviewer wants them, they
   would be alternative rows to `sample_same_as`/`sample_derived_from`/`sample_symbiont_of` at the same 0.50.
