# NOTES — designer's calls and open items

Run: 2026-12-09, non-interactive, offline. Every call made on the use-case owner's behalf is
listed below, plus anything in the skill that was unclear or missing. Owner-stated decisions
(BRIEF.md "Decisions already made") are **not** calls and are not repeated here.

## Calls made on the owner's behalf

1. **Reference validator sssom-py: skipped.** `.venv`/`sssom` were not available and the run is
   offline (installing would need a download the brief forbids). The skill says to *ask the user*;
   nobody could be asked, so I went on with only `validate_sssom.py` (schema-driven SSSOM 1.0
   conformance + project rules; 0 errors) and recorded the answer here. The reference validation
   layer (`sssom validate`) has **not** been run.
2. **Licence: CC-BY-4.0** for the mapping set. The brief does not name one; the checklist cell
   C9/C10 needed an answer, so I chose CC-BY-4.0 (typical for a hackathon deliverable) and
   recorded it in `protocol/checklist_answers.yaml`. The owner can change it; only the metadata
   and one checklist cell are affected.
3. **ENA sample-object core fields: no second set.** The owner's scope is "all ERC000053 fields",
   so the target is bounded to the checklist. The ENA sample object (TAXON_ID, SCIENTIFIC_NAME,
   TITLE, …; `sources/ena_SRA.sample.xsd`) was **not** mapped in this run. The no-match comments
   for `scientificName` and `taxonomicRange` say their values go there instead. If a second set is
   wanted later, `assets/ena_sample_core_fields.tsv` + `xsd_paths.py` are the starting point.
4. **`mapping_set_id`: provisional** `https://w3id.org/gbh2026/2026/biosample-0.2-DRAFT_to_ERC000053`,
   **not registered** (offline; registration needs a w3id mint). Stated in the set comment (7).
5. **Protocol answers the owner left open** (recorded in `protocol/checklist_answers.yaml`, each
   with a note naming the owner as decider): one-off vs maintained → "to be determined later";
   hosting → "Locally" for now (offline run), URL deferred; protocol sharing → "not applicable"
   until hosting; feedback plan → deferred; maintenance commitment → deferred (no mechanism yet);
   all Hosting/Maintenance cells except those already stated.
6. **Top sheet / Mapping participants:** no human exists in this run, so participant
   name/institution/ORCID cells carry the AI agent's identity where a name is expected and
   `deferred` where an ORCID/institution is asked for. No ORCIDs were invented (provenance rules).
7. **Project-written selector conventions** (owner decision 5 authorizes asserting them; the
   conventions themselves are mine, recorded in `protocol/conventions.md`):
   - **C1** `additionalProperty.propertyID` keys: `tolid`, `specimen_id`, `specimen_voucher_id`,
     `proxy_voucher_id`, `proxy_biomaterial_id`, `biomaterial_id`, `culture_or_strain_id`,
     `gal_sample_id` (and the event keys `marine_event_latitude_start`,
     `marine_event_longitude_start` used for the start-point rows). Because C1 is the *only*
     selector for those rows, they are scored 0.50–0.55 (capped at 0.60).
   - **C2** earlier-collection keys (`original_collection_date`, `original_geographic_location`,
     …) feeding the `original_*` fields; rows scored 0.60 (cap).
   - **C3** "an ENA/INSDC-registered sample accession" selector for `isPartOf`/`isRelatedTo` →
     `sample_derived_from`; scored 0.60/0.55 (cap).
   - **C4** date validation rule (real calendar dates + target regex; UTC conversion for offsets;
     fractional seconds → submitter).
   - **C5** the 294-value country/sea list is carried by the checklist XML itself → local
     validation → `conditional`, not `lookup`.
8. **Rows where the rubric leaves judgment:**
   - `locationOfOrigin → latitude_start/longitude_start` (0.75, relatedMatch): asserted on the
     ground that for a single-point collection the origin is the event start; the per-value event
     check is stated in `value_transformation`. The owner's decision 5 (assert stateable,
     checkable conditions) covers this; the start-point convention is C1's event keys, which act
     as the lower-precedence alternative.
   - `submitter → sample_coordinator_affiliation` (closeMatch 0.7): the registrar is the natural
     coordinator of the submission, but the roles are not definitionally the same and the target's
     "Institute Name, Institute Address" form is often not in the source.
   - `collector → collecting_institution` (relatedMatch 0.75): component extraction
     (the institution inside a Person/Organization collector).
   - `sex` and `environmentalSystem` are `conditional` (not `direct`) because the source range
     includes URL, which a text target cannot store; the failure path is in
     `value_transformation`. `collectionMethod → sample_collection_method` is the set's single
     `direct` row.
   - `sex → sex` base 0.90: the only row with no documented caveat (same concept, Text on both
     sides, no stated failure path in the definitions).
9. **Review: provisional (0 of 2).** No independent reviewer in this run (brief), so
   `review/review_record.md` and the Review sheet are `deferred`/pending. The set must not be
   treated as final until two independent assessments exist.
10. **Versions:** `mapping_set_version 0.1.0`, `protocol_version 1.0`; `mapping_date 2026-12-09`
    (the run date; sources were retrieved 2026-12-08 per `sources/SOURCES.tsv`).
11. **`ena:` CURIE prefix** (`https://www.ebi.ac.uk/ena/browser/`) was minted so
    `object_source` could be a CURIE (`ena:ERC000053`), as the SSSOM schema requires; the
    target-field prefix `ERC000053:` is a separate project-minted namespace (documented in set
    comment 3).
12. **`subject_type: rdf property`** was put in the set header (the template suggests it); it
    is propagatable and no row overrides it.

## Things in the skill that were unclear or missing

- **Ask-vs-call.** `SKILL.md`/`process.md` say to *ask* about strictness and conditional rows and
  to *ask the user* about installing sssom-py. The brief says nobody answers; I resolved both by
  using the owner's brief decisions where given (strictness 2, assert selectors) and recording my
  own call otherwise (sssom-py skipped). The skill could say this explicitly for non-interactive
  runs.
- **Disposition when a type can fail.** The rubric's `direct` = "unconditional copies or
  re-formatting", but `direct`'s examples of *conditional* include "a value outside the declared
  range". A text property whose range also allows URL (a value a text target cannot store) is a
  borderline case; I treated any stated failure path as `conditional` (see call 8). The rubric
  does not settle this.
- **`object_source` for a checklist with no IRI.** The template shows `object_source` as a CURIE
  ("must be a CURIE, not a URL"), but a checklist like ERC000053 has no natural IRI; the skill
  does not say which prefix to mint. I minted `ena:` (call 11) — a documented, repeatable choice
  would be useful.
- **Coverage report phrasing.** `coverage_report.py` counts a target by its best positive row; a
  target with only `joint` rows would be rated by the weakest. That matches the rubric, but the
  report itself does not show the per-row statuses a reviewer would want; the curation TSV is the
  source of truth.
- **Checklist dump.** `fill_checklist.py --dump` prints dropdown values but they are visually easy
  to miss (a tab + the list after the cell ref); the `references/checklist_questions.md` file is
  the reliable description of the exact dropdown text.
- **Snapshot of pre-version changes.** Snapshots are immutable and refuse to overwrite. I changed
  two dispositions *within* the same (unpublished) 0.1.0 before any release, so I removed the
  first 0.1.0 snapshot and re-snapshotted. If 0.1.0 had been published, the correct move would
  have been a 0.1.1 bump *before* rebuilding (minor route). Noting it so the snapshot dir is not
  mistaken for a published state.

## Open TODO placeholders (visible in the validator warnings, by design)

- `creator_label`: "TODO: participant name (add creator_id with an ORCID once a human signs)"
- RDA T-Rec 2.1 `author` and `reviewer` elements missing — until a human curates/reviews
  (`build_sssom.py --promote` is the intended path, with real ORCIDs and a review record).

## Where the required outputs live

| Output | Location |
|---|---|
| Curation TSV | `mapping/curation.main.tsv` (generator: `mapping/gen_curation.py`) |
| Built SSSOM | `mapping/biosample-0.2-DRAFT_to_ERC000053.sssom.tsv` (98 rows: 36 positive, 62 no-match) |
| Validator run | `validate_sssom.py … --config mapping/set_config.main.yaml` → 0 errors, 3 expected warnings (exit 0) |
| Coverage report | `mapping/coverage_report.md` |
| Worked example | `mapping/worked_example.md` (one success, one failing record) |
| Set config | `mapping/set_config.main.yaml` |
| Checklists | `protocol/checklist_answers.yaml`, `protocol/GBH2026-mapping-checklist-filled.xlsx`, `protocol/protocol.md` |
| Snapshot (self-contained, rebuilds byte-identical) | `mapping/versions/0.1.0/` |
| Protocol docs | `protocol/use_case.md`, `protocol/prior_art.md`, `protocol/conventions.md` |
| Review (pending) | `review/review_record.md` |
| Source pins | `sources/manifest.tsv` (`manifest.py check` → OK) |

## Final verification performed

- Build + `validate_sssom.py` (conformance + project rules): 0 errors, exit 0.
- Inventories vs sources: 60 source properties (7 BioSample own; 5 BioChemEntity, 37 Sample,
  11 Thing inherited) = the type page's full roster; 42 target fields = all `<FIELD>` elements of
  `ENA_ERC000053.xml`.
- Every entity on both sides has exactly one decision; no entity is both mapped and no-matched.
- Snapshot 0.1.0 copied to a temp dir, rebuilt from its own config, output `cmp`-identical.
- Filled workbook regenerated and read back (answers present); `--check-only` passes.
- `manifest.py check sources/manifest.tsv`: OK.
