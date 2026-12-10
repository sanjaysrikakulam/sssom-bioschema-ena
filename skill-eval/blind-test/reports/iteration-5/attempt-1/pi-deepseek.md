# Blind run: pi-deepseek (iteration 5, attempt 1)

Run folder: `pi-deepseek`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` | 89 | 0 errors |
| `bioschemas-biosample-0.2-draft_to_ena-sample-core.sssom.tsv` | 7 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.6.1 | pi-deepseek (iteration 5, attempt 1) |
|---|---|---|
| skos:broadMatch | 5 | 0 |
| skos:closeMatch | 2 | 2 |
| skos:exactMatch | 9 | 10 |
| skos:narrowMatch | 41 | 22 |
| skos:relatedMatch | 6 | 2 |
| **total** | 63 | 36 |

| Set | reference pairs | pi-deepseek (iteration 5, attempt 1) pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 53 | 30 | 26 | 24 |
| core | 10 | 6 | 6 | 4 |

- Pairs in both: 32 (same predicate: 28)
- Pairs only in the reference: 31
- Pairs only in pi-deepseek (iteration 5, attempt 1): 4

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | pi-deepseek (iteration 5, attempt 1) |
|---|---|---|---|
| anatomicalStructure → organism part | checklist | broadMatch 0.85 conditional | closeMatch 0.75 conditional |
| identifier → alias | core | narrowMatch 0.6 conditional | relatedMatch 0.55 conditional |
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | exactMatch 0.80 direct |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | narrowMatch 0.65 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | pi-deepseek (iteration 5, attempt 1) |
|---|---|---|---|
| alternateIdentifier → alias | core | narrowMatch 0.55 conditional | — |
| alternateIdentifier → sample same as | checklist | narrowMatch 0.55 conditional | — |
| alternateIdentifier → specimen id | checklist | narrowMatch 0.5 conditional | — |
| alternateIdentifier → tolid | checklist | narrowMatch 0.5 conditional | — |
| anatomicalSystem → organism part | checklist | broadMatch 0.6 conditional | — |
| cellType → culture or strain id | checklist | narrowMatch 0.55 conditional | — |
| contactPoint → sample coordinator | checklist | narrowMatch 0.5 conditional | — |
| contactPoint → sample coordinator affiliation | checklist | narrowMatch 0.5 conditional | — |
| contributor → barcoding center | checklist | narrowMatch 0.5 conditional | — |
| contributor → identified by | checklist | narrowMatch 0.5 conditional | — |
| contributor → identifier affiliation | checklist | narrowMatch 0.5 conditional | — |
| dateCollected → original collection date | checklist | narrowMatch 0.6 conditional | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| hasPart → relationship | checklist | broadMatch 0.55 conditional | — |
| identifier → gal sample id | checklist | narrowMatch 0.5 conditional | — |
| isPartOf → bio material | checklist | narrowMatch 0.5 conditional | — |
| isPartOf → relationship | checklist | broadMatch 0.55 conditional | — |
| isPartOf → sample derived from | checklist | narrowMatch 0.55 conditional | — |
| isRelatedTo → proxy biomaterial | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → proxy voucher | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → relationship | checklist | narrowMatch 0.6 conditional | — |
| isRelatedTo → specimen voucher | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → symbiont | checklist | narrowMatch 0.5 conditional | — |
| maintainer → gal | checklist | narrowMatch 0.5 conditional | — |
| maintainer → sample coordinator | checklist | narrowMatch 0.55 conditional | — |
| maintainer → sample coordinator affiliation | checklist | narrowMatch 0.55 conditional | — |
| sameAs → sample same as | checklist | narrowMatch 0.6 conditional | — |
| sampleType → organism part | checklist | closeMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |

### Only in pi-deepseek (iteration 5, attempt 1)

| Pair | Set | Reference (predicate base disposition) | pi-deepseek (iteration 5, attempt 1) |
|---|---|---|---|
| isRelatedTo → sample derived from | checklist | — | narrowMatch 0.55 conditional |
| isRelatedTo → sample same as | checklist | — | narrowMatch 0.55 conditional |
| submitter → sample coordinator | checklist | — | narrowMatch 0.55 conditional |
| submitter → sample coordinator affiliation | checklist | — | narrowMatch 0.55 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 36 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 60 (reference: 38)
- Positive rows without value_transformation: 0; without comment: 0

