# Blind run: pi-deepseek (iteration 4, attempt 1)

Run folder: `pi-deepseek`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `bioschemas-biosample-0.2draft_to_ena-erc000053.sssom.tsv` | 91 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.4.3 | pi-deepseek (iteration 4, attempt 1) |
|---|---|---|
| skos:broadMatch | 3 | 0 |
| skos:closeMatch | 1 | 1 |
| skos:exactMatch | 9 | 6 |
| skos:narrowMatch | 0 | 2 |
| skos:relatedMatch | 32 | 15 |
| **total** | 45 | 24 |

| Set | reference pairs | pi-deepseek (iteration 4, attempt 1) pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 35 | 24 | 24 | 19 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 24 (same predicate: 19)
- Pairs only in the reference: 21
- Pairs only in pi-deepseek (iteration 4, attempt 1): 0

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | pi-deepseek (iteration 4, attempt 1) |
|---|---|---|---|
| anatomicalStructure → organism part | checklist | broadMatch 0.85 conditional | exactMatch 0.85 conditional |
| anatomicalSystem → organism part | checklist | broadMatch 0.6 conditional | narrowMatch 0.68 conditional |
| collectionMethod → sample collection method | checklist | exactMatch 0.8 conditional | narrowMatch 0.72 conditional |
| locationOfOrigin → geographic location region and locality | checklist | relatedMatch 0.7 conditional | exactMatch 0.80 conditional |
| project → project name | checklist | exactMatch 0.8 conditional | relatedMatch 0.60 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | pi-deepseek (iteration 4, attempt 1) |
|---|---|---|---|
| alternateIdentifier → alias | core | relatedMatch 0.55 conditional | — |
| alternateIdentifier → gal sample id | checklist | relatedMatch 0.5 conditional | — |
| alternateIdentifier → sample same as | checklist | relatedMatch 0.55 conditional | — |
| cellType → culture or strain id | checklist | relatedMatch 0.55 conditional | — |
| dateCollected → original collection date | checklist | relatedMatch 0.6 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 direct | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| hasPart → relationship | checklist | relatedMatch 0.55 conditional | — |
| identifier → alias | core | relatedMatch 0.6 conditional | — |
| identifier → gal sample id | checklist | relatedMatch 0.5 conditional | — |
| isPartOf → relationship | checklist | relatedMatch 0.55 conditional | — |
| isRelatedTo → relationship | checklist | relatedMatch 0.6 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sampleType → organism part | checklist | relatedMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in pi-deepseek (iteration 4, attempt 1)

None.

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 24 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 67 (reference: 57)
- Positive rows without value_transformation: 0; without comment: 0

