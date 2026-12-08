# NOTES: calls made on the owner's behalf, and skill gaps

Run: non-interactive, 2026-12-08, Claude Code agent (claude-sonnet-5-5). Mapping set 0.1.0, protocol 0.1.0.
Review status: **pending, provisional (0 of 2)**. No independent reviewer ran; nothing was invented (names, ORCIDs and
review outcomes are `TODO` / `deferred`).

## Outputs
- `inventory/source_properties.tsv` (60 properties: 7 BioSample / 5 BioChemEntity / 37 Sample / 11 Thing) and
  `inventory/target_fields.tsv` (42 fields: 10 mandatory / 3 recommended / 29 optional). Both match the type page and the XML.
- `mapping/curation.main.tsv` (90 rows), `mapping/set_config.main.yaml`,
  `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv`.
- Validator: 0 errors, 3 expected warnings (TODO creator, no author, no reviewer).
- `mapping/coverage_report.md`, `mapping/worked_example.md`, snapshot `mapping/versions/0.1.0/` (rebuilt from the
  snapshot in a temp dir: byte-identical).
- `protocol/` (use_case, prior_art, checklist_answers.yaml, protocol.md), `GBH2026-mapping-checklist-filled.xlsx`,
  `review/review_record.md` (pending), `sources/manifest.tsv` (sha256 check OK).

Result: 25 positive rows: exactMatch 5, closeMatch 1, broadMatch 2, narrowMatch 4, relatedMatch 13. 45 source properties
and 20 target fields have `sssom:NoTermFound` rows (all 20 target ones `external`, none `gap`). All 10 mandatory
target fields have at least one candidate source (see coverage report): direct: organism part, collected_by, habitat,
sex; conditional: lifestage, project name, collection date, region and locality, collecting institution; lookup:
country and/or sea. The recommended `specimen_voucher` has no source (external).

## Calls I made (the owner should check these)
1. **Scope of "all ERC000053 fields":** only the 42 checklist fields. The ENA sample-object fields outside the checklist
   (TAXON_ID, SCIENTIFIC_NAME, alias, TITLE, DESCRIPTION; `assets/ena_sample_core_fields.tsv`) are not mapped; the skill
   says to put them in a separate set. Consequence: `scientificName`, `taxonomicRange`, `name`, `description` are
   no-match rows whose comments name the candidate there. A second set is the obvious next step.
2. **Licence:** CC BY 4.0 for the mapping (not stated by the owner). The BioSchemas page carries a CC BY-SA 4.0 notice;
   I did not verify what it covers. Source licences in `sources/manifest.tsv` are marked "not verified offline".
3. **Versions and dates:** set and protocol version 0.1.0; date 2026-12-08; justification `semapv:UnspecifiedMatching`
   (AI-drafted); `mapping_set_id` is a provisional unregistered w3id IRI; `ERC000053:<field>` CURIEs are minted here.
4. **Event semantics:** `dateCollected`/`locationOfOrigin` go to the collection-event fields by default; a documented
   earlier origin of an ex-situ specimen goes to `original_*` (separate relatedMatch rows, score 0.5, conditional).
   Date values must satisfy the ENA regex, which allows `Z` and `+h[h]` but not `+hh:mm` or fractional seconds
   (the field description itself shows `+00:00`; the regex wins).
5. **Predicate calls that could go the other way:** anatomicalStructure/System -> organism part as broadMatch (the target
   also covers substances); environmentalSystem -> habitat exactMatch (target wording is about the location of the
   material); collector -> collected_by exactMatch (object -> name) and collector -> collecting institution relatedMatch
   (component); collectionMethod -> sample collection method exactMatch ("conditions and methods" read as wording only
   at level 2); developmentalStage -> lifestage closeMatch (23-value list); project -> project name relatedMatch
   (component), studyTitle -> project name relatedMatch (0.5, fallback); isRelatedTo -> relationship narrowMatch;
   isPartOf -> sample_derived_from relatedMatch (0.5, containment is not derivation); sameAs and alternateIdentifier ->
   sample_same_as narrowMatch (only INSDC accessions); locationOfOrigin -> country/region/lat/long/elevation relatedMatch.
6. **Typed identifiers:** the only propertyID contracts defined are `ToLID` (-> tolid) and `INSDC accession`
   (-> sample_same_as), both on alternateIdentifier. `identifier`, `additionalProperty` are no-match (generic carriers).
   specimen_id, gal_sample_id, vouchers, proxy_* and bio_material stay `external`: I invented no proxy link and no
   key/value convention.
7. **No role invention:** sample_coordinator(_affiliation) stay `external`; maintainer, contactPoint, contributor are
   no-match with the candidate named.
8. **Scores:** base scores 0.5-0.9 by the rubric bands; the builder applies x0.75 to the 53 inherited properties
   (e.g. dateCollected 0.9 -> 0.675); BioSample's own properties keep theirs.
9. **Checklist answers:** Pre-mapping C4 "unknown" (offline, no prior-art search); C6 "to be determined later"; C7 "Locally";
   C9 licence "other" (designer's call); C11 "not applicable"; C20 "other" (AI draft, no human curation). Review,
   Hosting, Maintenance and the later Top-sheet columns are `deferred` with notes. Mapping C8 "time taken" says "not recorded".
10. **No review:** the validator, coverage report and rebuild comparison are my self-checks and count as 0 of 2.
    `review/review_record.md` says so. `--promote` was not run.

## Unclear or missing in the skill
- `assets/set_config.template.yaml` is a filled example for exactly this project (ERC000053, weighting 0.75, level 2, Codex
  review rounds, version 1.4.2). Its header says "not defaults", but the pre-filled text is easy to copy by mistake.
  I rewrote the config text instead of reusing the template's review and version statements.
- The brief fixes level 2 while the skill says "use level 3 if nobody can be asked"; the skill does not say what
  to do when the brief supplies the level (I kept the brief's level 2).
- "All ERC000053 fields" vs the skill's "separate set for core fields": no guidance on whether the checklist-only
  scope counts as complete. See call 1.
- `fill_checklist.py --check-only` requires a separate note for every `deferred` cell (37 here); there is no way to
  mark a whole phase deferred with one note. I generated the notes per phase.
- No guidance on what to put in Review C5-C8 and the Top-sheet participant cells when no review or person exists
  (I used `deferred` / `TODO`).
- `sources/SOURCES.tsv` has no sha256 or licence column, so `manifest.tsv` had to be built by a throwaway script; the
  skill has `manifest.py hash` but no command that writes the manifest from a SOURCES file.
- `extract_bioschemas_type.py` keeps the BioSample JSON-LD (https://discovery...) and Sample JSON-LD (http://discovery...)
  as two prefixes and BioChemEntity/Thing as `schema:`; the skill documents this but nothing in the rubric says whether
  to weigh properties by the group in the output (the builder does, by `inherited`).
- The rubric says a component extraction is relatedMatch, but also lists broadMatch/narrowMatch for "target is broader/
  narrower"; for rows that are both (alternateIdentifier -> sample_same_as: narrower target, accession extraction) I chose
  narrowMatch. A tie-break rule would help.
- `skos:exactMatch` on no-match rows is odd for readers; the skill explains it but the coverage report does not exclude
  them from the "exactMatch" count in a raw `cut | uniq` of the file (it does in its own summary: 5 positive exact rows, not 70).
- No tool to measure "time taken"; left as "not recorded".
