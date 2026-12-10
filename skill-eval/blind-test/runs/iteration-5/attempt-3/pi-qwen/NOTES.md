# NOTES — calls made on the owner's behalf, and skill gaps

This run was non-interactive (BRIEF.md: "You run non-interactively; nobody will answer
questions. Where the skill says to ask the owner, make the call yourself and record it as
your own call"). The owner's own decisions (BRIEF.md §1–9) were kept verbatim and are recorded
in `protocol/use_case.md`; nothing below is the owner's.

## 1. Calls I made for the owner

| # | Call | What I did | Where recorded |
|---|---|---|---|
| 1 | **Reference validator sssom-py** | Not installed (`sssom --version` unavailable), no network. I did not install it (the brief allows no downloads). The set was validated with the skill's `validate_sssom.py` only (0 errors). Recorded as the pre-flight answer. | `protocol/use_case.md` (owner-decisions context), `review/review_record.md` |
| 2 | **Licence** | CC BY 4.0 for the mapping set (a hackathon deliverable; the owner asked for nothing). | set config `license`, checklist Pre-mapping C9/C10 |
| 3 | **`mapping_set_id`** | Provisional, unregistered: `https://w3id.org/gbh2026/example/biosample-0.2-draft_to_erc000053`; said so in the set comment (7). | set config + set comment |
| 4 | **Second set for the ENA sample object** | **Not built.** I read the owner's scope ("all ERC000053 fields") as bounding the target to the checklist field list alone; the sample-object fields (TAXON_ID, SCIENTIFIC_NAME, TITLE, alias) are named in comments where they carry the same information (e.g. the `scientificName` no-match row). | `protocol/use_case.md` (designer's calls), no-match comments |
| 5 | **Target CURIE prefix** | `ERC000053:` minted by this project for the 42 checklist fields (no IRIs exist); `object_source` is the minted CURIE `ERC000053:checklist` (a bare `ERC000053` has an empty local part and fails CURIE conformance). | set comment (3), `protocol/use_case.md` |
| 6 | **C1 key contract** (which `propertyID` values feed which fields) | Wrote the contract for `specimen_id`, `tolid`, `barcoding_center`, `gal`, `gal_sample_id`, `culture_or_strain_id`, `sample_collection_method` — the fields whose only candidates are the generic carriers. Deliberately wrote **no** keys for `specimen_voucher`/`proxy_voucher`/`proxy_biomaterial`/`bio_material` (different referent — a project key cannot fix that) and none for the start/end coordinates (decision 8 bars anything but a confirmed ordered line). | `protocol/conventions.md` C1 |
| 7 | **C2 agent roles** (which generic agent feeds which role field) | `collector` → `collected_by`/`collecting_institution` (specific property wins); `maintainer`/`submitter` → `sample_coordinator` (+affiliation), `maintainer`/`contributor` → `identified_by` (+affiliation); `contactPoint` feeds nothing. Per-record confirmation required; one agent per role. | `protocol/conventions.md` C2 |
| 8 | **C3 ordered line: not asserted** | The start/end coordinate rows were **not** asserted: the confirmable condition is the *order of an event* (who samples along the line, in which direction), which no pinned source property establishes; the four fields stay `external` with the candidate named. This is stricter than the owner's assert-choice would require — the owner's choice says to assert rows *when the condition can be stated and checked*; I judged the order-check not stateable from the pinned definitions. | `protocol/conventions.md` C3, external comments, `mapping/test_records.tsv` P5 |
| 9 | **C4 earlier-event documentation rule** | Defined what counts: "specimen from a zoo, botanic garden, culture collection etc. with a known original collection" (the target's own wording), documented by the record or submitter. This makes `dateCollected`/`locationOfOrigin` → `original_*` conditional rows assertable. | `protocol/conventions.md` C4 |
| 10 | **C5 event routing** | Default event = collection "with the intention of sequencing"; `dateCreated`/`datePublished`/`dateModified`/`dateProcessed` feed no date field. | `protocol/conventions.md` C5, no-match comments |
| 11 | **Review route** | No reviewer available → decision **provisional (0 of 2)**; checklist Review C9 answered with the minor-update route (the expected one), the record says who decides the final route. No names/ORCIDs/outcomes invented. | `review/review_record.md`, checklist |
| 12 | **Creator / authors** | `creator_label: 'TODO: participant name…'`, no `author_id`/`reviewer_id`; justification stays `semapv:UnspecifiedMatching` (rows are AI-drafted). | set header, `review/review_record.md` |
| 13 | **Checklist participant cells** | Top-sheet participant rows (name/institution/ORCID) are `deferred` with notes naming who decides (a human curator, the reviewers, the uploader); role cells filled with the roles that exist ("use case owner", "independent reviewer (pending)"). | `protocol/checklist_answers.yaml` |
| 14 | **One-off vs maintained** (Pre-mapping C6) | "to be determined later" — not decided in the brief; the user decides after the hackathon. | checklist + note |
| 15 | **Hosted-copy licence** (Hosting C3) | "CC (cretative commons)" (the set licence carries over; dropdown value kept in the workbook's spelling). | checklist |

## 2. Row-level calls worth the owner's eye (judgement inside the owner's rules)

- **`name → specimen_id` is `narrowMatch` 0.60, not `exactMatch`**: a plain name is an
  identifier only for records that designate it as such — that designation is a selector
  (definitions-first test). Precedence: this row first; the C1-typed identifier second; both
  verified and different → submitter.
- **`cellType` feeds nothing**: `organism_part` explicitly *excludes cells* (a `TEXT_FIELD`
  with no value list — I initially misread the `lifestage` 23-value list as belonging to
  `organism_part`; the checklist XML was checked), so the cell-type values are exactly the
  values the target rejects → no-match row. `anatomicalStructure → organism_part` is the only
  positive row for that mandatory field (`exactMatch` 0.80, cell values filtered).
- **`organism_part`/`sex` are free text** in this checklist (no value lists); `lifestage`
  (23), `symbiont` (2), `gal` (55), `geographic_location_country_andor_sea` (294) are not.
  The `sex` row therefore only fails when a DefinedTerm/URL has no resolvable label.
- **`locationOfOrigin → geographic_location_country_andor_sea` is `relatedMatch` (lookup)**:
  the country/sea must be resolved against the 294-value INSDC list — a value reached through
  a lookup (owner decision 6 / ordered test 6), disposition `lookup`.
- **`additionalProperty → sample_collection_method`** is asserted at **base 0.50** (the
  project key is the only selector; the rubric's typical value for a convention-only
  selector), with `collectionMethod` (specific property, `exactMatch` 0.85) taking precedence.
- **`studyTitle → project_name` precedence**: the `project` row (the project object's name)
  comes first; `studyTitle` applies only when it yields nothing.
- **`isRelatedTo` feeds no field** (not even `sample_symbiont_of`): the host referent and the
  INSDC registration are stated by nothing in the source; the no-match row names the
  condition under which it would qualify, so it is visible if the owner wants it asserted.

## 3. Anything in the skill that was unclear or missing

- **"Ask the user how strict…" with a non-interactive owner.** The skill says to record the
  owner's level; BRIEF.md gave it (level 2), so no gap — but note the skill's fallback is
  *level 3* while a task can legitimately give level 1–2; I followed the brief.
- **`fill_checklist.py` Top-sheet B6/C6 (participant role) dropdown.** The skill's
  `checklist_questions.md` describes B–F × rows 2–8 as "date, participant name, institution,
  ORCID/ROR, role, document location, document version" but the workbook's B6/C6 cells have
  no dropdown validation; I used plain role text ("use case owner", "independent reviewer
  (pending)"). If a future checklist version validates them, the answers may need dropdown
  values.
- **The builder rejects a `no-match` row for an entity that also has a positive row** — the
  rubric's "external" no-match rows ("the submitter must supply it") cannot coexist with the
  positive candidate rows for *the same* target. In practice this means: for a target with
  asserted conditional candidates there is no per-target "external" marker, and the
  coverage report shows the field as `conditional` (best row). The submitter still sees what
  is missing via the `value_transformation` fallbacks and the worked example. This is the
  intended behaviour per the builder's docs, but the interaction with the rubric's
  "no-match rows for unmapped targets" language is easy to trip over (I first wrote 26 such
  rows and the build refused them).
- **`object_source` must be a CURIE with a non-empty local part**: the natural choice
  `ERC000053` (a minted prefix with no local part) fails the validator's CURIE check; the
  skill does not mention this. I used `ERC000053:checklist`.
- **`sssom-py` unavailable offline**: the skill's pre-flight says to ask the user; with
  nobody to ask and no network I went on with `validate_sssom.py` only (the skill allows
  this: "If nobody can be asked, go on without it and say so").
- **Checklist dropdown "If no - minor changes needed -> update protocol"**: as the skill's
  `checklist_questions.md` documents, the minor route is split across two dropdown items by
  Excel's comma handling; I answered the first half and put the rest in the note (the skill
  prescribes exactly this).

## 4. What was NOT done (per the brief)

- No independent review (0 of 2, provisional) — the brief says to record the review as
  pending, which `review/review_record.md` does.
- No `--promote` (no human curator, no ORCIDs) — the builder would refuse, and the rows are
  AI-drafted.
- No hosting, no publication, no feedback mechanism — checklist cells `deferred` with notes.
- No download of anything; all 24 sources are the offline files in `sources/` (manifest OK).
