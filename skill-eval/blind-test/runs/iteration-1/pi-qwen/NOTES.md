# NOTES: designer's calls and skill gaps

Everything below that is **not** in `BRIEF.md` was decided by the agent (me) on the use-case owner's
behalf. The owner's four decisions (scope, ×0.75 weighting, strictness level 2, SKOS/direction/SSSOM
format) are recorded in `protocol/use_case.md` as the owner's.

## Calls made on the owner's behalf

1. **Justification and provenance.** `semapv:UnspecifiedMatching` with empty `author_id`/`reviewer_id`;
   `creator_label` is an explicit `TODO: …` placeholder so the validator keeps the gap visible (3
   warnings: TODO placeholder, missing author, missing reviewer — expected until a human signs). No
   names or ORCIDs were invented. (Owner said no reviewer exists for this run; the skill requires
   honest provenance, so promotion to `semapv:ManualMappingCuration` was not attempted.)
2. **Licence of the mapping contribution:** CC-BY 4.0 (`license` slot, checklist Pre-mapping C9/C10,
   Hosting C3 = "CC (cretative commons)" — the workbook's own spelling).
3. **`mapping_set_id`:** `https://w3id.org/gbh2026/mappings/bioschemas-biosample-to-ena-erc000053`,
   provisional and **unregistered** (registration is a hosting decision; said so in the set comment).
4. **Versions:** `mapping_set_version: 1.0.0`, `protocol_version: "1.0"` (first output of this set).
5. **`mapping_tool` / `mapping_tool_version`:** "LLM-assisted curation (pi agent, model qwen …) … skill
   scripts", version 0.1.0.
6. **Strictness level 2** was the owner's, but its *interpretation* in edge cases was mine, e.g.:
   - `sex → sex`, `dateCollected → collection date`, `collector → collected_by`,
     `collectionMethod → sample_collection_method`, `project → project_name` as **exactMatch** at level
     2 (concept same; value types differ only in form — entity→label, DateTime→ISO text — and the
     purpose clause "with the intention of sequencing" does not change the concept at level 2); each
     comment starts "Level 2 exactMatch:" and names the form difference.
   - `developmentalStage → lifestage` as **closeMatch** (free text → 23-value controlled list can
     lose meaning), `environmentalSystem → habitat` as **closeMatch** (target is free text but
     expects EnvO), `collector → collecting_institution` as **closeMatch** (institution must be
     *derived* when the collector is a person), `anatomicalStructure → organism part` as
     **broadMatch** (target explicitly broader: "part of organism's anatomy or substance … excludes
     cells").
   - Component extraction (`locationOfOrigin` → latitude/longitude/region/country) as
     **relatedMatch** per the method's component rule, not hierarchy predicates.
7. **All 20 base_confidence values** (0.6–0.9) are mine, scored per the rubric band definitions
   (0.90–1.00 unambiguous; 0.70–0.89 with a documented caveat; 0.50–0.69 needing interpretation or a
   condition). The builder then applied the owner's ×0.75 weighting to inherited properties
   (e.g. 0.8 → 0.6, 0.85 → 0.638, 0.65 → 0.488); I never typed weighted values.
8. **Event semantics** (set comment point 8): `dateCollected`/`locationOfOrigin` fill the collection
   event fields by default or when the record identifies the sampling event; a documented earlier
   ex-situ collection routes to the `original_*` fields, which have **no** source property and stay
   `external` (nothing was mapped *into* them from `dateCollected` — that would be a different event).
9. **Typed-identifier rows** (all `conditional`, all with a written propertyID contract — value per
   target, issuer, referent — and "never transfer silently" fallbacks):
   `alternateIdentifier → specimen_id` (0.65), `isPartOf → sample_derived_from` (0.7),
   `isRelatedTo → sample_symbiont_of` (0.65), `name → gal_sample_id` (0.65).
   `isPartOf → relationship` (0.6) and `isRelatedTo → sample_collection_method` (0.6, lower
   precedence alternative to `collectionMethod`) are interpretation rows and are the most likely
   reviewer targets.
10. **`identifier` and `additionalProperty` were mapped to nothing** on purpose: generic carriers can
    transport anything, and mapping them to every field would make gaps look covered. Instead their
    no-match comments document key conventions (`ToLID`, `specimen`, `gal_sample`, …) that a
    converter may use, and the corresponding target rows stay `external` with the candidate named.
11. **`submitter`, `maintainer`, `contributor` were *not* mapped to `collected_by`** (registrar /
    steward / generic contributor ≠ collector); each no-match comment says so.
12. **`name → gal_sample_id` is conditional**, not a blind copy: a descriptive display name must not
    be transferred (worked example Record A relies on this).
13. **Latitude/longitude rows are `joint`** (a coordinate without its partner is not transferred);
    the coverage report rates that target at the joint disposition.
14. **Reviewer route pre-filled as "minor"** in the checklist (Review C9) — only because no reviewer
    ran; the note says the route is the reviewer's to decide. Review C5–C8 = "other" (pending) with
    notes; the decision is **provisional (0 of 2)** and recorded as such in
    `review/review_record.md` and on the workbook.
15. **Host not available offline:** the workbook dropdown cells and all `deferred` answers carry
    notes naming who decides (use-case owner at the debrief).
16. **The two ENA XSDs in `sources/`** pin ENA *sample-object* fields (TAXON_ID, SCIENTIFIC_NAME, …)
    that are out of scope for an ERC000053-only set; they are hash-pinned in the manifest with a note
    but no second set was built (the skill says external targets belong in a separate set; the
    owner's scope decision covered "all ERC000053 fields" only).

## Things in the skill that were unclear, missing, or awkward

1. **Python environment, not the skill.** The skill says "stdlib Python 3.10+ and PyYAML", but the
   default `python3` (miniforge `delegate` env) has **no** PyYAML and no openpyxl. `/usr/bin/python3`
   (system 3.12.3, dist-packages PyYAML) works for every script, so all runs used it. No network was
   available to pip-install. (openpyxl was never needed: `fill_checklist.py` is stdlib-only by
   design.)
2. **`sources/` was pre-populated with no manifest.** The process starts by hashing the downloads;
   the brief's `sources/SOURCES.tsv` gave URLs/dates but not hashes or licences, so
   `sources/manifest.tsv` was created (URL + date copied from SOURCES.tsv; sha256 from
   `manifest.py hash`; licences from the files themselves — the bioschemas.org page footer links
   CC BY-SA 4.0, which I recorded verbatim rather than assuming CC-BY for the BioSchemas JSON-LD).
3. **The BioChemEntity/Thing fallback is a convention, not declared.** Only the 8 own and 37 Sample
   properties are declared in the two JSON-LD files; the 16 BioChemEntity/Thing properties fall back
   to their `schema.org` links (`http://schema.org/<name>`). The set comment (point 6) documents
   this join. It means a row like `schema:taxonomicRange` denotes the schema.org link, not a
   BioSchemas declaration.
4. **`scientificName` appears only in the BioSample own group** (not re-listed under Sample on the
   page), so only one source entity exists and only one no-match row was needed; the type page
   otherwise lists it once. (The skill's example config expected 7/5/37/11, which matches what the
   extractor produced, so nothing was off.)
5. **Review route dropdown quirk confirmed.** The Review C9 list is split at every comma; the
   checklist doc's advice (answer the short form, explain in the note) is what was followed.
6. **Checklist "Top sheet" participant cells have no dropdown**, so free text ("AI agent (pi, qwen)
   - no human participant in this run") is used rather than "deferred" for what *did* happen;
   "deferred" is used for phases that did not.
7. **`fill_checklist.py` note merging:** notes for several cells in one row (Top sheet B2..F2 etc.)
   are merged into the single notes cell of that row; read-back of the answer cells was verified
   (81/81 OK), note cells visually checked.
8. **`coverage_report.py` "lookup" status** for `lifestage` comes from the row's *disposition*
   (lookup = needs an external service / controlled-list resolution), while the predicate is
   closeMatch — the two axes can look inconsistent to a reader; both are documented per row.
9. **`subject_type` in the header would mis-type the `NoTermFound` sentinel rows**, so it is set
   per row by the builder (config `subject_type: rdf property` is written on real-subject rows only);
   this matches the skill's pitfall list.
10. **Snapshot immutability:** the snapshot had to be deleted and recreated after a config comment
    fix (the tool refuses to overwrite; that is intended).
11. **`worked_example.md` was referenced by the coverage report before it existed** (the report only
    links the filename); the example was written in the same phase. No tooling issue, just ordering.
12. **No `predicate` config key was needed** (the default five SKOS mapping predicates are exactly
    the ones used, incl. on no-match rows).

## Verification performed before reporting done

- `build_sssom.py` exit 0 (90 rows); `validate_sssom.py --config` exit 0 — **0 errors**, 3 expected
  warnings (TODO creator, missing author, missing reviewer).
- Inventory counts match the source documents: 60 properties = 7/5/37/11 (type page roster ==
  JSON-LD declarations); 42 fields = 10 mandatory / 3 recommended / 29 optional (checklist XML).
- Curation decisions: 20 positive (exactMatch 7, closeMatch 4, broadMatch 1, relatedMatch 8) + 46
  source no-match + 24 target external = 90 rows; every one of the 60 source entities and 42 target
  fields appears in exactly one decision (builder enforces coverage; no duplicate pairs).
- Snapshot `mapping/versions/1.0.0/` rebuilt in a temp dir from its own config: **byte-identical**
  (`cmp`), and the rebuilt file validates 0 errors.
- Filled workbook regenerated and read back: all 81 answer cells match the answers file.
- `sources/manifest.tsv` checks OK; `protocol/checklist_answers.yaml` passes `--check-only`.
