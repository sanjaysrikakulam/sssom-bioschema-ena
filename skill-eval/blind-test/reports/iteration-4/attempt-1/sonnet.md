# Blind run: sonnet (iteration 4, attempt 1)

Run folder: `sonnet`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` | 92 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.4.3 | sonnet (iteration 4, attempt 1) |
|---|---|---|
| skos:broadMatch | 3 | 2 |
| skos:closeMatch | 1 | 1 |
| skos:exactMatch | 9 | 4 |
| skos:narrowMatch | 0 | 2 |
| skos:relatedMatch | 32 | 19 |
| **total** | 45 | 28 |

| Set | reference pairs | sonnet (iteration 4, attempt 1) pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 35 | 28 | 25 | 22 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 25 (same predicate: 22)
- Pairs only in the reference: 20
- Pairs only in sonnet (iteration 4, attempt 1): 3

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | sonnet (iteration 4, attempt 1) |
|---|---|---|---|
| collectionMethod → sample collection method | checklist | exactMatch 0.8 conditional | narrowMatch 0.75 conditional |
| locationOfOrigin → geographic location region and locality | checklist | relatedMatch 0.7 conditional | narrowMatch 0.70 conditional |
| project → project name | checklist | exactMatch 0.8 conditional | relatedMatch 0.70 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | sonnet (iteration 4, attempt 1) |
|---|---|---|---|
| alternateIdentifier → alias | core | relatedMatch 0.55 conditional | — |
| alternateIdentifier → sample same as | checklist | relatedMatch 0.55 conditional | — |
| alternateIdentifier → specimen id | checklist | relatedMatch 0.5 conditional | — |
| cellType → culture or strain id | checklist | relatedMatch 0.55 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 direct | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| hasPart → relationship | checklist | relatedMatch 0.55 conditional | — |
| identifier → alias | core | relatedMatch 0.6 conditional | — |
| identifier → specimen id | checklist | relatedMatch 0.5 conditional | — |
| isPartOf → relationship | checklist | relatedMatch 0.55 conditional | — |
| isPartOf → sample derived from | checklist | relatedMatch 0.55 conditional | — |
| isRelatedTo → relationship | checklist | relatedMatch 0.6 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sampleType → organism part | checklist | relatedMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in sonnet (iteration 4, attempt 1)

| Pair | Set | Reference (predicate base disposition) | sonnet (iteration 4, attempt 1) |
|---|---|---|---|
| isRelatedTo → sample derived from | checklist | — | relatedMatch 0.50 conditional |
| isRelatedTo → sample same as | checklist | — | relatedMatch 0.50 conditional |
| isRelatedTo → sample symbiont of | checklist | — | relatedMatch 0.50 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 28 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 64 (reference: 57)
- Positive rows without value_transformation: 0; without comment: 0

