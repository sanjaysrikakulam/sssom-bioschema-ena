# NOTES — calls made on the owner's behalf, and skill gaps

The owner's answers (from `BRIEF.md`) are recorded in `protocol/use_case.md` and
`protocol/checklist_answers.yaml` as the owner's. Everything below is a **designer's call** (made
by the AI agent, recorded as such per `references/provenance_rules.md`) or a note about the skill
itself. Nothing here is claimed to be the owner's decision, and no names, ORCIDs or review
outcomes have been invented.

## 1. Designer's calls (owner could not be asked)

### Licensing and identifiers
- **Licence of the mapping set**: the owner did not choose one → `license:
  https://w3id.org/sssom/license/unspecified` (the sssom-py default; both validators accept it),
  Pre-mapping C9 = `no` with a note that the owner decides. *Skill default, applied as the skill
  prescribes.*
- **`mapping_set_id`**: minted a *provisional, unregistered* IRI
  `https://w3id.org/bioschemas-ena/biosample-0.2-draft-erc000053`, flagged as provisional in set
  comment (7). The skill does not say what to put when nobody can ask for a registered id; an
  obviously provisional value was the honest choice.
- **Minted target prefix**: ERC000053 fields have no term IRIs, so this project minted
  `ERC000053:<field name>` CURIEs under the pinned checklist URL + `#` as namespace (set comment 3;
  `provenance_rules.md` "Minted identifiers").
- **`subject_source` / `object_source`**: `bioschemastypesdrafts:BioSample` and
  `ERC000053:ERC000053` (the checklist's own accession as the object identifier). Both are
  project-minted; noted in set comment 3.
- **Source/target version strings**: source "0.2-DRAFT (page 2026-04-10), schema.org v23.0;
  retrieved 2026-12-08, sha256 see sources/manifest.tsv"; target "retrieved 2026-12-08 (no version
  number published), sha256 see sources/manifest.tsv" — per the rule for targets without a version
  number.
- **Manifest licences**: only the BioSchemas page (CC BY-SA, stated in its footer) and the
  schema.org pages (CC BY 4.0 per the terms page they link) were recorded with evidence; ENA XML,
  the two XSDs, the SSSOM schema and the two BioSchemas JSON-LD files stay `TODO: check the
  licence` (offline, could not verify).

### Curation calls (all rows are AI-drafted; these are the judgment calls inside them)
- **`sex → sex` (narrowMatch 0.55, conditional, asserted)**: same label, but the source says "sex
  of the *individual*" and the target says "sex of the *organism*". The rubric's step 3 lists
  "a role or referent that coincides only for some records" as an *eligible selector*, and the
  owner chose to assert conditional rows, so the row is asserted with the condition (record/
  submitter confirms the value is the organism's sex). Read literally the other way, this would be
  a no-match/external row. This is the pair most likely to draw a reviewer's "accept/reject" — it
  is flagged here.
- **`anatomicalSystem → organism_part` (broadMatch 0.60) vs `anatomicalStructure → organism_part`
  (narrowMatch 0.85)**: the target's words "the part of organism's anatomy ... excludes cells" make
  the organ/tissue the same concept and the system a part of the anatomy (broader). Precedence:
  anatomicalStructure first (target is single-valued).
- **`dateCollected → original_collection_date` (narrowMatch 0.55, conditional, asserted)**: the
  earlier-event variant row. The rubric's "Earlier-event variants" rule requires the owner to have
  chosen to assert selectors (they did: "conditional rows: assert") and the target defines a field
  for that earlier event (it does). A single date never feeds both `collection_date` and
  `original_collection_date`; the routing condition is in `value_transformation`.
- **`hasPart → sample_derived_from` (narrowMatch 0.55, conditional)**: `hasPart` is a generic part
  relation; the target names a *kind* (parental/derived). The kind is confirmed per link by the
  record/submitter; the value is the linked item's INSDC accession (rubric "Linked items").
  `isPartOf` (super-sample) gets no row: its referent (the containing sample) is not the target's
  (the source of derivation).
- **`submitter` / `maintainer` / `contactPoint` → `sample_coordinator` (×3, closeMatch 0.55,
  alternative, precedence submitter > maintainer > contactPoint) and their affiliation companions
  (×3)**: generic-role rows (rubric "Generic roles and relations"); the coordinator role is not
  named by any of the three source properties, so a per-claim confirmation selects the value.
  `contributor` gets no row (no named role at all). The one-agent-per-role rule is applied: the
  affiliation rows take their value from the same agent as the name rows.
- **`alternateIdentifier → tolid` (narrowMatch 0.55)**: ToLIDs are a *published* identifier
  namespace (id.tol.sanger.ac.uk, per the target's own words), so the selector scores by the
  ordinary bands, not the project-convention cap of 0.60. `alternateIdentifier →
  culture_or_strain_id` (narrowMatch 0.50): the strain-identifier kind has no pinned published
  namespace, so a per-value statement by record/submitter is needed — floor score.
- **`studyID → project_name` (closeMatch 0.50, lookup, alternative, after `project`)**: a study ID
  is not a name; resolving it needs the issuing system (lookup), and the referent (the study the
  samples belong to vs "the project within which the *sequencing* was organized") coincides only
  for some records — hence floor score and the precedence note. `studyTitle` gets no row (a study
  title is not a project name; different referent).
- **`locationOfOrigin` rows**: latitude/longitude (narrowMatch 0.75, **joint** — the two
  components of one coordinate are valid only together, pairing from the target), region and
  locality (closeMatch 0.65 — named form only, a bare coordinate does not feed it), country/sea
  (closeMatch 0.55, **lookup** — the 294-value INSDC list is pinned in the checklist XML; the
  rubric says checking a value against such a list is converter work, but *resolving* the country
  from coordinates/names needs an external service, hence lookup).
- **`elevation` left external (not asserted from `GeoCoordinates.elevation`)**: the pinned
  GeoCoordinates definition does name an `elevation` component, but the BioSchemas property
  definition does not state that recorded coordinates carry one, the component is often missing,
  and the target adds a unit/format check. Kept `external` with the candidate named, per the
  rubric's caution about asserting often-missing components. (A converter *may* copy it when
  present — that is converter work.)
- **`elevation`-style caution applied to `depth`**: no source property records depth (GeoCoordinates
  does not name it), so external.
- **`collecting_institution` left external** (candidate `collector` named in the no-match row): the
  institution is a component often absent from a Person, and the target's "Name, Address" format
  has no source counterpart (PostalAddress is not a declared range of `collector`). Not asserted.
- **`additionalProperty`, `identifier`, `sameAs`, `isRelatedTo`**: generic carriers — no declared
  selector for any ERC000053 field, so no positive rows; the no-match/external rows document the
  carrier and the selector that would be needed (rubric "Transport"/"Selected values from generic
  carriers"). `isRelatedTo`'s untyped links are never routed to `relationship`/`sample_same_as`/
  `sample_symbiont_of` (untyped values are never routed).
- **`scientificName`, `name`, `description`, `identifier` (alias), `taxonomicRange`**: their
  natural homes (SCIENTIFIC_NAME, TITLE, DESCRIPTION, alias, TAXON_ID) are ENA sample-object
  fields outside the target scope (owner: no second set for now); the no-match comments say so.
- **Marine event start/end pairs** (`latitude_start` etc.): external — they need an *ordered*
  sampling path whose point order the record confirms (rubric "Referent check"); no source
  property provides one.
- **`original_geographic_location`**: `itemLocation` is asserted to it (closeMatch 0.55,
  conditional) under the target's own cultivated-specimen condition ("for use if the specimen is
  from a zoo, botanic garden, culture collection etc."); its latitude/longitude companions stay
  external (a coordinate's components alone do not establish the earlier origin).
- **`symbiont`, `relationship`, `sample_symbiont_of`, `sample_same_as`, `barcoding_center`,
  `gal`, `specimen_id`, `GAL_sample_id`, `proxy_voucher`, `proxy_biomaterial`, `bio_material`,
  `specimen_voucher`, `identified_by`, `identifier_affiliation`**: external with the known origin
  named (submitter / issuing lab / curated collection / taxonomic-identification role not declared
  by the source). No role or link conventions were invented.

### Checklist and protocol calls
- **Pre-mapping C4 (existing mappings) = `unknown`**: offline run, no supplied evidence
  (`protocol/prior_art.md` records the status as unknown, as the skill prescribes for this case).
- **C6 = `to be determined later`**, **C7 = `Locally`** (the set lives in this folder), **C11 =
  `not applicable`**, **C17 = `SSSOM`**, **C18 = `using a vocabulary`** (SKOS, per the skill),
  **C20 = `specific tool`** (the skill's scripts) — all recorded with notes.
- **Top sheet participant rows**: dates = today (2026-12-10), names/ORCIDs = `TODO: participant
  name` / `TODO: ORCID` (never invented), institution = "hackathon (institution to be named)",
  roles describe the actual situation (AI agent designer; no reviewers named; hosting/maintenance
  not performed). Document location `protocol/`, version 1.0.0.
- **Mapping sheet**: platform = the curation+assembly procedure; people = deferred (no ORCIDs
  exist yet); date = 2026-12-10; time = "about 3 agent-hours (AI designer; human review pending)"
  (an honest estimate of agent compute, labelled as such); output file = the built SSSOM (v0.1.0).
- **Review sheet**: all deferred, notes say "provisional (0 of 2)"; `mapping_set_version` 0.1.0
  and `protocol_version` 1.0.0 chosen (the first versions; the skill gives no starting values).
- **Hosting/Maintenance sheets**: all deferred with notes (nothing published yet; the owner
  decides).
- **Converter notes**: not wanted by the owner → no `mapping/test_records.tsv` and no
  `docs/converter-notes.md`; value handling stays out of the mapping (per SKILL.md phase 3).

### Environment
- **Python**: `python3` on PATH (miniforge 3.12) lacks PyYAML; `/usr/bin/python3` has it → all
  skill scripts were run with `/usr/bin/python3 -I` (the skill's pre-flight says to use another
  local interpreter in this case).
- **sssom-py**: not installed; owner said do not install → validation is by
  `validate_sssom.py` only (schema-driven SSSOM 1.0 conformance + project rules), as the skill's
  default for this case. Recorded in the protocol (use case decisions) and here.

## 2. Things in the skill that were unclear or missing

1. **The curation template has no example rows** (`assets/curation.template.tsv` is header only),
   so the `value_transformation` / `comment` style had to be taken from SKILL.md phase 3 and the
   rubric's "Writing transformations and comments" + worked checks. Fine, but a single worked
   example row in the template would reduce drift.
2. **`extract_bioschemas_type.py` joins the Sample 0.3-DRAFT declarations through the `http://`
   draft namespace** (that file's `@context` declares `http://discovery.biothings.io/...` while
   BioSample 0.2-DRAFT declares `https://...`). Both forms are kept in the inventory as required
   ("record all three forms rather than fixing them"); the curie_map needed a second prefix
   (`bioschemastypesdraftshttp`) for this. The skill's Pitfalls note the http/https issue for
   *markup*; the inventory side of it (two draft versions declaring different namespaces for the
   same properties) is not mentioned.
3. **`fill_checklist.py` has no notion of "this sheet's answers are all deferred by design"** —
   every expected cell needs a value or a `deferred` + note, which for a pre-review deliverable
   means writing 20+ `deferred` answers with nearly identical notes. Worked, but verbose.
4. **`snapshot.py` rewrites `promote.review_record` to a *relative* path** (`../../../review/...`)
   in the snapshot's config, pointing outside the snapshot directory. The snapshot is therefore
   *not* fully self-contained for a `--promote` rebuild (the live record must still exist); the
   `--extra review/review_record.md` copy is what makes the content available. For a non-promote
   rebuild (the checked one) this does not matter — the rebuild was byte-identical.
5. **The skill's suggested prefix template (`assets/prefixes.template.yaml`) matches the
   BioSchemas case exactly** (it already contains the two draft namespaces), but nothing in the
   skill text says "this template is for the BioSchemas case"; it reads like a generic example.
6. **Weighting note on rows**: the builder appends "Inherited from <category>: confidence = base
   × 0.75" to every weighted row's comment. Helpful; not documented in the skill text (only in
   the script).
7. **Strictness level and `exactMatch` for `collectionMethod → sample_collection_method`**: at
   level 2 the rubric allows exactMatch for a shared value type; the target's "PMID, DOI, url or
   text" menu is a superset of the source's Text, so no conversion can fail — scored 0.95
   (documented, no caveat beyond the ignored purpose clause). A stricter reading (the target's
   format menu is a "value list" of sorts) would say closeMatch; the rubric's "adds meaning is
   semantic: a validation rule, a value format ... is not added meaning" supports exactMatch.
   Flagged for reviewers.
8. **`mapping_set_version`/`protocol_version` starting values** are not prescribed by the skill;
   0.1.0 / 1.0.0 were chosen.
9. **No second set for the ENA sample object** was built (owner's call), so
   `assets/ena_sample_core_fields.tsv` was used only as the reference for where out-of-scope
   values go (named in the no-match comments), not as an inventory.

Checked and fine (no gap): `coverage_report.py`'s "Positive rows per predicate" line counts only
true positive rows (sentinel rows are excluded) — 26 positives here; the helper that generated the
curation TSV counts differently (it includes the 23 external target rows when it says "positive"),
which was a source of confusion during the build, not a skill bug.

## 3. Status

- Set `biosample-0.2-draft_to_erc000053.sssom.tsv` v0.1.0: **91 rows, validator exit 0**
  (0 errors; 3 expected warnings: TODO creator label, missing author, missing reviewer).
- Review: **provisional (0 of 2)** — no reviewers named; `review/review_record.md` records the
  pending state; justification `semapv:UnspecifiedMatching`, `author_id`/`reviewer_id` empty.
- Snapshot `mapping/versions/0.1.0/` rebuilds byte-identically (`cmp` clean).
- Open TODOs for humans: participant name(s), ORCID(s), licence choice, mapping_set_id
  registration, the two reviews, hosting and maintenance decisions.
