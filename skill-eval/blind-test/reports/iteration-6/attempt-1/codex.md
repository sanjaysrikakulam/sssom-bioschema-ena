# Blind run: codex (iteration 6, attempt 1)

Run folder: `codex`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `bioschemas-biosample-0.2-draft_to_erc000053.sssom.tsv` | 97 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.7.0 | codex (iteration 6, attempt 1) |
|---|---|---|
| skos:broadMatch | 5 | 3 |
| skos:closeMatch | 2 | 0 |
| skos:exactMatch | 9 | 2 |
| skos:narrowMatch | 41 | 49 |
| skos:relatedMatch | 6 | 1 |
| **total** | 63 | 55 |

| Set | reference pairs | codex (iteration 6, attempt 1) pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 53 | 55 | 45 | 36 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 45 (same predicate: 36)
- Pairs only in the reference: 18
- Pairs only in codex (iteration 6, attempt 1): 10

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | codex (iteration 6, attempt 1) |
|---|---|---|---|
| collectionMethod → sample collection method | checklist | exactMatch 0.8 conditional | narrowMatch 0.82 conditional |
| dateCollected → collection date | checklist | exactMatch 0.8 conditional | broadMatch 0.84 conditional |
| developmentalStage → lifestage | checklist | closeMatch 0.8 conditional | narrowMatch 0.60 conditional |
| environmentalSystem → habitat | checklist | exactMatch 0.85 conditional | broadMatch 0.82 conditional |
| hasPart → relationship | checklist | broadMatch 0.55 conditional | narrowMatch 0.55 conditional |
| isPartOf → relationship | checklist | broadMatch 0.55 conditional | narrowMatch 0.55 conditional |
| isRelatedTo → symbiont | checklist | narrowMatch 0.5 conditional | relatedMatch 0.56 conditional |
| project → project name | checklist | exactMatch 0.8 conditional | narrowMatch 0.60 conditional |
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | narrowMatch 0.55 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | codex (iteration 6, attempt 1) |
|---|---|---|---|
| alternateIdentifier → alias | core | narrowMatch 0.55 conditional | — |
| alternateIdentifier → sample same as | checklist | narrowMatch 0.55 conditional | — |
| anatomicalSystem → organism part | checklist | broadMatch 0.6 conditional | — |
| cellType → culture or strain id | checklist | narrowMatch 0.55 conditional | — |
| contactPoint → sample coordinator | checklist | narrowMatch 0.5 conditional | — |
| contactPoint → sample coordinator affiliation | checklist | narrowMatch 0.5 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 conditional | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| identifier → alias | core | narrowMatch 0.6 conditional | — |
| maintainer → gal | checklist | narrowMatch 0.5 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sampleType → organism part | checklist | closeMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in codex (iteration 6, attempt 1)

| Pair | Set | Reference (predicate base disposition) | codex (iteration 6, attempt 1) |
|---|---|---|---|
| collector → identified by | checklist | — | narrowMatch 0.55 conditional |
| collector → identifier affiliation | checklist | — | narrowMatch 0.55 conditional |
| contributor → gal | checklist | — | narrowMatch 0.55 conditional |
| contributor → sample coordinator | checklist | — | narrowMatch 0.55 conditional |
| contributor → sample coordinator affiliation | checklist | — | narrowMatch 0.55 conditional |
| isRelatedTo → bio material | checklist | — | narrowMatch 0.55 conditional |
| isRelatedTo → sample derived from | checklist | — | narrowMatch 0.55 conditional |
| isRelatedTo → sample same as | checklist | — | narrowMatch 0.55 conditional |
| name → gal sample id | checklist | — | narrowMatch 0.55 conditional |
| submitter → gal | checklist | — | narrowMatch 0.55 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 55 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 42 (reference: 38)
- Positive rows without value_transformation: 0; without comment: 0

