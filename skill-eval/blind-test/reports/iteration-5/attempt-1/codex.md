# Blind run: codex (iteration 5, attempt 1)

Run folder: `codex`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `biosample-0.2-draft_to_erc000053.sssom.tsv` | 92 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.6.1 | codex (iteration 5, attempt 1) |
|---|---|---|
| skos:broadMatch | 5 | 2 |
| skos:closeMatch | 2 | 1 |
| skos:exactMatch | 9 | 4 |
| skos:narrowMatch | 41 | 41 |
| skos:relatedMatch | 6 | 1 |
| **total** | 63 | 49 |

| Set | reference pairs | codex (iteration 5, attempt 1) pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 53 | 49 | 43 | 41 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 43 (same predicate: 41)
- Pairs only in the reference: 20
- Pairs only in codex (iteration 5, attempt 1): 6

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | codex (iteration 5, attempt 1) |
|---|---|---|---|
| collectionMethod → sample collection method | checklist | exactMatch 0.8 conditional | narrowMatch 0.83 conditional |
| project → project name | checklist | exactMatch 0.8 conditional | narrowMatch 0.80 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | codex (iteration 5, attempt 1) |
|---|---|---|---|
| alternateIdentifier → alias | core | narrowMatch 0.55 conditional | — |
| alternateIdentifier → sample same as | checklist | narrowMatch 0.55 conditional | — |
| cellType → culture or strain id | checklist | narrowMatch 0.55 conditional | — |
| contactPoint → sample coordinator | checklist | narrowMatch 0.5 conditional | — |
| contactPoint → sample coordinator affiliation | checklist | narrowMatch 0.5 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 conditional | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| hasPart → relationship | checklist | broadMatch 0.55 conditional | — |
| identifier → alias | core | narrowMatch 0.6 conditional | — |
| isPartOf → bio material | checklist | narrowMatch 0.5 conditional | — |
| isPartOf → relationship | checklist | broadMatch 0.55 conditional | — |
| maintainer → gal | checklist | narrowMatch 0.5 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sampleType → organism part | checklist | closeMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in codex (iteration 5, attempt 1)

| Pair | Set | Reference (predicate base disposition) | codex (iteration 5, attempt 1) |
|---|---|---|---|
| contributor → gal | checklist | — | narrowMatch 0.55 conditional |
| contributor → sample coordinator | checklist | — | narrowMatch 0.54 conditional |
| contributor → sample coordinator affiliation | checklist | — | narrowMatch 0.54 conditional |
| isRelatedTo → bio material | checklist | — | narrowMatch 0.53 conditional |
| isRelatedTo → culture or strain id | checklist | — | narrowMatch 0.52 conditional |
| isRelatedTo → sample derived from | checklist | — | narrowMatch 0.55 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 49 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 43 (reference: 38)
- Positive rows without value_transformation: 0; without comment: 0

