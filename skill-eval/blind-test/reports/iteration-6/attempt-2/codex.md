# Blind run: codex (iteration 6, attempt 2)

Run folder: `codex`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `biosample-0.2-draft_to_erc000053.sssom.tsv` | 93 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.7.0 | codex (iteration 6, attempt 2) |
|---|---|---|
| skos:broadMatch | 5 | 3 |
| skos:closeMatch | 2 | 1 |
| skos:exactMatch | 9 | 3 |
| skos:narrowMatch | 41 | 43 |
| skos:relatedMatch | 6 | 1 |
| **total** | 63 | 51 |

| Set | reference pairs | codex (iteration 6, attempt 2) pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 53 | 51 | 44 | 37 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 44 (same predicate: 37)
- Pairs only in the reference: 19
- Pairs only in codex (iteration 6, attempt 2): 7

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | codex (iteration 6, attempt 2) |
|---|---|---|---|
| collectionMethod → sample collection method | checklist | exactMatch 0.8 conditional | narrowMatch .78 conditional |
| environmentalSystem → habitat | checklist | exactMatch 0.85 conditional | broadMatch .80 conditional |
| hasPart → relationship | checklist | broadMatch 0.55 conditional | narrowMatch .57 conditional |
| isPartOf → relationship | checklist | broadMatch 0.55 conditional | narrowMatch .57 conditional |
| isRelatedTo → symbiont | checklist | narrowMatch 0.5 conditional | relatedMatch .53 conditional |
| project → project name | checklist | exactMatch 0.8 conditional | narrowMatch .60 conditional |
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | narrowMatch .55 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | codex (iteration 6, attempt 2) |
|---|---|---|---|
| alternateIdentifier → alias | core | narrowMatch 0.55 conditional | — |
| alternateIdentifier → sample same as | checklist | narrowMatch 0.55 conditional | — |
| cellType → culture or strain id | checklist | narrowMatch 0.55 conditional | — |
| contactPoint → sample coordinator | checklist | narrowMatch 0.5 conditional | — |
| contactPoint → sample coordinator affiliation | checklist | narrowMatch 0.5 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 conditional | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| identifier → alias | core | narrowMatch 0.6 conditional | — |
| isPartOf → bio material | checklist | narrowMatch 0.5 conditional | — |
| isPartOf → sample derived from | checklist | narrowMatch 0.55 conditional | — |
| maintainer → gal | checklist | narrowMatch 0.5 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sampleType → organism part | checklist | closeMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in codex (iteration 6, attempt 2)

| Pair | Set | Reference (predicate base disposition) | codex (iteration 6, attempt 2) |
|---|---|---|---|
| contributor → gal | checklist | — | narrowMatch .53 conditional |
| contributor → sample coordinator | checklist | — | narrowMatch .50 conditional |
| contributor → sample coordinator affiliation | checklist | — | narrowMatch .50 conditional |
| isRelatedTo → bio material | checklist | — | narrowMatch .55 conditional |
| isRelatedTo → culture or strain id | checklist | — | narrowMatch .55 conditional |
| isRelatedTo → sample derived from | checklist | — | narrowMatch .55 conditional |
| isRelatedTo → sample same as | checklist | — | narrowMatch .55 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 51 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 42 (reference: 38)
- Positive rows without value_transformation: 0; without comment: 0

