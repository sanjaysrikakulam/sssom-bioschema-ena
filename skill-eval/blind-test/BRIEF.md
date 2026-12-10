# Task

Build an SSSOM mapping from the BioSchemas type **BioSample 0.2-DRAFT** to the ENA sample checklist **ERC000053**,
following the GBH2026 mapping process, and fill its checklist workbook. Use the skill `sssom-crosswalk-mapping` for
every phase.

Use case: a hackathon deliverable that may later help turn BioSchemas markup of a sample into an ENA sample submission.

## Inputs (offline, in this folder)

- `sources/`: the source, target and nested-type definitions and the SSSOM schema; `sources/SOURCES.tsv` gives each
  file's URL and retrieval date.
- `sources/` also holds the schema.org definitions of the nested types a value may pass through: Place,
  GeoCoordinates, GeoShape, PostalAddress, Person, Organization, PropertyValue, DefinedTerm, ResearchProject,
  QuantitativeValue, DefinedTermSet, AnatomicalStructure, AnatomicalSystem, Taxon, Country, AdministrativeArea.
- `GBH2026-mapping-checklist.xlsx`: the checklist workbook to fill.

## The owner's answers

- Source scope: BioSample's own properties and all inherited properties.
- Strictness level: 2.
- Conditional rows: assert.
- Target scope: the ERC000053 field list only; no second set for the ENA sample-object fields, for now.
- Weighting: inherited properties × 0.75.
- Reviewers (people): none named.
- Converter notes: not wanted.
- Install the reference validator sssom-py: no; it is not installed.

## How to work

- Nobody will answer questions. Where the skill says to ask the owner, make the call yourself and record it as yours.
- Work only inside this folder. Download nothing.
- Don't invent names, ORCIDs or review outcomes.

## Outputs (in this folder)

- the curation TSV(s), the built `.sssom.tsv` file(s), a validator run with 0 errors, the coverage report;
- the checklist answers and the filled workbook;
- `NOTES.md`: every call you made on the owner's behalf, and anything in the skill that was unclear or missing.
