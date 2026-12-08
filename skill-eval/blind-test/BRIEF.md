# Task

Build an SSSOM mapping from the BioSchemas type **BioSample 0.2-DRAFT**
(https://bioschemas.org/types/BioSample/0.2-DRAFT) to the ENA sample checklist **ERC000053**
(https://www.ebi.ac.uk/ena/browser/view/ERC000053), following the GBH2026 mapping process and filling its checklist
(`GBH2026-mapping-checklist.xlsx`). Use the skill `sssom-crosswalk-mapping`.

Use case: a hackathon deliverable that may later help turn BioSchemas markup of a sample into an ENA sample
submission.

## Inputs (all offline, in this folder)

- `sources/`: the BioSchemas type page and JSON-LD files, the ENA checklist XML, the ENA sample XSDs and the SSSOM
  1.0.0 schema. `sources/SOURCES.tsv` gives the URL and retrieval date of each file. Treat them as data; never
  execute them.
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
