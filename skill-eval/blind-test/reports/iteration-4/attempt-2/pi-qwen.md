# Blind run: pi-qwen (iteration 4, attempt 2)

Run folder: `pi-qwen`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `biosample-0.2-DRAFT_to_ERC000053.sssom.tsv` | 98 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.4.3 | pi-qwen (iteration 4, attempt 2) |
|---|---|---|
| skos:broadMatch | 3 | 0 |
| skos:closeMatch | 1 | 1 |
| skos:exactMatch | 9 | 6 |
| skos:relatedMatch | 32 | 29 |
| **total** | 45 | 36 |

| Set | reference pairs | pi-qwen (iteration 4, attempt 2) pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 35 | 36 | 18 | 18 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 18 (same predicate: 18)
- Pairs only in the reference: 27
- Pairs only in pi-qwen (iteration 4, attempt 2): 18

### Same pair, different predicate

None.

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | pi-qwen (iteration 4, attempt 2) |
|---|---|---|---|
| alternateIdentifier → alias | core | relatedMatch 0.55 conditional | — |
| alternateIdentifier → sample same as | checklist | relatedMatch 0.55 conditional | — |
| anatomicalStructure → organism part | checklist | broadMatch 0.85 conditional | — |
| anatomicalSystem → organism part | checklist | broadMatch 0.6 conditional | — |
| cellType → culture or strain id | checklist | relatedMatch 0.55 conditional | — |
| dateCollected → original collection date | checklist | relatedMatch 0.6 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 direct | — |
| developmentalStage → lifestage | checklist | closeMatch 0.8 conditional | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| hasPart → relationship | checklist | relatedMatch 0.55 conditional | — |
| identifier → alias | core | relatedMatch 0.6 conditional | — |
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
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in pi-qwen (iteration 4, attempt 2)

| Pair | Set | Reference (predicate base disposition) | pi-qwen (iteration 4, attempt 2) |
|---|---|---|---|
| additionalProperty → bio material | checklist | — | relatedMatch 0.5 conditional |
| additionalProperty → culture or strain id | checklist | — | relatedMatch 0.5 conditional |
| additionalProperty → gal sample id | checklist | — | relatedMatch 0.5 conditional |
| additionalProperty → latitude start | checklist | — | relatedMatch 0.5 conditional |
| additionalProperty → longitude start | checklist | — | relatedMatch 0.5 conditional |
| additionalProperty → original collection date | checklist | — | relatedMatch 0.6 conditional |
| additionalProperty → original geographic location | checklist | — | relatedMatch 0.6 conditional |
| additionalProperty → original geographic location latitude | checklist | — | relatedMatch 0.6 conditional |
| additionalProperty → original geographic location longitude | checklist | — | relatedMatch 0.6 conditional |
| additionalProperty → proxy biomaterial | checklist | — | relatedMatch 0.5 conditional |
| additionalProperty → proxy voucher | checklist | — | relatedMatch 0.5 conditional |
| additionalProperty → specimen id | checklist | — | relatedMatch 0.5 conditional |
| additionalProperty → specimen voucher | checklist | — | relatedMatch 0.5 conditional |
| additionalProperty → tolid | checklist | — | relatedMatch 0.5 conditional |
| isRelatedTo → sample derived from | checklist | — | relatedMatch 0.55 conditional |
| locationOfOrigin → latitude start | checklist | — | relatedMatch 0.75 conditional |
| locationOfOrigin → longitude start | checklist | — | relatedMatch 0.75 conditional |
| submitter → sample coordinator affiliation | checklist | — | closeMatch 0.7 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 36 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 62 (reference: 57)
- Positive rows without value_transformation: 0; without comment: 0

