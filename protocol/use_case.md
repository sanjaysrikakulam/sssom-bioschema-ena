# Use case: BioSchemas BioSample → ENA Tree of Life sample checklist (ERC000053)

The use case behind the mapping (GBH2026 pre-mapping output 1), written 2026-12-08. Read it first if you want to
know why the crosswalk exists and what counts as done.

## Context
Sample records can be published on the web with BioSchemas markup (the `BioSample` type, 0.2-DRAFT, which
inherits from the BioSchemas `Sample` type, schema.org `BioChemEntity` and `Thing`). Genome projects in the Tree
of Life programme submit their samples to ENA with the checklist ERC000053, which requires ten mandatory
attributes (organism part, lifestage, project name, collected_by, collection date, geographic
location (region and locality), habitat, sex, geographic location (country and/or sea), collecting institution)
plus the sample object's TAXON_ID.

## Actors
- **Mapping creator** (GBH2026 participant, with AI assistance): builds and maintains the crosswalk.
- **Submitter / broker**: holds BioSchemas-marked-up sample records and wants to prepare ENA submissions.
- **Reviewers**: at least two independent assessors (narrative guide, review phase).

## Scenario
1. A submitter has a sample page with BioSchemas BioSample JSON-LD (usually with `"@context": "https://schema.org"`).
2. Using the crosswalk, they see for each ERC000053 field which BioSchemas property supplies it, how the value
   has to be transformed (`value_transformation`), how reliable that is (`confidence`) and which mandatory fields
   they still have to supply from elsewhere (coverage report).
3. Tool builders can implement a converter from the SSSOM rows (out of scope here).

## Scope
- In: all 60 properties listed on https://bioschemas.org/types/BioSample/0.2-DRAFT (own + inherited); all 42
  fields of ERC000053 (retrieved 2026-12-08); a supplementary set for the six ENA sample-object core fields.
- Out: value-level mappings (controlled value lists), a runnable converter, publication of the set.

## Success criteria
- Every source property and every target field has a reviewed disposition (mapped, or no-match with reason).
- The status of each mandatory ENA field is explicit (direct / conditional / lookup / external / gap).
- The SSSOM file conforms to SSSOM 1.0 and the protocol is recorded in the GBH2026 checklist.
- At least one independent review recorded; human sign-off pending is stated, not hidden.
