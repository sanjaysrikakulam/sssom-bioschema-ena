# Use case: BioSchemas BioSample (10 properties) -> ENA default sample checklist ERC000011

Protocol version 1.0 (2026-12-08). Status: draft, AI-curated, provisional review (1 of 2).

## Actors
- Data provider: publishes sample descriptions as BioSchemas BioSample (0.2-DRAFT) JSON-LD markup on a web page or in a catalogue.
- Submitter / converter: turns that markup into an ENA sample submission (ENA sample XML or the ENA web form) using the default checklist ERC000011.
- ENA (target archive): validates the submission against ERC000011 (2 mandatory fields: `collection date`, `geographic location (country and/or sea)`).
- Curator (here: an AI agent, Claude Code, model claude-opus-5-5) and reviewers (2 required by the GBH2026 narrative guide; none human yet).

## Scenario
A converter reads a BioSample record and fills as many ERC000011 attributes as the record supports, then tells the
submitter what is still missing. The crosswalk says, per property, which ENA field it can fill, under which
condition and with which conversion, and lists ENA fields that cannot be filled from the BioSample record.

## Scope (user's decision)
- Source: 10 properties of BioSchemas BioSample 0.2-DRAFT: own `scientificName`, `sex`, `developmentalStage`,
  `anatomicalStructure`; inherited from Sample 0.3-DRAFT `dateCollected`, `collector`, `locationOfOrigin`,
  `environmentalSystem`; inherited from schema.org Thing `identifier`, `name`. The other 50 properties on the type
  page are out of scope (full inventory kept in `inventory/source_properties.all.tsv`).
- Target: all 30 fields of ENA checklist ERC000011 as retrieved (2 mandatory, 28 optional).
- Every one of the 10 properties and every ERC000011 field is either mapped or explicitly unmapped (no-match / external / gap).

## Out of scope
- ENA core sample fields outside the checklist (`SAMPLE_NAME/TAXON_ID`, `SAMPLE_NAME/SCIENTIFIC_NAME`, `TITLE`, `@alias`).
  They are the natural home of `scientificName`, `name` and `identifier`. A separate core set needs the ENA sample XSD
  pinned in `sources/`; retrieval failed (no network in this run), so it was not built (see NOTES.md).
- Value-level mappings (e.g. sex vocabularies, INSDC country list lookups) beyond what `value_transformation` describes.

## Success criteria
1. SSSOM 1.0 file builds from the curation table and passes `validate_sssom.py` with exit 0.
2. Coverage: 10/10 source properties and 30/30 target fields decided; status of both mandatory fields stated.
3. A worked example shows one record that yields both mandatory fields and one that fails.
4. Review record exists; decision marked provisional until two independent reviewers have assessed the same version.
