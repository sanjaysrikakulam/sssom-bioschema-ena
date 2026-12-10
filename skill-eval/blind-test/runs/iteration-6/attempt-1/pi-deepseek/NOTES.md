# Notes: designer's calls and skill issues

The owner's answers are in `BRIEF.md`: source scope = own + inherited BioSample properties; strictness level 2;
conditional rows asserted; target = ERC000053 field list only (no second set); inherited weight 0.75; no reviewers
named; no converter notes; do not install sssom-py. Those are recorded as the owner's answers, not as my calls.

Nobody was available to answer questions, so the calls below are mine. They are listed for the owner to check.

## Environment and tooling

- **Interpreter.** The default `python3` does not have PyYAML (`python3 -I -c "import yaml"` fails). The skill's
  process says to use another local interpreter that has it; I used `/usr/bin/python3 -I` throughout. No package was
  downloaded or installed.
- **Reference validator.** `sssom` / `.venv/bin/sssom` is not installed, and the owner said not to install it. Only
  `validate_sssom.py` was run. It reports 0 errors; the 3 warnings are the expected TODO creator, missing author and
  missing reviewer warnings.
- **Date.** All work is dated 2026-12-10 (the system date); the sources were retrieved 2026-12-08/09.

## Pre-mapping calls

- **Existing mappings.** No crosswalk was supplied and no web search was possible offline. I recorded the status as
  `unknown`, not "none". See `protocol/prior_art.md`.
- **Licence.** The owner gave no licence. I used
  `https://w3id.org/sssom/license/unspecified` in the set and recorded Pre-mapping C9 as `"no"` with a note that the
  owner decides. The mapping set is therefore not licensed for reuse yet.
- **Hosting / maintenance.** Nothing is published. I recorded hosting as `"Locally"` (the files are in this folder)
  and left review/hosting/maintenance dates and approvals `deferred` with notes. Maintenance C3 is
  `"no committment"` because no owner has committed.
- **Participant name / institution / ORCID.** No human is named in `BRIEF.md`; I did not invent one. Top sheet
  name/institution/ORCID cells are `deferred` with notes. The role cells say the work was AI-assisted.
- **Manual/automated (Pre-mapping C20).** The dropdown's `manual` and `automated` do not describe LLM-assisted
  semantic curation plus a deterministic build, so I answered `"other"` and explained it. This is a designer's
  call.
- **Protocol sharing.** I recorded `"in a specific resource"` pointing at `protocol/protocol.md` and the filled
  workbook; no external sharing has happened.
- **Set identifier.** `mapping_set_id` is a provisional w3id path
  (`https://w3id.org/gbh2026/sssom/bioschemas-biosample-0.2-draft_to_ena-erc000053`) and is not registered. The set
  comment says so.

## Mapping calls

- **Strictness level 2.** Applied the level-2 test: same concept plus value type/representation-only conversion is
  `exactMatch`, with a "Level 2 exactMatch:" note when the value type differs. Free text → a controlled list is
  `closeMatch`; a component is `narrowMatch`; a target that includes more kinds than the source is `broadMatch`.
- **`anatomicalStructure` → `organism_part` is `broadMatch`, not exact.** The target says "part of organism's anatomy
  or substance ... excludes cells"; the source says "organ or tissues". The target admits substance as well, so it is
  broader. The source property is own BioSample, so no 0.75 weighting.
- **`developmentalStage` → `lifestage` is `closeMatch`.** The target is a 23-value list; the source is
  Text/QuantitativeValue/DefinedTerm. An age has to be assigned to a stage class, which can lose meaning.
- **`sex` is `exactMatch` but `conditional`.** The target text is copied, but a DefinedTerm/URL must be written as its
  name/label and may lack one.
- **Location component rows.** `locationOfOrigin` feeds latitude, longitude, region+locality, country/sea and
  elevation as separate `narrowMatch` rows. The nested `Place`, `GeoCoordinates` and `PostalAddress` definitions pin
  the paths. The source value may be Text, in which case there is no coordinate/address; hence conditional.
- **`geographic_location_country_andor_sea` is `narrowMatch`, not `closeMatch`.** The country is a component of the
  source location, and the ordered tests put a component (test 3) before the overlapping-value-set test (test 5).
  The 2-letter code → name conversion is a lookup within the target's own 294-value list.
- **`project_name` has two alternative rows.** `project` (ResearchProject) is written as its name with precedence 1;
  `studyTitle` is the fallback with precedence 2. Both are `exactMatch` at level 2. ENA calls a study a project.
- **`collected_by` and `collecting_institution` both come from `collector`.** The first takes the collector's name
  (object → name, exact). The second takes the institution the collector belongs to: `Person.affiliation` when the
  collector is a Person, or the Organization's own name/address when the collector is an Organization. That is a
  type/role selection, so `narrowMatch`, and it is conditional on the affiliation/address being present.
- **Generic links were asserted only with an explicit selector.** The owner chose "assert".
  - `schema:sameAs` → `sample_same_as`: `narrowMatch` 0.60, only for an INSDC sample URL from which an accession can
    be extracted. A generic identity URL to Wikipedia, for example, feeds nothing.
  - `isRelatedTo` → `relationship`: `narrowMatch` 0.50, only when the linked item is another sample and the record
    states the relationship kind (parental, child, sibling, other). The JSON-LD range includes `Sample` (the HTML page
    lists only CreativeWork/ImageObject/URL/Text); the builder records that range conflict. I used the machine-readable
    range as the declaration and the record's own wording as the relation-kind selector.
  - `isPartOf` → `sample_derived_from`: `narrowMatch` 0.50, only when the linked sample is the parental material the
    submitter confirms. A part-of link to a collection or publication feeds nothing.
  These are the rows most likely to need an owner/reviewer decision; the scores are deliberately at the floor.
- **Start/end and original/earlier-event fields are `external`.** BioSample has one location and one collection date,
  not an ordered sampling path and not a separate earlier collection event. I did not route a single ordinary value
  to both ordinary and original fields. If a reviewer wants earlier-event rows, the submitter must first confirm the
  earlier event; the no-match comments name the candidates (`locationOfOrigin`, `dateCollected`).
- **All target no-match rows are `external`, none `gap`.** Every ERC000053 field without a positive row has a known
  outside origin (the submitter, another INSDC record, a collection/institution, or the sampling-event record). If a
  reviewer considers any origin unresolved, that row can be reclassified without changing the mapping.
- **Generic carriers were not mapped to every field.** `additionalProperty` stays a transport no-match row; so do
  `identifier`, `alternateIdentifier`, `hasPart`, `isRelatedTo` (other than the selected relationship), and the
  unused parts of `locationOfOrigin`. The no-match comments name the candidate where relevant.
- **Source properties outside the target scope.** `scientificName`/`taxonomicRange` are not in ERC000053; their
  no-match comments say they belong in the ENA sample object (`SCIENTIFIC_NAME`, `TAXON_ID`), which the owner put out
  of scope. The same applies to `studyID`.
- **Target prefix.** ERC000053 fields have no term IRIs. I minted `ERC000053:<FIELD_NAME>` under
  `https://www.ebi.ac.uk/ena/browser/api/xml/ERC000053#`, and used `ena:ERC000053` for `object_source`. The set
  comment says the prefix is project-minted.
- **No converter notes / test records.** The owner did not want them. Value handling (multiple values, formats,
  fallbacks) is therefore not documented here beyond `value_transformation`.

## Version 0.1.1 self-correction

The self-check found that `project_name` is **multiple-valued** in ERC000053, not single-valued. The first draft
(0.1.0 snapshot) said "the target is single-valued" in the two `project_name` rows. I corrected the
`value_transformation` text, bumped `mapping_set_version` and `protocol_version` to 0.1.1 before rebuilding, and kept
the 0.1.0 snapshot as history. The difference report is
`mapping/comparison/0.1.0_vs_0.1.1/main.diff.md`. No review outcome caused this bump; it is a pre-review
self-correction.

## Version 0.1.2 path correction

The live checklist answers' hosting/document-location cells still pointed at the 0.1.0 snapshot after the 0.1.1
correction. I updated them to the latest snapshot, bumped `mapping_set_version` and `protocol_version` to 0.1.2, and
re-snapshotted. The mapping rows are unchanged from 0.1.1; the difference is the version/paths. The comparison report
is `mapping/comparison/0.1.1_vs_0.1.2/main.diff.md`.

## Review / provenance calls

- **No promotion.** Rows are `semapv:UnspecifiedMatching` with empty `author_id`/`reviewer_id`. No human curator or
  reviewer is named, so `--promote` was not run. `review/review_record.md` says provisional (0 of 2); the AI
  self-check in it counts as 0.
- **No fake names, ORCIDs or review outcomes.** The checklist uses `deferred` + notes where a person or decision is
  missing.

## Things in the skill that were unclear or missing

1. **Interpreter mismatch.** `SKILL.md` says scripts run with `python3 -I`, but in this environment `python3` lacks
   PyYAML. `references/process.md` has the fallback (use `/usr/bin/python3`), so this was resolvable, but the
   top-level skill could say it explicitly.
2. **Snapshot "rebuild check".** `snapshot.py`'s docstring says it performs a rebuild check, but the code only copies
   files; the rebuild/`cmp` is left to the operator. I did it manually. The skill's "Before you report done" section
   does say to do it, so this is only a docstring/code mismatch.
3. **Top-sheet participant cells.** The workbook requires a participant name, institution and ORCID/ROR for every
   phase, but a no-owner/offline run has none. `deferred` + note works, but the skill does not say what to put in the
   role cells; I used factual AI-assistant/review-pending text.
4. **Pre-mapping C20.** The dropdown has `manual`, `automated`, `human-in-the-loop`, `specific tool`, `other`. None
   exactly describes "LLM drafted, deterministic builder, no human yet"; I used `other` with a note.
5. **YAML and `#` in a single-quoted scalar.** Putting `'#'` inside a single-quoted YAML scalar produced `''#''` in
   the output. I reworded it; a warning in the template would help.
6. **`isRelatedTo` / `isPartOf` ranges disagree between the HTML page and the JSON-LD.** The builder records the range
   note, but the skill does not say which one to use when a positive row depends on the difference. I used the
   machine-readable JSON-LD range (includes `Sample`) and made the relation kind a selector; a reviewer should check
   that choice.
7. **`coverage_report.py` wording.** The last column is headed "Submitter must still supply / note" but for positive
   rows it prints `value_transformation`, not a submitter note. Not a correctness issue, but the heading is
   misleading.
8. **No supplied definition page for `Thing`/`CreativeWork`/`ImageObject`.** I avoided positive rows that depend on
   those definitions alone. The paths I used go through pinned `Person`, `Organization`, `Place`, `GeoCoordinates`,
   `PostalAddress`, `Country`, `ResearchProject`, `PropertyValue`, `QuantitativeValue`, `AnatomicalStructure` and the
   BioSample/Sample JSON-LD. The `Sample` type is pinned by its JSON-LD (no HTML page supplied).
