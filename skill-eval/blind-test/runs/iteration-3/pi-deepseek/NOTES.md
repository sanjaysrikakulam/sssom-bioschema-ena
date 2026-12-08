# NOTES: calls made, open items, and what was unclear in the skill

Run: 2026-12-08, offline (nothing downloaded), one AI agent (pi coding agent, model
`blablador/deepseek-v4.1-flash-at-hzdr`, provider `bifrost`), no human in the loop.
Interpreter: `/usr/bin/python3 -I` (the default `python3 -I` has no PyYAML; `/usr/bin/python3` has 6.0.1, so it was used
throughout, as `references/process.md` allows).

## 1. What was produced

| Path | What |
|---|---|
| `sources/manifest.tsv` | sha256 + URL + retrieval date for all 7 source files (licence still `TODO`, see §4) |
| `inventory/source_properties.all.tsv` | full source roster extracted by `extract_bioschemas_type.py`: **60 properties** (7 BioSample, 5 BioChemEntity, 37 Sample, 11 Thing) |
| `inventory/source_properties.tsv` | the in-scope source inventory (identical: the owner's scope is the whole type) |
| `inventory/target_fields.tsv` | target roster extracted by `extract_ena_checklist.py`: **42 fields**, 15 groups (10 mandatory, 3 recommended, 29 optional) |
| `mapping/prefixes.yaml` | prefix map used by the extractor (keeps the http/https draft-namespace split) |
| `mapping/curation.main.tsv` | 90 curated rows: 18 positive, 46 source no-match, 26 target external |
| `mapping/set_config.main.yaml` | set config (weighting 0.75, coverage required, three SKOS predicates, extension definitions) |
| `mapping/bioschemas-biosample0.2draft_to_erc000053.sssom.tsv` | the built set, `mapping_set_version` 0.1.1 |
| `mapping/validation.log` | the validator run: **0 conformance errors, 0 total errors, 3 warnings** (all expected, see §5) |
| `mapping/coverage_report.md` | per-target status; all 10 mandatory fields have a candidate row |
| `mapping/worked_example.md` | one succeeding and one failing record, field by field |
| `mapping/versions/0.1.0/`, `mapping/versions/0.1.1/` | immutable snapshots (inputs + outputs + report + example + answers + review record + validation log) |
| `mapping/comparison/0.1.0_vs_0.1.1/main.diff.md` | diff of the two snapshots: metadata only, 0 changed rows |
| `protocol/use_case.md`, `protocol/prior_art.md` | protocol and prior art |
| `protocol/checklist_answers.yaml` | all 81 checklist answer cells (+ notes), `--check-only` passes |
| `protocol/GBH2026-mapping-checklist-filled.xlsx`, `protocol/protocol.md` | the filled workbook and its Markdown rendering |
| `review/mapping-review-01-prompt.md` | the adversarial review prompt, filled in, **not run** |
| `review/review_record.md` | review status: pending, provisional (0 of 2) |

Result summary: **7 `skos:exactMatch`, 1 `skos:closeMatch`, 10 `skos:relatedMatch`**, 46 unmapped source properties,
26 target fields left to the submitter. Of the 13 mandatory or recommended targets, 12 have a conditional or direct
candidate row and 1 (`specimen_voucher`, recommended) is external. Every mandatory field has a candidate:
organism part, lifestage, project name, collected_by, collection date, latitude, longitude, region and locality,
habitat, sex, country and/or sea, collecting institution.

## 2. Calls I made on the owner's behalf

The brief says nobody can be asked, so these are my calls, recorded as mine (not the owner's), also listed in
`protocol/use_case.md` §"The agent's calls". They need the owner's check.

1. **Target scope: the checklist only.** The brief's scope is "all ERC000053 fields", so I did not build a second
   set for the ENA *sample object* fields (`TAXON_ID`, `SCIENTIFIC_NAME`, `COMMON_NAME`, `TITLE`, `DESCRIPTION`,
   `@alias`). Values that belong there (`scientificName`, `name`, `description`, `taxonomicRange`, …) carry a
   no-match row that says where they go and that a second set is the place to map them. This is the skill's
   "if the scope is bounded, say where such values go instead" branch.
2. **Predicate set:** only `exactMatch`, `closeMatch`, `relatedMatch` were needed. No `broadMatch`/`narrowMatch`
   row is present, because every hierarchy-looking case was really component extraction or a value selected from a
   generic carrier, which the rubric scores as `relatedMatch`.
3. **`external` for every unmapped target field, `gap` for none.** Each one has a named reason (a role or
   identifier the source never declares), which is "the submitter must supply it", i.e. `external`.
4. **Typed identifier contract (the most consequential curation call).** `schema:identifier` and
   `schema:alternateIdentifier` are generic carriers. I asserted one contract — they feed **`specimen_id`**, as
   `relatedMatch`, `conditional`, base 0.60 / 0.55, with a precedence rule (identifier first) — under the written
   selector "a `PropertyValue.propertyID`/`name` that says specimen id or catalogue number, or the project
   convention that a plain Text identifier on a ToL record is the specimen identifier" and the condition that the
   referent is the physical specimen, not the record's own INSDC accession. Every other typed identifier target
   (`tolid`, `specimen_voucher`, `bio_material`, `culture_or_strain_id`, `GAL_sample_id`, `proxy voucher`,
   `proxy biomaterial`) stays `external` and names `identifier`/`sameAs` as the candidate in its comment. The
   alternative — one convention per target field — would have made the same value feed several fields and would
   have made gaps look covered. Base confidence stays at the 0.60 cap because the key convention is written by
   this project, not published.
5. **Marine-event start/end coordinates are `external`, not mapped from `locationOfOrigin`.** BioSchemas records
   one point and no event frame; writing the same point as start and end would claim a point event the record
   does not state.
6. **The ordinary event is mapped, the ex-situ exception is not.** `dateCollected` → `collection date` and
   `locationOfOrigin` → the ordinary geographic fields, both conditional on the record describing the collection
   of *this* sample (the default event). `original_collection_date` and the four `original_geographic_location*`
   fields are `external`, because BioSchemas has no property that marks a specimen as coming from a zoo/botanic
   garden/culture collection; the exception rule is written in the positive rows' `value_transformation` and in
   the no-match comments, so the paired fields are still decided explicitly.
7. **`studyTitle` → `project name` asserted as an `alternative`** (`relatedMatch`, 0.55), because a study and a
   project are different referents, with the precedence "project wins; disagreement goes to the submitter". The
   alternative was to leave `project name` with only the `project` row; I kept the fallback because the field is
   mandatory and the fallback is visible rather than implicit.
8. **`isRelatedTo` → `relationship` asserted** (`relatedMatch`, 0.58) although `sample symbiont of` and
   `symbiont` stay external: a specimen-to-specimen relation is in the declared range of `isRelatedTo`, while a
   symbiont/host role is a link the source never names.
9. **`mapping_set_id` is provisional and unregistered**, versioned in its path (`…/0.1.1`).
10. **Version 0.1.1 rather than editing 0.1.0.** The first snapshot (0.1.0) said "see NOTES.md for the model" in
    `mapping_tool`, which does not satisfy the provenance rule "name the agents and models in `mapping_tool`". I
    did not edit the snapshot; I bumped `mapping_set_version` and `mapping_set_id` to 0.1.1, named the model,
    rebuilt, re-validated and snapshotted again, and recorded the diff in
    `mapping/comparison/0.1.0_vs_0.1.1/main.diff.md` (0 changed rows). `protocol_version` stayed 0.1.0 because no
    protocol decision changed.
11. **`mapping_justification` = `semapv:UnspecifiedMatching`**, the pre-release 1.1 value would be
    `semapv:LLMBasedMatching`; the set comment says so. No promotion (`--promote`) was attempted: it needs a human
    curator and reviewer with real ORCIDs.
12. **Run date 2026-12-08** everywhere (the sources' retrieval date and the actual system date).
13. **Two prefix names for one draft namespace.** The BioSample JSON-LD declares
    `https://discovery.biothings.io/ns/bioschemastypesdrafts/`, the Sample 0.3-DRAFT JSON-LD declares the **http**
    form. I kept both as declared (`bioschemastypesdrafts:` and `bioschemastypesdraftshttp:`) instead of
    normalising, per `references/inventory_format.md`; the row comments carry an identity note.
14. **Minted target CURIEs** `ERC000053:<FIELD/NAME>` under `https://www.ebi.ac.uk/ena/browser/view/ERC000053#`,
    because ENA checklist fields have no per-term IRIs; the set comment says the project minted them.
15. **Checklist answers I had to choose.** Pre-mapping C4 = `no` (no prior crosswalk known to me; offline, so
    stated as knowledge-based and flagged as such in the note), C6 = `to be determined later`, C7 = `Locally`,
    C11 = `not applicable`, C13/C15 = `yes`, C17 = `SSSOM`, C18 = `using a vocabulary`, C20 = `other` (LLM-assisted
    curation with no human in the loop — "human-in-the-loop" would have overstated the process), Maintenance
    C2 = `no mechanism yet`, C3 = `no committment`, C4/C5 = `no`. Everything about people, licence, hosting,
    review and maintenance is `deferred` + a note naming who decides.
16. **Licence placeholder.** `license` is a required SSSOM set slot, but the owner has not chosen a licence. The
    header carries the template's suggested placeholder `https://creativecommons.org/licenses/by/4.0/` and the set
    comment (7) and Pre-mapping C9/C10 say it is provisional and not the owner's decision. The manifest keeps
    `TODO: check the licence` for every source.
17. **Curation judgements worth a second look** (all in `mapping/curation.main.tsv`):
    `anatomicalSystem` → no-match (a system is not an anatomical part) while `anatomicalStructure` → `organism part`
    is `exactMatch`; `cellType` → no-match because the target "excludes cells"; `instrument`, `sampleProcess`,
    `locationCreated`, `itemLocation`, `sampleType` and `additionalProperty` deliberately not routed into fields
    that look vaguely similar; `elevation` and `depth` external because no elevation/depth property is in the
    BioSchemas BioSample roster.

## 3. Review status

**Pending. Provisional (0 of 2 independent assessments).** No reviewer was available (`BRIEF.md`), so no review
outcome, reviewer name, date or route exists — nothing was invented. The filled adversarial prompt is
`review/mapping-review-01-prompt.md`; the review record explains what has to happen next and which files a reviewer
should get. My own checks (the rubric's three questions on every positive row, the build/validate/coverage gates,
the prompt/answers check and the byte-identical rebuild) count as 0 of 2, not as a review.

## 4. Open TODO placeholders

| Placeholder | Where | Who resolves it |
|---|---|---|
| participant name (+ creator_id ORCID) | set header `creator_label`, Top sheet B3/B5, Mapping C6, Review C3 | the owner / the human curator |
| reviewer (two independent assessments) | Review sheet C2–C9, `review/review_record.md` | the owner |
| licence | set header `license` (placeholder), Pre-mapping C9/C10, `sources/manifest.tsv` (`TODO: check the licence`) | the owner (must also check each source's licence, which this offline run could not) |
| `mapping_set_id` registration | set comment (7) | the owner, before publishing |
| hosting location, uploader, upload date | Hosting sheet | the owner |

## 5. The three validator warnings, and why they are left in place

```
WARNING [todo_placeholder] metadata creator_label contains TODO
WARNING [fair_min_metadata] RDA T-Rec 2.1 element 'author' missing
WARNING [fair_min_metadata] RDA T-Rec 2.1 element 'reviewer' missing
```

These are the visible trace of "no human has signed yet". `references/provenance_rules.md` says leaving them is
correct; silencing them would need invented people. The other nine RDA T-Rec 2.1 elements are satisfied.

## 6. What was unclear or missing in the skill

These are friction points I hit, written down so the skill can be improved.

1. **A required licence slot versus "do not decide for the owner".** SSSOM requires `license`, the rubric says the
   licence is the owner's decision, and in a non-interactive run nobody can decide. The skill does not say what to
   put in the slot in the meantime. I used the template's suggested CC BY 4.0 as a placeholder, flagged it in the
   set comment and in Pre-mapping C9/C10. A sentence in the skill ("if the owner has not chosen, use the template
   placeholder and flag it in the comment") would remove the guesswork.
2. **`fill_checklist.py` notes are keyed per answer cell, but the notes are written into one cell per row.** On the
   Top sheet (B–F share column G), `notes: {Top sheet: {G3: …}}` is silently ignored: the note must be keyed by the
   *answer* cell (`B3`, `C3`, …), and every `deferred` cell needs its own entry even when they all end up in the
   same G cell (joined as `B3: … | C3: …`). `--check-only` catches the mistake, but only as "'deferred' needs a
   note", which does not point at the keying rule.
3. **No stated place for a machine-readable validation log.** The brief requires "a validator run with 0 errors",
   and a log is the obvious evidence; the skill's layout lists no such file. I put it in `mapping/validation.log`
   and added it to the snapshot.
4. **Snapshot `--extra` is stored by basename.** Two extras with the same basename (e.g. a later
   `checklist_answers.yaml` from another phase) are refused or silently shared; the skill does not say to rename
   them. Not hit here, but easy to hit in a multi-set project.
5. **`compare_sets.py` warns when the two versions have different `mapping_set_id`** ("they may not be versions of
   the same set"), while the skill's own template puts the version in the `mapping_set_id` path (and the minor
   route says to bump the version before rebuilding). So a correct version bump always produces that warning. Either
   the template should keep the version out of the id, or the warning should accept an id that differs only in the
   version segment.
6. **The skill never says how to encode a `joint` pair** (two rows that must both succeed, e.g. latitude and
   longitude) beyond "name the partner rows in `value_transformation`". I did that, plus a sentence about the
   single-coordinate fallback. A worked template line for joint pairs would help.
7. **Second-set decision when the target is a checklist.** The skill says to ask whether to map the enclosing
   submission object (here the ENA sample object) as a second set, and to use level 3 "as your call" when nobody
   can be asked. The brief already fixed level 2 and bounded the target, so I kept level 2 and built no second set —
   but the skill's default ("level 3 and mark it as your call") is easy to misread as overriding a stated level.
   It could say explicitly: "a level stated in the brief or task always wins", which it does elsewhere, but not in
   that paragraph.
8. **Where the "reviewer gets files, not conclusions" rule leaves the review prompt.** The skill says to fill
   `adversarial_review_prompt.md` at review time, but a run with no reviewer still benefits from a ready prompt
   (the owner can hand it to someone later). I left `review/mapping-review-01-prompt.md` filled and marked as not
   run. The skill could say that a pending-review run should do this.
9. **`coverage_report.py` shows only the first sentinel comment** for a target that also has positive rows in the
   "Submitter must still supply / note" column. No target in this set has both kinds of row (each target is either
   mapped or external), so it did not matter here, but a set where a field has a conditional row and an extra
   no-match note would lose one of them.
10. **The inventory contract has no column for "evidence note"** (e.g. "requirement stated in the XSD, not the
    checklist"). Not needed for this set, but it came up when reading the ENA XSDs for the out-of-scope sample
    object.
11. **Nothing checks that a target's `regex` actually accepts the transformation's claimed output form.** I found
    by hand that ERC000053's collection-date regex rejects a colon offset (`+02:00`) but accepts `Z` or `+02`, and
    that fractional seconds are rejected; the validator cannot see that, so the `value_transformation` states it.
    A converter's test suite is the only real guard (the skill's optional LinkML-Map step).
