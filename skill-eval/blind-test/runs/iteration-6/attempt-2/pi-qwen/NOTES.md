# NOTES — calls made on the owner's behalf, and skill issues

Run: BioSample 0.2-DRAFT → ENA checklist ERC000053 (GBH2026, per the `sssom-crosswalk-mapping`
skill). Date: 2026-12-10. Curation performed by an LLM agent (pi coding agent, model
`vllm/Qwen/Qwen3.8-27B`); no human has checked any row (hence `semapv:UnspecifiedMatching`,
`TODO: …` creator, review provisional 0 of 2).

The owner's answers from the brief (source scope = own + inherited; strictness level 2;
conditional rows = assert; target scope = the ERC000053 field list only, no second set;
weighting × 0.75; no reviewers named; no converter notes; sssom-py not installed and not to be
installed) are recorded in `protocol/pre_mapping_decisions.md` and the checklist answers, **as
the owner's**. Everything below is **my** call, made because nobody could be asked.

## A. Decisions I made for the owner

1. **Licence**: none chosen → `https://w3id.org/sssom/license/unspecified` (skill default),
   checklist Pre-mapping C9 = "no", C10 = the placeholder IRI. Owner decides before publication.
2. **`mapping_set_id`**: provisional, unregistered
   `https://w3id.org/bioschemas-ena/erc000053.biosample-0.2-DRAFT.sssom.tsv` (stated as
   provisional in the set comment (7)).
3. **Versions**: `mapping_set_version` and `protocol_version` = 0.1.0 (first build).
4. **Provenance wording**: `mapping_tool` names the agent and model; `creator_label` is
   `TODO: participant name (…)` because inventing a person (or an ORCID) is forbidden.
5. **Workbook Top sheet**: no human participant names exist → all participant cells are
   `deferred` with a "owner decides" note; phase dates for Review/Hosting/Maintenance are
   `deferred`; Pre-mapping and Mapping dates carry 2026-12-10 (the only dates that happened).
6. **Hosting & Maintenance sheets**: nothing is published → all cells `deferred` + owner note.
   Pre-mapping C6 "to be determined later", C7 "Locally", C8 "n/a – locally …", C11 "in a
   specific resource" (the checklist workbook + `protocol/*.md`), C12 = "no mechanism yet".
7. **Target IDs minted by this project**: `ERC000053:<field NAME>` under
   `https://www.ebi.ac.uk/ena/browser/api/xml/ERC000053#` (the checklist declares no per-field
   IRIs; stated in the set comment (3)).
8. **Review record**: `review/review_record.md` written as a pending record — 0 of 2, provisional,
   assessments and route `deferred`. No review outcome, reviewer name or date is claimed.
9. **Curation-level calls** (each also flagged in the row's comment):
   - **The four "original…" fields are `external`** (no asserted earlier-event row):
     `Sample.dateCollected` defines *the* collection of this sample and establishes no earlier
     event; the `original_collection_date` / `original_geographic_location*` descriptions
     ("a zoo, botanic garden, culture collection etc. … a known original date / origin
     elsewhere") require the record to show an earlier event, and no BioSample property does.
     Same literal reading for `locationOfOrigin` → `original_geographic_location*`.
   - **The four marine start/end fields are `external`**: start/end positions need one ordered
     sampling path (rubric "Referent check"); BioSample has no path concept (a location is a
     point or an area).
   - **No project-written key contracts** (no `protocol/conventions.md`): every asserted
     selector rests on a declared source structure (`PostalAddress.addressCountry`,
     `GeoCoordinates.*`, `Person.affiliation`, `ResearchProject.name`) or a published
     identifier type (the `id.tol.sanger.ac.uk` ToLID namespace). Rows that would need an
     invented convention (`culture_or_strain_id`, `bio_material`, the INSDC-reference fields,
     `specimen_voucher`, the `additionalProperty` carrier) were left `external` / `no-match`
     with the candidate named.
   - **`name → gal_sample_id` asserted at 0.50** (the condition is the field's own declared role:
     "the unique name the genome acquisition lab assigned"); a display name does not feed it.
     `alternateIdentifier → specimen_id` / `→ tolid` asserted at 0.55 each (specimen-ID reading
     and published ToLID-namespace selector).
   - **`collector → collecting_institution` at 0.70 via `Person.affiliation`**: the pinned
     schema.org Person page declares `affiliation` ("An organization that this person is
     affiliated with. For example, a school/university, a club, or a team"), which is the
     declared nested path to "the institution to which the person collecting belongs"; an
     Organization collector feeds itself. The target's address format has no source counterpart
     (submitter-supplied).
   - **`locationOfOrigin` → the four `geographic_location_*` fields + `elevation` are
     narrowMatch components** (test 3) with a per-value type condition (a GeoCoordinates-typed
     location for the coordinates, a Place with an address for the text parts).
   - **`project → project_name` at 0.80**: the ResearchProject page (pinned) has no
     identifier-like property, so the object written as its name re-encodes the whole value
     (level-2 exactMatch), not a component.
   - **`environmentalSystem → habitat` is level-2 exactMatch** (both definitions are free text
     about the habitat of the collection location; both recommend EnvO — guidance on both sides,
     not a value list that would force closeMatch).
   - **`scientificName` etc. → `no-match`, pointing at the ENA sample object**: the owner scoped
     the target to the 42-field list, so TAXON_ID/SCIENTIFIC_NAME (where `scientificName` would
     live) are out of scope; the no-match comments say where the values go.
   - **`sex`/`dateCollected`/`collectionMethod`/`project` rows are `conditional`, not
     `direct`**: the condition is a real value check (right event, list membership, agent
     routing) even though the predicate comes from the definitions.
   - Scores follow the rubric bands (0.50–0.85 for positive rows; the 0.75× weighting is
     applied by the builder — I never typed a weighted number).

## B. Things in the skill that were unclear or missing

1. **`fill_checklist.py` note-column quirk**: the cells YAML says Pre-mapping's notes column is
   **D**, but the workbook's own "explanation/ notes" header is in **F** (D is empty). The
   script faithfully writes notes into D. I left it (the script is the contract) and noted it
   here; a human reading the workbook will see notes in column D.
2. **`--dump` does not show the Top sheet's dropdown lists** (its list validation is not an
   inline formula list), so the "expected values" for the Top sheet cells come from the
   workbook's example column, not from the dump. I used plain dates/strings there.
3. **`mapping_cardinality` semantics vs. no-match rows**: the builder/validator force `1:0` /
   `0:1` for no-match rows, which I read as "this side of the pair has one entity, the other
   side has no counterpart". Not stated anywhere in the skill; the read-out is the only one the
   validator accepts.
4. **Subject/object `category` for the `sssom:NoTermFound` sentinel rows** is left empty (the
   inventories have no row for the sentinel). The validator does not check it; the coverage
   report handles it. Not documented.
5. **`n_values` in the target inventory is only a count** (the skill says so), so the actual
   value lists (23 lifestage values, 294 INSDC countries, 55 GALs, 2 symbiont values) were read
   from the checklist XML by hand. Fine, but the skill gives no command to dump them.
6. **`subject_type: rdf property`** was set in the header **and** the builder also writes it on
   every real-subject row. That is the intended pattern (sentinel rows stay empty), but the
   skill only hints at it ("Put the type on rows instead" in Pitfalls). The propagatable-conflict
   check is satisfied because the sentinel rows don't carry it — worth knowing when editing.
7. **The skill's `checklist_questions.md` table omits the Top sheet's per-phase rows B–F ×
   2–8** (it starts at "Pre-mapping C3 …"); the expected cells list them, so I answered all 40.
8. **`compare_sets.py`/`diff_sssom.py` were not needed** (single version; no review fixes yet).
   If reviewers return minor findings: bump both versions *before* rebuilding, then compare the
   two snapshot files.
9. **sssom-py could not be used** (owner: not installed, do not install; also offline). The
   brief's "validator run with 0 errors" was therefore produced by `validate_sssom.py`
   (schema-driven conformance + project rules). Its known blind spots (fills missing
   `mapping_set_id`/`license` defaults itself) are covered here because both are set.
10. **`manifest.py add` licences**: I marked every source's licence `TODO` except the two ENA
    XSDs (Apache-2.0, declared in-file) and the SSSOM schema (Apache-2.0, from its repository;
    not re-verified offline — noted in the manifest). Nothing was downloadable, so none could
    be confirmed.

## C. Open items for the owner / humans
- Two independent human reviews (route, C5–C8) → then either hosting or a version bump.
- Participant names/ORCIDs (Top sheet, `creator_label`); licence; `mapping_set_id` registration.
- If a prior BioSchemas↔ENA crosswalk surfaces, a row-by-row comparison is owed
  (`protocol/prior_art.md` records the status as unknown, offline).
- Possible second set for the ENA sample-object fields (TAXON_ID, SCIENTIFIC_NAME, …) — the
  owner said "not for now"; `scientificName` would map there.
