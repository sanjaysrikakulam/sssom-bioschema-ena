# Blind run: sonnet (iteration 4, attempt 2)

Run folder: `sonnet`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `bioschemas-biosample_to_ena-erc000053.sssom.tsv` | 96 | 0 errors |
| `bioschemas-biosample_to_ena-sample-core.sssom.tsv` | 8 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.4.3 | sonnet (iteration 4, attempt 2) |
|---|---|---|
| skos:broadMatch | 3 | 3 |
| skos:closeMatch | 1 | 1 |
| skos:exactMatch | 9 | 9 |
| skos:relatedMatch | 32 | 30 |
| **total** | 45 | 43 |

| Set | reference pairs | sonnet (iteration 4, attempt 2) pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 35 | 37 | 30 | 30 |
| core | 10 | 6 | 6 | 6 |

- Pairs in both: 36 (same predicate: 36)
- Pairs only in the reference: 9
- Pairs only in sonnet (iteration 4, attempt 2): 7

### Same pair, different predicate

None.

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | sonnet (iteration 4, attempt 2) |
|---|---|---|---|
| alternateIdentifier → alias | core | relatedMatch 0.55 conditional | — |
| cellType → culture or strain id | checklist | relatedMatch 0.55 conditional | — |
| identifier → alias | core | relatedMatch 0.6 conditional | — |
| isPartOf → sample derived from | checklist | relatedMatch 0.55 conditional | — |
| sampleType → organism part | checklist | relatedMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |

### Only in sonnet (iteration 4, attempt 2)

| Pair | Set | Reference (predicate base disposition) | sonnet (iteration 4, attempt 2) |
|---|---|---|---|
| alternateIdentifier → bio material | checklist | — | relatedMatch 0.50 conditional |
| alternateIdentifier → culture or strain id | checklist | — | relatedMatch 0.50 conditional |
| alternateIdentifier → specimen voucher | checklist | — | relatedMatch 0.50 conditional |
| identifier → bio material | checklist | — | relatedMatch 0.50 conditional |
| identifier → culture or strain id | checklist | — | relatedMatch 0.50 conditional |
| identifier → specimen voucher | checklist | — | relatedMatch 0.50 conditional |
| instrument → sample collection method | checklist | — | relatedMatch 0.50 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 43 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 61 (reference: 57)
- Positive rows without value_transformation: 0; without comment: 0

