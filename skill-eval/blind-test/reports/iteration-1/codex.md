# Blind run: codex

Run folder: `codex`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` | 93 | 0 errors |
| `mapping/bioschemas-biosample-0.2-draft_to_ena-sample-core.sssom.tsv` | 62 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.4.2 | codex |
|---|---|---|
| skos:broadMatch | 2 | 1 |
| skos:closeMatch | 1 | 1 |
| skos:exactMatch | 8 | 8 |
| skos:narrowMatch | 0 | 9 |
| skos:relatedMatch | 34 | 12 |
| **total** | 45 | 31 |

| Set | reference pairs | codex pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 35 | 25 | 25 | 18 |
| core | 10 | 6 | 6 | 4 |

- Pairs in both: 31 (same predicate: 22)
- Pairs only in the reference: 14
- Pairs only in codex: 0

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | codex |
|---|---|---|---|
| alternateIdentifier → alias | core | relatedMatch 0.55 conditional | narrowMatch 0.77 conditional |
| alternateIdentifier → gal sample id | checklist | relatedMatch 0.5 conditional | narrowMatch 0.83 conditional |
| alternateIdentifier → specimen id | checklist | relatedMatch 0.5 conditional | narrowMatch 0.83 conditional |
| alternateIdentifier → tolid | checklist | relatedMatch 0.5 conditional | narrowMatch 0.83 conditional |
| identifier → alias | core | relatedMatch 0.6 conditional | narrowMatch 0.85 conditional |
| identifier → gal sample id | checklist | relatedMatch 0.5 conditional | narrowMatch 0.9 conditional |
| identifier → specimen id | checklist | relatedMatch 0.5 conditional | narrowMatch 0.9 conditional |
| identifier → tolid | checklist | relatedMatch 0.5 conditional | narrowMatch 0.9 conditional |
| sameAs → sample same as | checklist | relatedMatch 0.6 conditional | narrowMatch 0.86 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | codex |
|---|---|---|---|
| alternateIdentifier → sample same as | checklist | relatedMatch 0.55 conditional | — |
| anatomicalSystem → organism part | checklist | relatedMatch 0.6 conditional | — |
| cellType → culture or strain id | checklist | relatedMatch 0.55 conditional | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| hasPart → relationship | checklist | relatedMatch 0.55 conditional | — |
| isPartOf → relationship | checklist | relatedMatch 0.55 conditional | — |
| isPartOf → sample derived from | checklist | relatedMatch 0.55 conditional | — |
| isRelatedTo → relationship | checklist | relatedMatch 0.6 conditional | — |
| sampleType → organism part | checklist | relatedMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in codex

None.

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 31 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 124 (reference: 57)
- Positive rows without value_transformation: 0; without comment: 0

