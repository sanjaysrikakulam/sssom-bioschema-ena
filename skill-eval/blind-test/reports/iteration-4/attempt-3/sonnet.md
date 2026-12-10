# Blind run: sonnet (iteration 4, attempt 3)

Run folder: `sonnet`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` | 97 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.4.3 | sonnet (iteration 4, attempt 3) |
|---|---|---|
| skos:broadMatch | 3 | 2 |
| skos:closeMatch | 1 | 1 |
| skos:exactMatch | 9 | 5 |
| skos:narrowMatch | 0 | 1 |
| skos:relatedMatch | 32 | 36 |
| **total** | 45 | 45 |

| Set | reference pairs | sonnet (iteration 4, attempt 3) pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 35 | 45 | 31 | 30 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 31 (same predicate: 30)
- Pairs only in the reference: 14
- Pairs only in sonnet (iteration 4, attempt 3): 14

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | sonnet (iteration 4, attempt 3) |
|---|---|---|---|
| collectionMethod → sample collection method | checklist | exactMatch 0.8 conditional | narrowMatch 0.70 direct |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | sonnet (iteration 4, attempt 3) |
|---|---|---|---|
| alternateIdentifier → alias | core | relatedMatch 0.55 conditional | — |
| alternateIdentifier → sample same as | checklist | relatedMatch 0.55 conditional | — |
| cellType → culture or strain id | checklist | relatedMatch 0.55 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 direct | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| identifier → alias | core | relatedMatch 0.6 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sampleType → organism part | checklist | relatedMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in sonnet (iteration 4, attempt 3)

| Pair | Set | Reference (predicate base disposition) | sonnet (iteration 4, attempt 3) |
|---|---|---|---|
| alternateIdentifier → bio material | checklist | — | relatedMatch 0.50 conditional |
| alternateIdentifier → culture or strain id | checklist | — | relatedMatch 0.50 conditional |
| alternateIdentifier → proxy biomaterial | checklist | — | relatedMatch 0.50 conditional |
| alternateIdentifier → proxy voucher | checklist | — | relatedMatch 0.50 conditional |
| alternateIdentifier → specimen voucher | checklist | — | relatedMatch 0.50 conditional |
| identifier → bio material | checklist | — | relatedMatch 0.50 conditional |
| identifier → culture or strain id | checklist | — | relatedMatch 0.50 conditional |
| identifier → proxy biomaterial | checklist | — | relatedMatch 0.50 conditional |
| identifier → proxy voucher | checklist | — | relatedMatch 0.50 conditional |
| identifier → specimen voucher | checklist | — | relatedMatch 0.50 conditional |
| isRelatedTo → sample derived from | checklist | — | relatedMatch 0.50 conditional |
| isRelatedTo → sample symbiont of | checklist | — | relatedMatch 0.50 conditional |
| maintainer → sample coordinator | checklist | — | relatedMatch 0.50 conditional |
| maintainer → sample coordinator affiliation | checklist | — | relatedMatch 0.50 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 45 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 52 (reference: 57)
- Positive rows without value_transformation: 0; without comment: 0

