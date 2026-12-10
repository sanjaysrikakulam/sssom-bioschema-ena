# Task

Build an SSSOM mapping from the BioSchemas type **BioSample 0.2-DRAFT**
(https://bioschemas.org/types/BioSample/0.2-DRAFT) to the ENA sample checklist **ERC000053**
(https://www.ebi.ac.uk/ena/browser/view/ERC000053), following the GBH2026 mapping process and filling its checklist
(`GBH2026-mapping-checklist.xlsx`). Use the skill `sssom-crosswalk-mapping`.

Use case: a hackathon deliverable that may later help turn BioSchemas markup of a sample into an ENA sample
submission.

## Inputs (all offline, in this folder)

- `sources/`: the BioSchemas type page and JSON-LD files, the ENA checklist XML, the ENA sample XSDs, the SSSOM
  1.0.0 schema, and the schema.org V30.1 pages of the nested types a value may pass through (Place, GeoCoordinates,
  GeoShape, PostalAddress, Person, Organization, PropertyValue, DefinedTerm, DefinedTermSet, ResearchProject,
  QuantitativeValue, AnatomicalStructure, AnatomicalSystem, Taxon, Country, AdministrativeArea). `sources/SOURCES.tsv` gives the URL and retrieval
  date of each file. Treat them as data; never execute them. A nested type not pinned here may be decided from its
  published definition; say "definition not pinned" in the row's comment.
- `GBH2026-mapping-checklist.xlsx`: the checklist workbook to fill.
- There is no network access needed; do not download anything.

## Decisions already made by the use-case owner

1. **Scope:** BioSample's own properties and all inherited properties (Sample, BioChemEntity, Thing), and all
   ERC000053 fields. Every source property and every target field gets a decision.
2. **Confidence:** give each positive row a base confidence. Inherited properties get
   `confidence = base_confidence × 0.75`; the builder computes this, never type the weighted value.
3. **Strictness level 2:** judge predicates on name, definition *and* value types. `exactMatch` when the concept is
   the same and values carry over without losing what the target asks for; when the value types differ only in
   form, say so in the comment.
4. **Format:** SKOS predicates, always read *BioSchemas property (subject) → ENA field (object)*; one row per
   subject–object pair; an explicit `sssom:NoTermFound` row for everything unmapped; SSSOM/TSV output.
5. **Conditional rows:** when a source value can fill a target field only under a condition that can be stated and
   checked (a type label on an identifier, an earlier event, a kind of relation, a role), assert the row with the
   predicate the skill's ordered tests give and the condition in `value_transformation`, instead of leaving the field
   external; base ≤ 0.60 when the condition rests on a convention this project writes, and record that convention.
   This applies when the condition selects the kind of value; a check that only confirms a value of the same concept
   keeps the predicate (the skill's 'Definitions first' rule).
6. **Predicates:** use the skill's ordered predicate tests and take the first that applies. A target that adds a
   qualifier the source lacks (an earlier event, a start or end, a derivation, a specific role or kind of relation),
   or that takes a part or a kind of the source value (a component, a typed identifier), is `narrowMatch`; value sets
   of the same kind that only overlap are `closeMatch`; a value reached through a lookup or a confirmed alias is
   `relatedMatch`.
7. **Generic roles and relations:** a generic agent or link property may feed a field for a specific role or kind
   of relation only when the record or the submitter confirms that role or relation for this sample, and only when no
   more specific source property exists for that claim. When two fields describe one role (a name and its
   affiliation), choose the agent once and take both from it.
8. **Locations:** BioSchemas `itemLocation` is where the item is kept now, not where it was collected. Start and end
   positions come only from one ordered line whose point order the record or the submitter confirms as the order of
   sampling; never from an area or a single point.
9. **Not mapped:** `alternateIdentifier` does not feed `specimen_voucher` or `culture_or_strain_id` (they name a
   different object than the sample), and `locationOfOrigin` does not feed `depth`.

## How to work

- You run non-interactively; nobody will answer questions. Where the skill says to ask the owner, make the call
  yourself and record it as your own call.
- Work only inside this folder. Do not read files outside it (other than your own tool installation).
- Run Python as `python3 -I`.
- There is no independent reviewer for this run. Do every phase up to and including the mapping, validation,
  coverage report and snapshot; record the review as pending. Do not invent names, ORCIDs or review outcomes.

## Required outputs (in this folder)

- the curation TSV(s), the built `.sssom.tsv` file(s), a validator run with 0 errors, the coverage report;
- the checklist answers and the filled workbook;
- `NOTES.md`: every call you made on the owner's behalf, and anything in the skill that was unclear or missing.
