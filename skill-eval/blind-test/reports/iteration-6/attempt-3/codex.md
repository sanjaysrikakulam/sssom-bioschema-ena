# Blind run: codex (iteration 6, attempt 3)

Run folder: `codex`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `bioschemas-biosample_to_erc000053.sssom.tsv` | 94 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.7.0 | codex (iteration 6, attempt 3) |
|---|---|---|
| skos:broadMatch | 5 | 2 |
| skos:closeMatch | 2 | 0 |
| skos:exactMatch | 9 | 3 |
| skos:narrowMatch | 41 | 43 |
| skos:relatedMatch | 6 | 0 |
| **total** | 63 | 48 |

| Set | reference pairs | codex (iteration 6, attempt 3) pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 53 | 48 | 43 | 35 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 43 (same predicate: 35)
- Pairs only in the reference: 20
- Pairs only in codex (iteration 6, attempt 3): 5

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | codex (iteration 6, attempt 3) |
|---|---|---|---|
| anatomicalSystem → organism part | checklist | broadMatch 0.6 conditional | narrowMatch 0.55 conditional |
| collectionMethod → sample collection method | checklist | exactMatch 0.8 conditional | narrowMatch 0.80 conditional |
| dateCollected → collection date | checklist | exactMatch 0.8 conditional | broadMatch 0.83 conditional |
| developmentalStage → lifestage | checklist | closeMatch 0.8 conditional | narrowMatch 0.58 conditional |
| hasPart → relationship | checklist | broadMatch 0.55 conditional | narrowMatch 0.55 conditional |
| isPartOf → relationship | checklist | broadMatch 0.55 conditional | narrowMatch 0.55 conditional |
| project → project name | checklist | exactMatch 0.8 conditional | narrowMatch 0.65 conditional |
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | narrowMatch 0.55 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | codex (iteration 6, attempt 3) |
|---|---|---|---|
| alternateIdentifier → alias | core | narrowMatch 0.55 conditional | — |
| alternateIdentifier → sample same as | checklist | narrowMatch 0.55 conditional | — |
| cellType → culture or strain id | checklist | narrowMatch 0.55 conditional | — |
| contactPoint → sample coordinator | checklist | narrowMatch 0.5 conditional | — |
| contactPoint → sample coordinator affiliation | checklist | narrowMatch 0.5 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 conditional | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| identifier → alias | core | narrowMatch 0.6 conditional | — |
| isRelatedTo → proxy biomaterial | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → proxy voucher | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → specimen voucher | checklist | narrowMatch 0.5 conditional | — |
| maintainer → gal | checklist | narrowMatch 0.5 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sampleType → organism part | checklist | closeMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in codex (iteration 6, attempt 3)

| Pair | Set | Reference (predicate base disposition) | codex (iteration 6, attempt 3) |
|---|---|---|---|
| contributor → gal | checklist | — | narrowMatch 0.55 conditional |
| contributor → sample coordinator | checklist | — | narrowMatch 0.55 conditional |
| contributor → sample coordinator affiliation | checklist | — | narrowMatch 0.55 conditional |
| isRelatedTo → sample derived from | checklist | — | narrowMatch 0.55 conditional |
| isRelatedTo → sample same as | checklist | — | narrowMatch 0.55 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 48 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 46 (reference: 38)
- Positive rows without value_transformation: 0; without comment: 0

