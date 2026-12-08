# Blind run: sonnet

Run folder: `sonnet`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` | 91 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.4.2 | sonnet |
|---|---|---|
| skos:broadMatch | 2 | 1 |
| skos:closeMatch | 1 | 1 |
| skos:exactMatch | 8 | 7 |
| skos:relatedMatch | 34 | 10 |
| **total** | 45 | 19 |

| Set | reference pairs | sonnet pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 35 | 19 | 19 | 16 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 19 (same predicate: 16)
- Pairs only in the reference: 26
- Pairs only in sonnet: 0

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | sonnet |
|---|---|---|---|
| anatomicalStructure → organism part | checklist | broadMatch 0.85 conditional | exactMatch 0.8 conditional |
| anatomicalSystem → organism part | checklist | relatedMatch 0.6 conditional | broadMatch 0.6 conditional |
| project → project name | checklist | relatedMatch 0.8 conditional | exactMatch 0.85 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | sonnet |
|---|---|---|---|
| alternateIdentifier → alias | core | relatedMatch 0.55 conditional | — |
| alternateIdentifier → gal sample id | checklist | relatedMatch 0.5 conditional | — |
| alternateIdentifier → specimen id | checklist | relatedMatch 0.5 conditional | — |
| alternateIdentifier → tolid | checklist | relatedMatch 0.5 conditional | — |
| cellType → culture or strain id | checklist | relatedMatch 0.55 conditional | — |
| dateCollected → original collection date | checklist | relatedMatch 0.6 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 direct | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| identifier → alias | core | relatedMatch 0.6 conditional | — |
| identifier → gal sample id | checklist | relatedMatch 0.5 conditional | — |
| identifier → specimen id | checklist | relatedMatch 0.5 conditional | — |
| identifier → tolid | checklist | relatedMatch 0.5 conditional | — |
| isPartOf → sample derived from | checklist | relatedMatch 0.55 conditional | — |
| locationOfOrigin → elevation | checklist | relatedMatch 0.7 conditional | — |
| locationOfOrigin → original geographic location | checklist | relatedMatch 0.6 conditional | — |
| locationOfOrigin → original geographic location latitude | checklist | relatedMatch 0.6 conditional | — |
| locationOfOrigin → original geographic location longitude | checklist | relatedMatch 0.6 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sampleType → organism part | checklist | relatedMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in sonnet

None.

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 19 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 72 (reference: 57)
- Positive rows without value_transformation: 0; without comment: 0

