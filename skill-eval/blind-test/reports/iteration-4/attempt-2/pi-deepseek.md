# Blind run: pi-deepseek (iteration 4, attempt 2)

Run folder: `pi-deepseek`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `bioschemas-biosample_to_ena-erc000053.sssom.tsv` | 89 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.4.3 | pi-deepseek (iteration 4, attempt 2) |
|---|---|---|
| skos:broadMatch | 3 | 2 |
| skos:closeMatch | 1 | 1 |
| skos:exactMatch | 9 | 7 |
| skos:relatedMatch | 32 | 16 |
| **total** | 45 | 26 |

| Set | reference pairs | pi-deepseek (iteration 4, attempt 2) pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 35 | 26 | 23 | 22 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 23 (same predicate: 22)
- Pairs only in the reference: 22
- Pairs only in pi-deepseek (iteration 4, attempt 2): 3

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | pi-deepseek (iteration 4, attempt 2) |
|---|---|---|---|
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | exactMatch 0.80 direct |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | pi-deepseek (iteration 4, attempt 2) |
|---|---|---|---|
| alternateIdentifier → alias | core | relatedMatch 0.55 conditional | — |
| alternateIdentifier → gal sample id | checklist | relatedMatch 0.5 conditional | — |
| alternateIdentifier → sample same as | checklist | relatedMatch 0.55 conditional | — |
| alternateIdentifier → specimen id | checklist | relatedMatch 0.5 conditional | — |
| alternateIdentifier → tolid | checklist | relatedMatch 0.5 conditional | — |
| cellType → culture or strain id | checklist | relatedMatch 0.55 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 direct | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| hasPart → relationship | checklist | relatedMatch 0.55 conditional | — |
| identifier → alias | core | relatedMatch 0.6 conditional | — |
| identifier → gal sample id | checklist | relatedMatch 0.5 conditional | — |
| identifier → specimen id | checklist | relatedMatch 0.5 conditional | — |
| identifier → tolid | checklist | relatedMatch 0.5 conditional | — |
| isPartOf → relationship | checklist | relatedMatch 0.55 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sampleType → organism part | checklist | relatedMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in pi-deepseek (iteration 4, attempt 2)

| Pair | Set | Reference (predicate base disposition) | pi-deepseek (iteration 4, attempt 2) |
|---|---|---|---|
| isRelatedTo → sample symbiont of | checklist | — | relatedMatch 0.55 conditional |
| sameAs → tolid | checklist | — | relatedMatch 0.60 conditional |
| submitter → sample coordinator | checklist | — | relatedMatch 0.55 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 26 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 63 (reference: 57)
- Positive rows without value_transformation: 0; without comment: 0

