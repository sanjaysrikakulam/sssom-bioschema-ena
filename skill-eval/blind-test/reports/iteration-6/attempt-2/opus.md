# Blind run: opus (iteration 6, attempt 2)

Run folder: `opus`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `BioSample-0.2-DRAFT_to_ENA-ERC000053.sssom.tsv` | 95 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.7.0 | opus (iteration 6, attempt 2) |
|---|---|---|
| skos:broadMatch | 5 | 2 |
| skos:closeMatch | 2 | 1 |
| skos:exactMatch | 9 | 4 |
| skos:narrowMatch | 41 | 44 |
| skos:relatedMatch | 6 | 0 |
| **total** | 63 | 51 |

| Set | reference pairs | opus (iteration 6, attempt 2) pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 53 | 51 | 42 | 37 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 42 (same predicate: 37)
- Pairs only in the reference: 21
- Pairs only in opus (iteration 6, attempt 2): 9

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | opus (iteration 6, attempt 2) |
|---|---|---|---|
| collectionMethod → sample collection method | checklist | exactMatch 0.8 conditional | narrowMatch 0.75 conditional |
| hasPart → relationship | checklist | broadMatch 0.55 conditional | narrowMatch 0.50 conditional |
| isPartOf → relationship | checklist | broadMatch 0.55 conditional | narrowMatch 0.50 conditional |
| project → project name | checklist | exactMatch 0.8 conditional | narrowMatch 0.60 conditional |
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | narrowMatch 0.55 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | opus (iteration 6, attempt 2) |
|---|---|---|---|
| alternateIdentifier → alias | core | narrowMatch 0.55 conditional | — |
| contactPoint → sample coordinator | checklist | narrowMatch 0.5 conditional | — |
| contactPoint → sample coordinator affiliation | checklist | narrowMatch 0.5 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 conditional | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| identifier → alias | core | narrowMatch 0.6 conditional | — |
| isPartOf → bio material | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → proxy biomaterial | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → proxy voucher | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → specimen voucher | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → symbiont | checklist | narrowMatch 0.5 conditional | — |
| maintainer → sample coordinator | checklist | narrowMatch 0.55 conditional | — |
| maintainer → sample coordinator affiliation | checklist | narrowMatch 0.55 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sampleType → organism part | checklist | closeMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in opus (iteration 6, attempt 2)

| Pair | Set | Reference (predicate base disposition) | opus (iteration 6, attempt 2) |
|---|---|---|---|
| alternateIdentifier → bio material | checklist | — | narrowMatch 0.50 conditional |
| alternateIdentifier → specimen voucher | checklist | — | narrowMatch 0.50 conditional |
| contributor → gal | checklist | — | narrowMatch 0.50 conditional |
| contributor → sample coordinator | checklist | — | narrowMatch 0.50 conditional |
| contributor → sample coordinator affiliation | checklist | — | narrowMatch 0.50 conditional |
| identifier → bio material | checklist | — | narrowMatch 0.50 conditional |
| identifier → sample same as | checklist | — | narrowMatch 0.55 conditional |
| identifier → specimen voucher | checklist | — | narrowMatch 0.50 conditional |
| isRelatedTo → sample derived from | checklist | — | narrowMatch 0.50 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 51 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 44 (reference: 38)
- Positive rows without value_transformation: 0; without comment: 0

