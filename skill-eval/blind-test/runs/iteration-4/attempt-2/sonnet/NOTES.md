# NOTES: calls made on the owner's behalf, and skill feedback

## Owner's decisions applied as given (BRIEF.md)
Scope (own + Sample + BioChemEntity + Thing; all 42 ERC000053 fields); inherited x 0.75 computed by the builder;
strictness level 2; SKOS predicates, source -> target, one row per pair, explicit `sssom:NoTermFound` rows, SSSOM/TSV;
conditional selector rows asserted as `relatedMatch` (base <= 0.60 for project-written conventions).

## Calls I made (nobody could be asked)
1. **Second set for ENA sample-object fields** (TAXON_ID, SCIENTIFIC_NAME, COMMON_NAME, TITLE, DESCRIPTION, alias): the
   brief says "all ERC000053 fields" but does not bound the target to the field list, and TAXON_ID is mandatory for any
   submission. Built as `bioschemas-biosample_to_ena-sample-core` (6 fields, 8 rows). Its subject coverage is off (only properties with a
   candidate); the same properties are `no-match` in the main set with a pointer to the companion.
2. **sssom-py not installed**, and no installs/downloads are allowed: validation by `validate_sssom.py` only (0 errors); `sssom validate` was not run.
3. **Licence CC-BY-4.0** for the sets (owner named none). Source licences remain `TODO` in `sources/manifest.tsv`.
4. **Identifiers:** ERC000053 and ENA sample XSD fields have no IRIs; I minted `ERC000053:<label>` and `ENASAMPLEXSD:<path>`,
   and `mapping_set_id` under `https://w3id.org/gbh2026/mappings/` (provisional, not registered). `object_source` CURIEs
   are minted too (`ERC000053:ERC000053`, `ENASAMPLEXSD:SAMPLE`) because the validator requires a CURIE.
5. **Justification** `semapv:UnspecifiedMatching`; creator/author/reviewer left `TODO` (no names or ORCIDs invented); review recorded as **pending (0 of 2)**.
6. **Typed identifier convention C1** (`propertyID` = ENA tag) for tolid, specimen_id, gal_sample_id, specimen_voucher,
   bio_material, culture_or_strain_id from both `identifier` and `alternateIdentifier`: 12 rows, base 0.50. `proxy_voucher`,
   `proxy_biomaterial` left external (different-specimen referent). `additionalProperty` mapped to nothing (generic carrier).
7. **Predicate choices to look at first:** anatomicalStructure/anatomicalSystem -> organism_part as `broadMatch` (target also
   covers "substance arising from an organism"); developmentalStage -> lifestage `closeMatch` (free text -> 23 values);
   locationOfOrigin as the *default* collection location, routed to `original_*` fields only on evidence of an earlier collection (C4);
   collector -> collecting_institution as a component `relatedMatch` (0.70); start/end marine coordinates left external.
8. **relationship** is fed by isRelatedTo/isPartOf/hasPart (0.55, text convention C3). sample_derived_from and sample_symbiont_of stay external
   because no source property names those relations.
9. **Joint** coordinate rows (latitude/longitude, original latitude/longitude): a project rule, not stated by the target.
10. **Not verified from pinned sources:** GeoCoordinates `latitude`, `longitude`, `elevation` (schema.org, not in `sources/`; elevation default unit metres
    from my knowledge); NCBI taxon id for *Vulpes vulpes* in the worked example (9627, not checked offline). The example record is invented.
11. **No prior-art search** (offline); `prior_art.md` says so and the checklist answer is `unknown`.
12. Pre-mapping answers C6 (to be determined later), C7 (Locally), C20 (specific tool), C12 (deferred) are my calls; Review, Hosting, Maintenance and the later Top-sheet columns are `deferred` with notes.
13. Filled workbook written to `protocol/GBH2026-mapping-checklist-filled.xlsx` (the original template is untouched).
14. `mapping_date` 2026-12-09 (today); time taken left "not measured".

## Result
Main set: 96 rows = 37 positive (28 relatedMatch, 6 exactMatch, 2 broadMatch, 1 closeMatch) + 43 source no-match + 16 target external. 26 of 42 targets mapped
(all 10 mandatory ones conditional, none direct, none external). Core set: 6 positive rows, 2 external. Both validate with 0 errors (3 expected warnings:
TODO creator, missing author, missing reviewer). Snapshot `mapping/versions/0.1.0` rebuilds byte-identically.

## Skill: unclear or missing
- The rubric's "Transport" rule (generic key/value stays external) and "Typed values from generic carriers" (asserted at <= 0.60) are hard to tell apart for
  `additionalProperty` vs `identifier`; I treated an identifier's `propertyID` as a type label and additionalProperty as transport. Worth one explicit example.
- Which `object_source` CURIE to use for a checklist without IRIs is not said; the validator only says "not a CURIE".
- A source property that is positive in one set and no-match in a companion set is allowed, but the skill does not say how to word the pointer; coverage_report treats sets separately.
- Core set needs `require_subject_coverage: false`; the skill implies it only in passing.
- `fill_checklist.py` reads `protocol_version` from the answers file; the template and questions doc do not mention it (the protocol.md printed "?" until added).
- The first build error for a prefix typo (`bioschemastypesdrafts` vs `...http`) is easy to hit because Sample properties use the http-form namespace; a hint in inventory_format.md would help.
- Top-sheet fields for people have no guidance for an AI-only run; I used TODO plus a note.
- The skill says to ask about sssom-py; in a non-interactive offline run the fallback is only implied.
