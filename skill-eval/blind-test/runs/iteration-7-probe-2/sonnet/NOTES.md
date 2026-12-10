# NOTES: calls made on the owner's behalf, and skill feedback

Nobody could be asked, so everything below that is not in BRIEF.md is my (the AI agent's) call. The reasoned list with options is in `protocol/owner_questions.md`; the conventions are in `protocol/conventions.md`.

## Owner's answers used as given (BRIEF.md)
Source scope: BioSample own + all inherited (60 properties: 7 own, 53 inherited). Strictness 2. Conditional rows: assert. Target: ERC000053 field list only (42 fields: 10 mandatory, 3 recommended, 29 optional), no second set. Weighting: inherited × 0.75. No reviewers. No converter notes. sssom-py not installed.

## My calls
1. **Licence:** none chosen → `https://w3id.org/sssom/license/unspecified`; Pre-mapping C9 "no". Source manifest licences stay `TODO` (not checkable offline).
2. **People:** `creator_label: TODO: participant name`; no ORCIDs, no reviewers; review record "provisional (0 of 2)"; Review, Hosting, Maintenance cells are `deferred` with notes. Justification `semapv:UnspecifiedMatching`, empty author/reviewer; no `--promote`.
3. **Set id** `https://w3id.org/gbh2026/mappings/bioschemas-biosample-0.2-draft_to_ena-erc000053` is provisional and unregistered. Target ids `ERC000053:<field>` are minted here; `ena:ERC000053` is the object_source CURIE.
4. **Prior art:** status "unknown" (offline, nothing supplied). Pre-mapping C20 answered `other` (AI curation, scripts for assembly) rather than "human-in-the-loop", since no person has reviewed.
5. **Conventions C1–C6** (identifier keys "ToLID" and "GAL_sample_id"; role confirmation for maintainer/contributor; relation confirmation for isRelatedTo; original-collection routing; ordered GeoShape line for start/end; INSDC namespaces for sameAs). Needed because "assert" requires them; all scores ≤ 0.60.
6. **Two readings of `locationOfOrigin`/`dateCollected`:** literal reading to the ordinary fields; the `original_*` fields as conditional earlier-event rows.
7. **Predicates at level 2:** 5 exactMatch (sex, collector, dateCollected, environmentalSystem, project), 34 narrowMatch, 2 broadMatch (anatomicalStructure/System → organism_part), 1 closeMatch (developmentalStage → lifestage). `collectionMethod` is narrowMatch and `anatomicalStructure` is broadMatch on scope grounds; `project` is exactMatch reading "within which the sequencing was organized" as a purpose clause.
8. **Transport:** `additionalProperty` is a no-match row (free key/value carrier); `depth`, `symbiont`, `barcoding_center`, `specimen_id`, `culture_or_strain_id` are `external`. `specimen_id`'s candidate (typed identifier) was not asserted: the specimen is a linked object (rubric "Linked items").
9. **hasPart/isPartOf** are no-match: part-whole is not the kinship/derivation the target fields ask for. `isRelatedTo` carries those with a submitter-confirmed relation.
10. **Organism name/taxon** (scientificName, taxonomicRange), `name`, `description` are no-match with a pointer to the ENA sample object, since the target is bounded.
11. Worked example is invented data, labelled as such.

## Results
- 91 rows: 42 positive (5 exact, 34 narrow, 2 broad, 1 close), 44 source no-match, 5 target external. All 10 mandatory fields have a positive row (conditional or lookup); none is a gap.
- `validate_sssom.py`: 0 errors, 3 expected warnings (TODO creator, author and reviewer missing). sssom-py not run (not installed, owner said no).
- Snapshot `mapping/versions/0.1.0`; rebuilt from its own config in a temp dir, output byte-identical (`cmp`). Manifest check OK. Workbook `protocol/GBH2026-mapping-checklist-filled.xlsx` and `protocol/protocol.md` regenerated; `--check-only` passes. I only checked the filled workbook by reading back one sheet's strings and the generated `protocol.md`, not in Excel.

## Skill: unclear or missing
- The coverage report's last column ("Submitter must still supply / note") just repeats `value_transformation`; for conditional rows that reads as an instruction to the submitter, which it is not.
- The coverage report lists only mandatory and recommended fields; optional fields appear only as counts.
- The skill gives no rule for a source carrier mapped to a target through `alternative` rows when the target is single-valued and the conditions of two sources overlap (I wrote precedence in `value_transformation`).
- The inventory extractor labels the 37 properties of `Sample` as inherited from "Sample" while the HTML page groups were not independently counted; I trusted the JSON-LD/HTML join. Two range conflicts (scientificName: TaxonName on the page; associatedPhenotype: Phenotype) are carried into row comments by the builder.
- `manifest.py add` needs one call per file (no batch from SOURCES.tsv); I looped.
- No guidance on whether a no-match comment may state the owner-declined/eligibility reasoning for hasPart/isPartOf-style links; I put it in the comment.
- `--check-only` demands a note per `deferred` cell, which makes the Top sheet notes repetitive (21 near-identical notes).
