# NOTES — calls made on the owner's behalf, and feedback on the skill

The run was non-interactive and offline. Everywhere the skill says "ask the owner", the brief supplied the answer for
decisions 1–9 (see `protocol/use_case.md`); everything else is recorded here as a **curator's call** the owner should
check. Nothing here is presented as the owner's decision, and no person, ORCID or review outcome was invented.

## A. Curator's calls

1. **Target scope bounded to ERC000053.** The brief scopes the target to "all ERC000053 fields", so I did **not**
   build the second set for the ENA sample object (TAXON_ID, SCIENTIFIC_NAME, COMMON_NAME, TITLE, DESCRIPTION,
   alias). Values that belong there are named in the no-match comments (`scientificName`, `taxonomicRange`,
   `description`). If the owner wants the sample object covered, `assets/ena_sample_core_fields.tsv` is ready for a
   second set with its own config.
2. **Licence: CC BY 4.0** for the mapping set (the owner gave none). Provisional; recorded in the protocol (C9, C10)
   and in the set header. The source documents keep their own licences (`sources/manifest.tsv`; most are still
   `TODO` because the files themselves do not state one).
3. **`mapping_set_id` is provisional and not registered** (`https://w3id.org/gbh2026/…`). Registering it with w3id is
   the owner's step.
4. **Project-written conventions** (`protocol/conventions.md`, C1–C6): the ToLID key contract, the GAL-assigned name
   confirmation, the "one generic agent per role" table, the ordered-path rule for the marine positions, the
   ordinary-vs-earlier-event rule, and the exclusion of `itemLocation`/`locationCreated` from the collection place.
   These are mine; each row that depends on one says so, and each is capped at `base_confidence` 0.60.
5. **Which generic agent property serves which role** (conventions C3): `collector` → `collected_by` and
   `collecting_institution`; `contactPoint` → `sample_coordinator`(+affiliation); `contributor` → `identified_by`
   (+`identifier_affiliation`), `gal` and `barcoding_center`. `submitter` and `maintainer` are deliberately unused:
   they name other roles, and using them would give one single-valued field two competing claims. The four
   `contributor` rows sit at the floor score (0.50) because only some contributors qualify and the submitter supplies
   the role.
6. **Generic-link rows.** I asserted three `isRelatedTo` rows (`sample_symbiont_of`, `sample_same_as`,
   `sample_derived_from`): the accession is *transferred from the linked item* and only the relation kind is
   confirmed. I left `relationship` and `symbiont` **external**: their values are a kind word and a Y/N flag that
   the submitter types in, so they are submitter input, not a transferred source value.
7. **`identifier` → `tolid`**, not `alternateIdentifier`. The ToLID is the sample's identifying value; an
   "additional" identifier is the wrong carrier, and an untyped value is never routed.
8. **`specimen_id` stays external.** `alternateIdentifier`/`identifier` name the sample record/instance and are
   untyped, so they cannot be shown to identify the *physical specimen*. Same referent reasoning the owner used for
   `specimen_voucher`/`culture_or_strain_id`; I applied it rather than inventing a selector.
9. **Predicate calls a reviewer may contest** (all argued in the row comments):
   `anatomicalStructure`/`anatomicalSystem` → `organism_part` as **`broadMatch`** (the target also accepts
   substances, so it is the wider field, not exact); `collector` → `collecting_institution` as **`narrowMatch`**
   (the affiliation is a narrower relation of the collector, not the collector itself); `contributor`/`contactPoint`
   role rows as **`narrowMatch`** at 0.50–0.55.
10. **Scores** are mine, from the rubric's bands; base 0.85 for exact rows with a documented caveat, 0.70–0.80 for
    component rows, 0.50–0.55 for confirmed roles and project conventions. No base confidence is below 0.50.
11. **Dates.** `mapping_date` and the phase dates are 2026-12-09, the sandbox date; the source files carry
    2026-12-08/09, as listed in `sources/manifest.tsv`.
12. **Snapshot 0.1.0 was regenerated before any review** (never edited in place) after two pre-review corrections:
    the disposition of `sex → sex` changed from `direct` to `conditional` (a `DefinedTerm`/URL value may lack a
    name), and the no-match comments of `bio_material`, `proxy_voucher` and `proxy_biomaterial` were reworded after
    the external pass to name `isRelatedTo` as a considered candidate and say why it is not asserted. A third
    correction lets `elevation` also read `GeoShape.elevation` (the pinned GeoShape page defines it), not only
    `GeoCoordinates.elevation`. No review exists, so no released version was changed; the version number was not
    bumped.

## B. Tooling and validation status

- **Reproducing the inventories:** the prefix map the source extractor needs is kept at
  `inventory/source_prefixes.yaml`; the commands are:
  `/usr/bin/python3 -I $S/extract_bioschemas_type.py --html sources/bioschemas_BioSample_type_v0.2-DRAFT.html --jsonld sources/bioschemas_BioSample_type_v0.2-DRAFT.jsonld sources/bioschemas_Sample_type_v0.3-DRAFT.jsonld --prefixes inventory/source_prefixes.yaml --own-group BioSample --out inventory/source_properties.all.tsv`
  (60 properties: BioSample 7, BioChemEntity 5, Sample 37, Thing 11; all 60 are in scope, so
  `inventory/source_properties.tsv` is a copy) and
  `/usr/bin/python3 -I $S/extract_ena_checklist.py --xml sources/ENA_ERC000053.xml --prefix ERC000053 --out inventory/target_fields.tsv`
  (42 fields: 10 mandatory, 3 recommended, 29 optional).
- **PyYAML** is not importable in the default `python3` (`~/miniforge3/envs/delegate/bin/python3`), so
  every command ran with `/usr/bin/python3 -I`, which has PyYAML 6.0.1 (the brief says `python3 -I`; this is the
  same interpreter flag with the local interpreter that has PyYAML).
- **sssom-py** is not installed (`sssom --version` fails) and this run must not download anything, so the reference
  validator was not run. Validation used `validate_sssom.py` against the pinned SSSOM 1.0.0 schema: **0 conformance
  errors, 0 project errors, 3 warnings** (a TODO creator label; the missing `author_id` and `reviewer_id`, left
  deliberately until a human signs). To run the reference check later: `bash scripts/setup_sssom_py.sh` then
  `.venv/bin/sssom validate <file>`.
- **No independent reviewer** was available, so the review is **pending (0 of 2)**; `review/review_record.md` says
  so and `review/mapping-review-01-prompt.md` is ready for the first reviewer.
- The snapshot rebuilds byte-identically from its own inputs (`cmp` OK) and validates with 0 errors.

## C. What was unclear or missing in the skill

1. **`subject_type` in the header vs on rows.** SKILL.md warns that a header `subject_type` also types the
   `sssom:NoTermFound` sentinel, while `set_config.template.yaml` suggests a top-level `subject_type:` key. The
   builder does the right thing (row-level, sentinel rows empty), but the docs read as contradictory until you read
   `build_sssom.py`. A one-line statement "put it in the config's top-level `subject_type`, the builder writes it per
   row" would remove the doubt.
2. **SKOS direction of `broadMatch`/`narrowMatch`.** The rubric's usage is correct SKOS (object broader →
   `broadMatch`), but because "narrowMatch says the target is the narrower concept" reads like the opposite of the
   usual "subject is narrower" phrasing, a single sentence with the SKOS definition ("`X broadMatch Y` = Y is the
   broader concept") would prevent sign errors. This is the highest-risk detail in the whole method.
3. **Where the strictness level belongs in the checklist.** The checklist cell C18 asks for the *relationship
   terms*, not the strictness level; the skill requires the level in "the Pre-mapping C18 note". I put both in C18's
   answer/note, but a reader may look for a dedicated strictness cell that does not exist.
4. **The review prompt template starts with a horizontal rule and a "how to run" preamble**, so a script that
   concatenates the whole file (as `cat` in the example does) also sends the meta-instructions to the reviewer. Minor,
   but a clear "body starts after the rule" marker would help.
5. **`snapshot.py` is not self-contained for provenance.** It copies the outputs and the inputs the builder needs
   (inventories, curation, configs, schema) but not `sources/` or `sources/manifest.tsv`, so a snapshot cannot prove
   which raw files the inventories came from. The skill says "every input"; adding the manifest (or the sources) would
   make that true.
6. **`disposition` for a same-concept row whose value may be an object without a name.** The rubric lists "an object
   that may lack a name" as making a local path `conditional`, but the worked examples score such rows as if
   `direct`. I applied `conditional` (row `sex → sex`), which changes the coverage status of a mandatory field; an
   example would settle it.
7. **The ENA sample object vs the checklist.** The skill tells you to ask whether to map the sample-object fields as
   a second set; the brief's scope answer settled it, but the skill could name the `assets/ena_sample_core_fields.tsv`
   file directly in the workflow step (it is only mentioned in "Assets").
8. **`fill_checklist.py` notes are per answers-row, not per cell.** For the Top sheet (B..F are one row of phases)
   five notes are concatenated into one cell G, which is workable but verbose; the skill's "every `deferred` answer
   needs a note" makes the Top sheet heavy when most of it is genuinely undecided.
9. **No guidance on the case where the owner's decisions forbid the only candidate** (`locationOfOrigin` →
   `depth`, `alternateIdentifier` → `specimen_voucher`). `external` is the right choice; a sentence saying so would
   remove the temptation to call it a `gap`.
