# Blind run: pi-qwen (iteration 4, attempt 1)

Run folder: `pi-qwen`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `bioschemas-biosample-0.2-DRAFT_to_ena-erc000053.sssom.tsv` | 88 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.4.3 | pi-qwen (iteration 4, attempt 1) |
|---|---|---|
| skos:broadMatch | 3 | 0 |
| skos:closeMatch | 1 | 1 |
| skos:exactMatch | 9 | 9 |
| skos:relatedMatch | 32 | 11 |
| **total** | 45 | 21 |

| Set | reference pairs | pi-qwen (iteration 4, attempt 1) pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 35 | 21 | 18 | 13 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 18 (same predicate: 13)
- Pairs only in the reference: 27
- Pairs only in pi-qwen (iteration 4, attempt 1): 3

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | pi-qwen (iteration 4, attempt 1) |
|---|---|---|---|
| anatomicalStructure → organism part | checklist | broadMatch 0.85 conditional | exactMatch 0.75 conditional |
| locationOfOrigin → geographic location country andor sea | checklist | relatedMatch 0.75 conditional | exactMatch 0.8 conditional |
| locationOfOrigin → geographic location region and locality | checklist | relatedMatch 0.7 conditional | exactMatch 0.8 conditional |
| project → project name | checklist | exactMatch 0.8 conditional | relatedMatch 0.8 conditional |
| sameAs → sample same as | checklist | relatedMatch 0.6 conditional | exactMatch 0.85 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | pi-qwen (iteration 4, attempt 1) |
|---|---|---|---|
| alternateIdentifier → alias | core | relatedMatch 0.55 conditional | — |
| alternateIdentifier → gal sample id | checklist | relatedMatch 0.5 conditional | — |
| alternateIdentifier → sample same as | checklist | relatedMatch 0.55 conditional | — |
| alternateIdentifier → specimen id | checklist | relatedMatch 0.5 conditional | — |
| alternateIdentifier → tolid | checklist | relatedMatch 0.5 conditional | — |
| anatomicalSystem → organism part | checklist | broadMatch 0.6 conditional | — |
| cellType → culture or strain id | checklist | relatedMatch 0.55 conditional | — |
| collector → collecting institution | checklist | relatedMatch 0.7 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 direct | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| hasPart → relationship | checklist | relatedMatch 0.55 conditional | — |
| identifier → alias | core | relatedMatch 0.6 conditional | — |
| identifier → gal sample id | checklist | relatedMatch 0.5 conditional | — |
| identifier → specimen id | checklist | relatedMatch 0.5 conditional | — |
| identifier → tolid | checklist | relatedMatch 0.5 conditional | — |
| isPartOf → relationship | checklist | relatedMatch 0.55 conditional | — |
| isPartOf → sample derived from | checklist | relatedMatch 0.55 conditional | — |
| locationOfOrigin → elevation | checklist | relatedMatch 0.7 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sampleType → organism part | checklist | relatedMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in pi-qwen (iteration 4, attempt 1)

| Pair | Set | Reference (predicate base disposition) | pi-qwen (iteration 4, attempt 1) |
|---|---|---|---|
| cellType → symbiont | checklist | — | relatedMatch 0.5 conditional |
| hasPart → sample derived from | checklist | — | relatedMatch 0.6 conditional |
| isPartOf → sample symbiont of | checklist | — | relatedMatch 0.6 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 21 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 67 (reference: 57)
- Positive rows without value_transformation: 0; without comment: 0

