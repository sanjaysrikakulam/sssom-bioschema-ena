# Blind run: sonnet (iteration 7 probe)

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

| Predicate | reference 1.7.1 | sonnet (iteration 7 probe) |
|---|---|---|
| skos:broadMatch | 5 | 2 |
| skos:closeMatch | 2 | 1 |
| skos:exactMatch | 9 | 5 |
| skos:narrowMatch | 40 | 43 |
| skos:relatedMatch | 6 | 1 |
| **total** | 62 | 52 |

| Set | reference pairs | sonnet (iteration 7 probe) pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 52 | 52 | 40 | 37 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 40 (same predicate: 37)
- Pairs only in the reference: 22
- Pairs only in sonnet (iteration 7 probe): 12

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | sonnet (iteration 7 probe) |
|---|---|---|---|
| collectionMethod → sample collection method | checklist | exactMatch 0.8 conditional | narrowMatch 0.7 direct |
| hasPart → relationship | checklist | broadMatch 0.55 conditional | narrowMatch 0.5 conditional |
| isPartOf → relationship | checklist | broadMatch 0.55 conditional | narrowMatch 0.5 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | sonnet (iteration 7 probe) |
|---|---|---|---|
| alternateIdentifier → alias | core | narrowMatch 0.55 conditional | — |
| cellType → culture or strain id | checklist | narrowMatch 0.55 conditional | — |
| contactPoint → sample coordinator | checklist | narrowMatch 0.5 conditional | — |
| contactPoint → sample coordinator affiliation | checklist | narrowMatch 0.5 conditional | — |
| contributor → barcoding center | checklist | narrowMatch 0.5 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 conditional | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| identifier → alias | core | narrowMatch 0.6 conditional | — |
| isPartOf → bio material | checklist | narrowMatch 0.5 conditional | — |
| isPartOf → sample derived from | checklist | narrowMatch 0.55 conditional | — |
| isRelatedTo → proxy biomaterial | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → proxy voucher | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → specimen voucher | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → symbiont | checklist | narrowMatch 0.5 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sampleType → organism part | checklist | closeMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in sonnet (iteration 7 probe)

| Pair | Set | Reference (predicate base disposition) | sonnet (iteration 7 probe) |
|---|---|---|---|
| alternateIdentifier → bio material | checklist | — | narrowMatch 0.5 conditional |
| alternateIdentifier → proxy biomaterial | checklist | — | narrowMatch 0.5 conditional |
| alternateIdentifier → proxy voucher | checklist | — | narrowMatch 0.5 conditional |
| alternateIdentifier → specimen voucher | checklist | — | narrowMatch 0.5 conditional |
| contributor → sample coordinator | checklist | — | narrowMatch 0.5 conditional |
| contributor → sample coordinator affiliation | checklist | — | narrowMatch 0.5 conditional |
| identifier → bio material | checklist | — | narrowMatch 0.5 conditional |
| identifier → proxy biomaterial | checklist | — | narrowMatch 0.5 conditional |
| identifier → proxy voucher | checklist | — | narrowMatch 0.5 conditional |
| identifier → specimen voucher | checklist | — | narrowMatch 0.5 conditional |
| identifier → tolid | checklist | — | narrowMatch 0.5 conditional |
| isRelatedTo → sample derived from | checklist | — | narrowMatch 0.5 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 52 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 45 (reference: 38)
- Positive rows without value_transformation: 0; without comment: 0

