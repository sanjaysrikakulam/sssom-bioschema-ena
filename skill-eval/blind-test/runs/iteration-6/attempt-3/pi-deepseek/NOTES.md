# NOTES — calls made on the owner's behalf, and points where the skill was unclear

Deliverable: an SSSOM 1.0 crosswalk from BioSchemas **BioSample 0.2-DRAFT** (all 60 properties, own and
inherited) to the **ENA checklist ERC000053** (42 fields), plus the filled GBH2026 checklist workbook.
Final mapping set version **0.1.3**, protocol version **0.1.0**, 92 rows (18 positive, 47 source
no-match, 27 target no-match). `validate_sssom.py` exits 0 (0 errors).

## 1. Environment and pre-flight

- `python3 -I -c "import yaml"` fails on the first interpreter on `PATH`
  (`…/miniforge3/envs/delegate/bin/python3`). Per the skill I used **`/usr/bin/python3 -I`** (Python
  3.12.3, PyYAML 6.0.1) for every command.
- The reference validator sssom-py was **not installed and not run** — the owner's answer. Only
  `validate_sssom.py` was used. The skill's optional `setup_sssom_py.sh` step was skipped.
- The brief says "download nothing"; the skill's pre-mapping step says to download the sources. The
  sources were supplied in `sources/`, so every skill download step was replaced by a pin of the
  supplied file (`manifest.py add`, 23 files, URL + retrieval date + sha256 from `sources/SOURCES.tsv`).
  All source licences remain `TODO` because they could not be checked offline; that is deliberate.

## 2. The owner's answers (not re-asked)

Taken from `BRIEF.md` and used as given: source scope = own + all inherited properties; strictness
level 2; conditional rows = assert; target scope = the ERC000053 field list only (no second set for the
ENA sample object); weighting = inherited × 0.75; reviewers = none named; converter notes = not wanted;
sssom-py = do not install.

## 3. Calls I made because nobody could be asked

These are **mine**, recorded here and in `protocol/use_case.md` / `protocol/conventions.md` for the owner
to check. None of them is presented as the owner's decision.

### Protocol / metadata

1. **Licence** — no licence chosen → set `license` = `https://w3id.org/sssom/license/unspecified`
   (the value sssom-py fills in; both validators accept it), Pre-mapping C9 `"no"` with a note saying the
   owner decides.
2. **`mapping_set_id`** — `https://w3id.org/gbh2026/bioschemas-biosample-0.2draft_to_ena-erc000053`,
   flagged in set comment (7) as **provisional and unregistered**. A set needs an id to validate;
   registering a w3id needs a person, and no id may be invented as if it were resolved.
3. **Minted target identifiers** — ERC000053 fields have no IRIs, so the project minted
   `ERC000053:<FIELD/NAME>` under `https://www.ebi.ac.uk/ena/browser/api/xml/ERC000053#` (declared in the
   set comment). The checklist's own `<NAME>` values are kept as the local names.
4. **Hosting / maintenance answers** — Pre-mapping C7/C8, Review D2–D8, Hosting C2–C8 and Maintenance
   C4/C5 are `deferred` with notes naming who decides. C6 = `to be determined later` (the brief calls it a
   hackathon deliverable "that may later help"; that is not a maintenance commitment), Maintenance
   C2 = `no mechanism yet`, C3 = `no committment` (both factual).
5. **Pre-mapping C20** — `human-in-the-loop`, with a note that at this stage the loop has no human in it
   yet (an AI agent drafted every row, no curator or reviewer has signed).
6. **Review status** — `review/review_record.md` records **pending, provisional (0 of 2)**. No names or
   ORCIDs were invented anywhere; `creator_label` stays a `TODO:` placeholder so the validator keeps
   warning about it.
7. **Version churn before any review** — after snapshotting 0.1.0 I made three rounds of corrections
   while self-reviewing: (a) an elevation-datum caveat; (b) `anatomicalStructure → organism_part`
   changed from `exactMatch` to `broadMatch` (subsumption: the target also takes substances) plus a note
   on weighted confidence below 0.50; (c) the set comment renumbered so the rubric's citable points stay
   at (11) no-match rows and (12) strictness level, and the target-relative predicate direction became
   point (10). Each rebuild got its own version and snapshot (0.1.0 → 0.1.1 → 0.1.2 → 0.1.3) rather than
   editing a snapshot, so `mapping/versions/` holds four immutable stages and all four rebuild
   byte-identically from their own configs.

### Mapping decisions

8. **`external` vs `gap`** (the rubric leaves the boundary open). Rule written in
   `protocol/conventions.md` §2: `external` = the value has a **nameable** outside origin (the submitter,
   INSDC, the ToLID registry, a collection catalogue, or the ENA sample object outside this set);
   `gap` = **unresolved** — the source carries only an untyped link and no fixed outside source supplies
   the missing relation kind. Result: `relationship`, `sample_symbiont_of`, `sample_same_as`,
   `sample_derived_from` are `gap`; the other 23 unmapped target fields are `external`.
9. **Earlier-event ("original_*") fields and the marine start/end quartet stay `external`.** BioSchemas
   records one collection date and one location; a single point never feeds both a start and an end, and
   nothing marks `dateCollected`/`locationOfOrigin` as an accession's earlier origin. The owner chose
   "assert" for conditional rows, but a selector still has to be checkable on the record, and here the
   record cannot make the check. Candidates are named in each no-match comment.
10. **Generic carriers.** `additionalProperty` is deliberately unmapped (a key/value carrier would make
    every gap look covered). `identifier` → `specimen_id` and `alternateIdentifier` → `specimen_id` are
    asserted as `closeMatch` (precedence: `identifier` first): the record's subject *is* the biological
    material, but the carrier does not state that a value identifies the specimen. For `tolid`,
    `gal_sample_id` and `specimen_voucher` **no selector exists** (no type label, namespace or checkable
    pattern), so those fields stay `external` with the candidate named — the rubric's "no selector at
    all" case, not an asserted row.
11. **Role fields.** `sample_coordinator`, `sample_coordinator_affiliation`, `identified_by`,
    `identifier_affiliation`, `barcoding_center`, `gal` are `external`: the only candidates are generic
    agents (`contactPoint`, `maintainer`, `submitter`, `contributor`) that do not name those roles.
    Asserting them would invent a role convention (a pitfall the skill names explicitly).
12. **Subsumption readings at level 2.**
    - `anatomicalStructure → organism_part` = **`broadMatch`**: the target also takes "substance arising
      from an organism", a kind the source lacks (this was `exactMatch` in 0.1.0/0.1.1 and was corrected
      while self-reviewing).
    - `anatomicalSystem → organism_part` = `narrowMatch` (a system is a set of organs). The two rows are
      `alternative`, structure first.
    - `environmentalSystem → habitat` = `exactMatch` (0.85): the target phrases the field as a
      "description of the location", which I read as a wording difference, not a wider concept.
    - `collectionMethod → sample_collection_method` = `exactMatch` (0.85): "conditions and methods" vs
      "method" read as the same concept (how the sample was acquired).
    - `developmentalStage → lifestage` = `closeMatch` (free text → a 23-value list).
    - `studyTitle → project_name` = `closeMatch`, second precedence after `project.name`, because the
      source carries `project` and `studyTitle` as separate things.
13. **`depth` is not fed from elevation.** GeoCoordinates has an `elevation` (mapped to the elevation
    field) but no depth; above/below a datum are different concepts, so `depth` stays `external`.
14. **Elevation caveat.** schema.org's elevation is a WGS 84 height; ENA asks for height above mean sea
    level. The row keeps base 0.75 and the comment records the possible datum correction — no converter
    code was written (the owner did not want converter notes).
15. **Worked example** is illustrative, not a deposited sample; it is written to exercise the mapped
    properties plus a few gaps, and it links the rows it uses.

## 4. Where the skill was unclear, missing, or surprising

1. **Predicate direction.** The rubric states that `skos:narrowMatch` means **the target** is narrower
   (and `skos:broadMatch` that the target is broader), i.e. object-relative — while the SKOS/SSSOM
   reference wording for these mapping properties is subject-relative ("the subject is narrower than the
   object"). A reader who applies standard SSSOM semantics would read every narrow/broad row of this set
   backwards. I followed the skill (its rule is stated twice and used in every rubric example), and
   flagged the choice in `protocol/conventions.md` §1 and in the review record's checklist. It would
   help if the skill said this once, loudly, next to the predicate table — or used `broadMatch`/
   `narrowMatch` in the subject-relative direction the SSSOM spec defines.
2. **No-match rows must carry `skos:exactMatch`.** `build_sssom.py`/`validate_sssom.py` require
   `predicate_id = skos:exactMatch` on every no-match row, although the predicate carries no meaning
   there. It is not documented in SKILL.md; I only found it in the builder's error messages. Worth
   stating in the no-match paragraph (and in the set-comment template's point 11).
3. **`external` vs `gap` has no decision procedure.** The disposition table gives one-line definitions
   and one example, but for a checklist where the submitter legitimately supplies most values, the
   boundary decides the whole coverage report. I had to write a rule for this project. A sentence such as
   "external = the origin can be named; gap = nobody can name it" in the rubric would remove the guesswork.
4. **The coverage report shows only mandatory and recommended target fields one by one**; the 29 optional
   fields appear only as counts (`Optional fields (29): conditional 2, direct 1, external 22, gap 4`).
   For a checklist mapping most fields are optional, so a reader cannot see per-field status from the
   report alone. I kept the script's output and pointed readers at the SSSOM file; a `--all` flag would
   help.
5. **Top-sheet notes collapse into one cell.** `fill_checklist.py` writes all notes for a Top-sheet row
   into the single notes column (G), prefixed `D2: … | E2: …`. That is sensible given the merged cells,
   but the skill/`checklist_questions.md` does not say so, and a naive round-trip check of the workbook
   looks like a mismatch (my first check did). Mentioning it would save a debugging round.
6. **`--check-only` accepts `deferred` in a dropdown cell** (it checks the deferred/notes rule before the
   dropdown list). Useful, but undocumented: I used it deliberately for Pre-mapping C7 (hosting type),
   which has a dropdown but no honest value yet.
7. **Snapshots and the workbook.** The snapshot step runs before the workbook is generated, so the
   version directories contain the answers YAML but not the filled `.xlsx`/`protocol.md`, and
   `manifest.py add` refuses files outside the manifest folder, so the workbook cannot be pinned either.
   It took a re-read of the skill to be sure the workbook is meant to be an unpinned output in
   `protocol/`. One sentence in the skill's phase 5 would settle it.
8. **`assets/ena_sample_core_fields.tsv` is unusable under this brief's target scope.** The skill's
   drafting help expects a second set for the ENA sample object; the owner bounded the target to the
   ERC000053 field list, so the file was read only to word the no-match comments ("the value lives in
   the ENA sample object, outside this set").
9. **Nothing said what to do when a *target* field has no candidate at all** and no convention exists
   (e.g. `relationship`). The rubric's "Step 3" covers candidates that exist but fail; I treated the
   "no candidate at all" case as `gap` with the untyped links named, per the rule in §2 above.

## 5. Final state

| Artefact | Path |
|---|---|
| Curation table (92 rows) | `mapping/curation.main.tsv` |
| Set config | `mapping/set_config.main.yaml` |
| Built mapping set (v0.1.3) | `mapping/bioschemas-biosample-0.2draft_to_ena-erc000053.sssom.tsv` |
| Validation | `validate_sssom.py` → 0 errors, 3 expected warnings (TODO creator label, no author, no reviewer) |
| Coverage report | `mapping/coverage_report.md` |
| Worked example | `mapping/worked_example.md` |
| Immutable snapshots (each rebuilds byte-identically) | `mapping/versions/0.1.0/`, `0.1.1/`, `0.1.2/`, `0.1.3/` |
| Inventories | `inventory/source_properties.tsv` (60), `inventory/source_properties.all.tsv` (same 60), `inventory/target_fields.tsv` (42) |
| Source pins | `sources/manifest.tsv` (23 files, sha256 verified) |
| Protocol | `protocol/use_case.md`, `protocol/prior_art.md`, `protocol/conventions.md`, `protocol/checklist_answers.yaml`, `protocol/protocol.md`, `protocol/GBH2026-mapping-checklist-filled.xlsx` |
| Review record (pending, 0 of 2) | `review/review_record.md` |

Coverage: 18 positive rows / 15 of 42 target fields positively mapped, **all 10 mandatory ERC000053
fields among them** (8 conditional, 2 direct); 5 `exactMatch`, 1 `broadMatch`, 8 `narrowMatch`,
4 `closeMatch`; 47 source properties and 27 target fields decided no-match with a reason.

Open placeholders for the owner: participant name + ORCID (`creator_label` `TODO:`), licence,
two reviewers, hosting and maintenance decisions.
