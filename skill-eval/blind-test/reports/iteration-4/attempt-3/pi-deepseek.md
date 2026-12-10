# Blind run: pi-deepseek (iteration 4, attempt 3)

Run folder: `pi-deepseek`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `bioschemas-biosample_to_ena-ERC000053.sssom.tsv` | 91 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.4.3 | pi-deepseek (iteration 4, attempt 3) |
|---|---|---|
| skos:broadMatch | 3 | 1 |
| skos:closeMatch | 1 | 1 |
| skos:exactMatch | 9 | 6 |
| skos:narrowMatch | 0 | 1 |
| skos:relatedMatch | 32 | 12 |
| **total** | 45 | 21 |

| Set | reference pairs | pi-deepseek (iteration 4, attempt 3) pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 35 | 21 | 19 | 17 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 19 (same predicate: 17)
- Pairs only in the reference: 26
- Pairs only in pi-deepseek (iteration 4, attempt 3): 2

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | pi-deepseek (iteration 4, attempt 3) |
|---|---|---|---|
| collectionMethod → sample collection method | checklist | exactMatch 0.8 conditional | narrowMatch 0.70 conditional |
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | exactMatch 0.70 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | pi-deepseek (iteration 4, attempt 3) |
|---|---|---|---|
| alternateIdentifier → alias | core | relatedMatch 0.55 conditional | — |
| alternateIdentifier → gal sample id | checklist | relatedMatch 0.5 conditional | — |
| alternateIdentifier → sample same as | checklist | relatedMatch 0.55 conditional | — |
| alternateIdentifier → tolid | checklist | relatedMatch 0.5 conditional | — |
| anatomicalSystem → organism part | checklist | broadMatch 0.6 conditional | — |
| cellType → culture or strain id | checklist | relatedMatch 0.55 conditional | — |
| dateCollected → original collection date | checklist | relatedMatch 0.6 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 direct | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| hasPart → relationship | checklist | relatedMatch 0.55 conditional | — |
| identifier → alias | core | relatedMatch 0.6 conditional | — |
| identifier → gal sample id | checklist | relatedMatch 0.5 conditional | — |
| identifier → tolid | checklist | relatedMatch 0.5 conditional | — |
| isPartOf → relationship | checklist | relatedMatch 0.55 conditional | — |
| isRelatedTo → relationship | checklist | relatedMatch 0.6 conditional | — |
| locationOfOrigin → original geographic location | checklist | relatedMatch 0.6 conditional | — |
| locationOfOrigin → original geographic location latitude | checklist | relatedMatch 0.6 conditional | — |
| locationOfOrigin → original geographic location longitude | checklist | relatedMatch 0.6 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sampleType → organism part | checklist | relatedMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in pi-deepseek (iteration 4, attempt 3)

| Pair | Set | Reference (predicate base disposition) | pi-deepseek (iteration 4, attempt 3) |
|---|---|---|---|
| alternateIdentifier → specimen voucher | checklist | — | relatedMatch 0.55 conditional |
| identifier → specimen voucher | checklist | — | relatedMatch 0.55 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 21 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 70 (reference: 57)
- Positive rows without value_transformation: 0; without comment: 0

