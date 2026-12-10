# Blind run: sonnet (iteration 6, attempt 1)

Run folder: `sonnet`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `biosample-0.2-draft_to_ena-erc000053.sssom.tsv` | 89 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.7.0 | sonnet (iteration 6, attempt 1) |
|---|---|---|
| skos:broadMatch | 5 | 2 |
| skos:closeMatch | 2 | 1 |
| skos:exactMatch | 9 | 4 |
| skos:narrowMatch | 41 | 25 |
| skos:relatedMatch | 6 | 0 |
| **total** | 63 | 32 |

| Set | reference pairs | sonnet (iteration 6, attempt 1) pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 53 | 32 | 29 | 27 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 29 (same predicate: 27)
- Pairs only in the reference: 34
- Pairs only in sonnet (iteration 6, attempt 1): 3

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | sonnet (iteration 6, attempt 1) |
|---|---|---|---|
| collectionMethod → sample collection method | checklist | exactMatch 0.8 conditional | narrowMatch 0.75 direct |
| project → project name | checklist | exactMatch 0.8 conditional | narrowMatch 0.55 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | sonnet (iteration 6, attempt 1) |
|---|---|---|---|
| alternateIdentifier → alias | core | narrowMatch 0.55 conditional | — |
| alternateIdentifier → gal sample id | checklist | narrowMatch 0.5 conditional | — |
| alternateIdentifier → sample same as | checklist | narrowMatch 0.55 conditional | — |
| alternateIdentifier → specimen id | checklist | narrowMatch 0.5 conditional | — |
| alternateIdentifier → tolid | checklist | narrowMatch 0.5 conditional | — |
| cellType → culture or strain id | checklist | narrowMatch 0.55 conditional | — |
| contactPoint → sample coordinator | checklist | narrowMatch 0.5 conditional | — |
| contactPoint → sample coordinator affiliation | checklist | narrowMatch 0.5 conditional | — |
| contributor → barcoding center | checklist | narrowMatch 0.5 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 conditional | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| hasPart → relationship | checklist | broadMatch 0.55 conditional | — |
| identifier → alias | core | narrowMatch 0.6 conditional | — |
| identifier → gal sample id | checklist | narrowMatch 0.5 conditional | — |
| identifier → specimen id | checklist | narrowMatch 0.5 conditional | — |
| isPartOf → bio material | checklist | narrowMatch 0.5 conditional | — |
| isPartOf → relationship | checklist | broadMatch 0.55 conditional | — |
| isPartOf → sample derived from | checklist | narrowMatch 0.55 conditional | — |
| isRelatedTo → proxy biomaterial | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → proxy voucher | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → specimen voucher | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → symbiont | checklist | narrowMatch 0.5 conditional | — |
| maintainer → gal | checklist | narrowMatch 0.5 conditional | — |
| maintainer → sample coordinator | checklist | narrowMatch 0.55 conditional | — |
| maintainer → sample coordinator affiliation | checklist | narrowMatch 0.55 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sampleType → organism part | checklist | closeMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in sonnet (iteration 6, attempt 1)

| Pair | Set | Reference (predicate base disposition) | sonnet (iteration 6, attempt 1) |
|---|---|---|---|
| contributor → sample coordinator | checklist | — | narrowMatch 0.5 conditional |
| contributor → sample coordinator affiliation | checklist | — | narrowMatch 0.5 conditional |
| isRelatedTo → sample derived from | checklist | — | narrowMatch 0.5 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 32 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 57 (reference: 38)
- Positive rows without value_transformation: 0; without comment: 0

