# Blind run: pi-qwen (iteration 4, attempt 3)

Run folder: `pi-qwen`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `biosample-0.2-draft_to_erc000053.sssom.tsv` | 87 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.4.3 | pi-qwen (iteration 4, attempt 3) |
|---|---|---|
| skos:broadMatch | 3 | 1 |
| skos:closeMatch | 1 | 2 |
| skos:exactMatch | 9 | 7 |
| skos:relatedMatch | 32 | 12 |
| **total** | 45 | 22 |

| Set | reference pairs | pi-qwen (iteration 4, attempt 3) pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 35 | 22 | 19 | 17 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 19 (same predicate: 17)
- Pairs only in the reference: 26
- Pairs only in pi-qwen (iteration 4, attempt 3): 3

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | pi-qwen (iteration 4, attempt 3) |
|---|---|---|---|
| locationOfOrigin → geographic location region and locality | checklist | relatedMatch 0.7 conditional | exactMatch 0.75 conditional |
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | closeMatch 0.65 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | pi-qwen (iteration 4, attempt 3) |
|---|---|---|---|
| alternateIdentifier → alias | core | relatedMatch 0.55 conditional | — |
| alternateIdentifier → gal sample id | checklist | relatedMatch 0.5 conditional | — |
| alternateIdentifier → specimen id | checklist | relatedMatch 0.5 conditional | — |
| alternateIdentifier → tolid | checklist | relatedMatch 0.5 conditional | — |
| anatomicalSystem → organism part | checklist | broadMatch 0.6 conditional | — |
| cellType → culture or strain id | checklist | relatedMatch 0.55 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 direct | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| identifier → alias | core | relatedMatch 0.6 conditional | — |
| identifier → gal sample id | checklist | relatedMatch 0.5 conditional | — |
| identifier → specimen id | checklist | relatedMatch 0.5 conditional | — |
| isPartOf → relationship | checklist | relatedMatch 0.55 conditional | — |
| isRelatedTo → relationship | checklist | relatedMatch 0.6 conditional | — |
| locationOfOrigin → elevation | checklist | relatedMatch 0.7 conditional | — |
| locationOfOrigin → original geographic location | checklist | relatedMatch 0.6 conditional | — |
| locationOfOrigin → original geographic location latitude | checklist | relatedMatch 0.6 conditional | — |
| locationOfOrigin → original geographic location longitude | checklist | relatedMatch 0.6 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sameAs → sample same as | checklist | relatedMatch 0.6 conditional | — |
| sampleType → organism part | checklist | relatedMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in pi-qwen (iteration 4, attempt 3)

| Pair | Set | Reference (predicate base disposition) | pi-qwen (iteration 4, attempt 3) |
|---|---|---|---|
| collector → sample coordinator affiliation | checklist | — | relatedMatch 0.50 conditional |
| isRelatedTo → sample symbiont of | checklist | — | relatedMatch 0.55 conditional |
| submitter → sample coordinator | checklist | — | relatedMatch 0.60 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 22 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 65 (reference: 57)
- Positive rows without value_transformation: 0; without comment: 0

