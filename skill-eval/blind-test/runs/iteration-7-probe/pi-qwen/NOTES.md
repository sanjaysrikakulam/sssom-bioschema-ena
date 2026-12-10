# NOTES — every call made on the owner's behalf, and unclear/missing points in the skill

Run: BioSchemas **BioSample 0.2-DRAFT** → ENA **ERC000053** (Tree of Life checklist), per BRIEF.md and the
`sssom-crosswalk-mapping` skill. Nobody could be asked questions, so every decision the owner had to make was
made by the curator (this AI agent, pi coding agent, model `vllm/Qwen/Qwen3.8-27B`) and is recorded here and
in `protocol/owner_questions.md` as a question with a recommendation. The owner's *given* answers (BRIEF.md)
are kept verbatim and never re-asked.

## Owner's answers taken from the brief (kept, not re-asked)

| Question | Answer (owner) |
|---|---|
| Source scope | BioSample's own properties **and** all inherited properties → 60 properties (7 own, 5 BioChemEntity, 37 Sample 0.3-DRAFT, 11 Thing) |
| Strictness level | **2** (standard) |
| Conditional rows | **assert** |
| Target scope | ERC000053 field list **only**; no second set for the ENA sample-object fields, for now |
| Weighting | inherited × **0.75** (`inherited_weight: 0.75`) |
| Reviewers | **none named** → review recorded provisional (0 of 2) |
| Converter notes | **not wanted** → no `mapping/test_records.tsv`, no `docs/converter-notes.md` |
| Install sssom-py | **no** → validation is `validate_sssom.py` only (stated in the mapping set's provenance; sssom-py fills a missing `mapping_set_id`/`license` with a default, so only `validate_sssom.py` catches those, and it is used) |

## Curator's calls (owner's decisions I made; each is a question in protocol/owner_questions.md)

1. **Licence of the mapping set** — none chosen by the owner → `license: https://w3id.org/sssom/license/unspecified`
   (the SSSOM default; both validators accept it), Pre-mapping C9 = "no" with a note on who decides.
2. **`mapping_set_id`** — provisional local w3id `https://w3id.org/localhost/sssom/biosample-0.2-draft_to_erc000053`,
   **not registered**; said so in the set comment (7).
3. **Target CURIE prefix** — the ERC000053 fields have no per-term IRIs, so ids are **minted** as
   `ERC000053:<FIELD NAME>` under the pinned checklist URL + `#` (documented in set comment (3) per the
   provenance rules).
4. **Hostings for the workbook** — Pre-mapping C7 "Locally" (offline run), C8 points to the snapshot;
   hosting itself is `deferred` (owner decides when/where to publish).
5. **Prior art** — offline run, nothing supplied → status recorded as **unknown** (`protocol/prior_art.md`),
   not "none found".
6. **The four Marine Event fields are asserted conditional rows** (owner said "assert"). The ordered path is
   not in `locationOfOrigin`'s own declared range: it is reachable only as a *Place* whose `geo` is a
   *GeoShape* whose `line` is the event path (two hops through pinned schema.org nested types). The selecting
   condition — record or submitter confirms the point order as the order of the event — is written in
   `protocol/conventions.md` (B). Base 0.55 (three-hop component, often-missing parts, per-record
   confirmation). A single GeoCoordinates point feeds only the ordinary lat/long fields, never the event
   fields. **The biggest single call in this set** — see owner question Q1.
7. **`name → specimen_id` (narrowMatch, 0.55, conditional)** — `Thing.name` is a carrier whose definition
   fixes the kind (a name) but not the purpose; the target needs "the unique identifier used to link all data
   for the recorded specimen". The per-record/submitter confirmation is written (conventions C). Under
   "assert" the row is eligible (never `exactMatch` for a carrier). See Q2.
8. **The three INSDC pointer fields get conditional rows** (`isRelatedTo → sample_symbiont_of` (host
   reading), `isRelatedTo → sample_same_as` (equivalent-registration reading), `isPartOf →
   sample_derived_from` (parental/derivation reading), each narrowMatch 0.55, conditional). The rubric's
   "Generic roles and relations" says a generic link whose condition the record or submitter can satisfy is
   an eligible conditional row under "assert". The *kind* field `relationship` itself stays `external` (the
   kind word is not a value anywhere in the record). See Q3.
9. **`studyTitle → project_name` as an alternative row** (closeMatch 0.60) behind the same-concept
   `project → project_name` row: study and project coincide for many ToL records but the definitions do not
   establish it, so the confirmation selects. Precedence: project first. See Q4.
10. **`instrument → sample_collection_method`** (narrowMatch 0.55, alternative after `collectionMethod`): the
    source lists collecting *among* its uses, so a collecting-use condition selects; the field is multiple and
    pools. Written in conventions (E). See Q5.
11. **`collector → collecting_institution`** via `Person.affiliation` (narrowMatch 0.60): the institution
    "to which the person collecting belongs" is the collector's affiliation, a component the top-level
    definition does not state; the target's "Institute Name, Institute Address" format is only partially met
    (no address). One collector per role (conventions C). See Q6.
12. **`locationOfOrigin → elevation`** via `GeoCoordinates.elevation` (narrowMatch 0.70): a component of a
    pinned nested type; caveats (component often absent, datum wording) documented. See Q7.
13. **No row for `dateCollected → original_collection_date`**: an earlier-event field with no source
    distinction (nothing marks an *original* collection) → `external` (submitter / the holding collection),
    per "Earlier-event variants". `original_geographic_location*` likewise (pre-history of a
    culture-collection specimen, not in the record).
14. **`scientificName`, `taxonomicRange`** have no ERC000053 target; their value goes to the ENA sample
    object (SCIENTIFIC_NAME / TAXON_ID), which the owner excluded — said in the no-match comments.
15. **`additionalProperty` and `identifier` stay no-match**: the former admits anything (transport, rubric);
    the latter fixes the kind (identifier) but admits any kind and no key contract is written for this run
    (conventions F documents a *suggested* contract for the converter without asserting it).
16. **Invented-role refusals**: `maintainer`, `contributor`, `submitter`, `contactPoint` do **not** feed
    `sample_coordinator` / `identified_by` / `identifier_affiliation` — no property defines those roles, and
    asserting one would invent a role the record or submitter does not confirm. Those fields stay `external`
    (an ENA-submission role supplied by the submitter).
17. **Workbook people/dates**: no human named by the owner → phases that happened get the date,
    "TODO: participant name/institution/ORCID" (never invented), and the AI tool named in the role cell;
    phases that have not happened (Review, Hosting, Maintenance) are `deferred` with a note that the owner
    decides.
18. **Mapping C20** = "human-in-the-loop" (AI-drafted with the skill's scripts; a human has not yet checked
    any row — the promotion rule keeps it `semapv:UnspecifiedMatching` until that happens).
19. **Mapping set version 0.1.0 / protocol version 0.1.0** — first version; a bump is required before any
    review-fix rebuild.
20. **Justification & promotion**: rows stay `semapv:UnspecifiedMatching`, `author_id`/`reviewer_id` empty;
    the SSSOM 1.1 value `semapv:AgentBasedMatching` is named in the set comment (1.0 has no such value;
    sssom-py would downgrade it). `--promote` is available but blocked until a person checks every row and a
    second person reviews (review/review_record.md, provisional 0 of 2).

## Anything in the skill that was unclear or missing

1. **Nested types without JSON-LD.** The skill pins "the definitions of the nested types a value passes
   through", but the offline input here is schema.org *HTML pages only* (no JSON-LD). The extractor
   (`extract_bioschemas_type.py`) covers BioSchemas pages, not arbitrary schema.org types. I pinned the
   needed nested properties by reading the property tables of the HTML pages (Place.geo, GeoCoordinates.
   latitude/longitude/elevation/addressCountry, GeoShape.line, PostalAddress.addressRegion/addressLocality/
   addressCountry, Person.name/affiliation, Organization.name, PropertyValue.propertyID, ResearchProject.
   name, QuantitativeValue, DefinedTerm). The skill does not give a script for that step.
2. **GeoShape reachability.** `locationOfOrigin`'s declared range is `GeoCoordinates|Place|Text` — GeoShape is
   not a declared range member, it is two hops in (`Place.geo`). The rubric says to "follow every type a
   property's range allows, through the nested types' properties, down to the values", which covers this, but
   it is worth noting that a start/end row based on such a deep component is much weaker than one whose
   component is in the declared range (I scored 0.55 vs 0.70–0.80 accordingly).
3. **Positive row + external row for the same target.** The builder *refuses* a no-match row next to a
   positive row for the same entity. Under "assert", a field whose candidate is asserted therefore gets the
   positive row and no `external` row; the "submitter must still supply it when the condition fails" reading
   has to live in the row's `value_transformation`/`comment` and in the coverage report's notes. (This is
   workable but the interaction between the "Conditional rows" and "Dispositions" sections is not spelled
   out — a reader may expect both rows.)
4. **`checklist_cells.yaml` for the Mapping/Review sheets** expects C9 on Mapping ("output file") — the
   template's dump shows it, fine; but the Top sheet notes merge rule (all notes of a row into one G cell)
   means the note for a `deferred` B-cell and the note for its C-F siblings share a cell. I wrote one note
   per relevant cell and the script merged them; no issue, but the per-cell note keying is easy to get wrong.
5. **YAML booleans**: bare `no`/`yes` dropdown values must be quoted (the skill says so; I quoted all of
   them — C9 "no", C15 "no", C13/C4 "yes"/"unknown" quoted).
6. **`sssom-py` not installed** (owner said no): per the skill I went on with `validate_sssom.py` only and
   said so. Note the asymmetry the skill mentions: sssom-py would *fill* a missing `mapping_set_id`/`license`
   with a default, so it would not flag them; `validate_sssom.py` does flag missing set slots. Both values
   are present here anyway.
7. **Manifest licences**: the ENA XML and the schema.org pages carry no machine-readable licence statement in
   the files (the schema.org pages are the development version of the site; no CC badge in the text). The
   manifest records the bioSchemas files as CC BY-SA 4.0 (stated on the page) and leaves the rest `TODO`
   with a note — the skill says the licence stays TODO until checked; I could not check further offline.
8. **`fill_checklist.py --check-only`** does not validate *dropdown* values for "deferred" (it bypasses the
   dropdown check) — correct by design (deferred + note is the sanctioned pending state), just worth
   knowing when reviewing the filled workbook.

## Reproduction

```bash
S=.claude/skills/sssom-crosswalk-mapping/scripts
/usr/bin/python3 -I $S/build_sssom.py mapping/set_config.main.yaml
/usr/bin/python3 -I $S/validate_sssom.py mapping/biosample-0.2-draft_to_erc000053.sssom.tsv --config mapping/set_config.main.yaml
/usr/bin/python3 -I $S/coverage_report.py --config mapping/set_config.main.yaml --example mapping/worked_example.md --out mapping/coverage_report.md
# snapshot (mapping/versions/0.1.0/) is byte-stable: rebuild from the snapshot's own config and cmp
```
(The default `python3` in this environment lacks PyYAML; `/usr/bin/python3` has it — used throughout, per
the skill's pre-flight.)
