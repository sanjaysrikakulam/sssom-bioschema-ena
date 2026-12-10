# Blind run: codex

Run folder: `codex`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `bioschemas-biosample_to_ena-erc000053.sssom.tsv` | 106 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.7.1 | codex |
|---|---|---|
| skos:broadMatch | 5 | 3 |
| skos:closeMatch | 2 | 0 |
| skos:exactMatch | 9 | 4 |
| skos:narrowMatch | 40 | 59 |
| skos:relatedMatch | 6 | 0 |
| **total** | 62 | 66 |

| Set | reference pairs | codex pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 52 | 66 | 48 | 43 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 48 (same predicate: 43)
- Pairs only in the reference: 14
- Pairs only in codex: 18

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | codex |
|---|---|---|---|
| anatomicalSystem → organism part | checklist | broadMatch 0.6 conditional | narrowMatch 0.55 conditional |
| collectionMethod → sample collection method | checklist | exactMatch 0.8 conditional | narrowMatch 0.80 conditional |
| developmentalStage → lifestage | checklist | closeMatch 0.8 conditional | narrowMatch 0.60 conditional |
| project → project name | checklist | exactMatch 0.8 conditional | narrowMatch 0.60 conditional |
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | narrowMatch 0.55 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | codex |
|---|---|---|---|
| alternateIdentifier → alias | core | narrowMatch 0.55 conditional | — |
| alternateIdentifier → sample same as | checklist | narrowMatch 0.55 conditional | — |
| cellType → culture or strain id | checklist | narrowMatch 0.55 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 conditional | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| identifier → alias | core | narrowMatch 0.6 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sampleType → organism part | checklist | closeMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in codex

| Pair | Set | Reference (predicate base disposition) | codex |
|---|---|---|---|
| contactPoint → barcoding center | checklist | — | narrowMatch 0.55 conditional |
| contactPoint → gal | checklist | — | narrowMatch 0.55 conditional |
| contactPoint → identified by | checklist | — | narrowMatch 0.55 conditional |
| contactPoint → identifier affiliation | checklist | — | narrowMatch 0.55 conditional |
| contributor → gal | checklist | — | narrowMatch 0.55 conditional |
| contributor → sample coordinator | checklist | — | narrowMatch 0.55 conditional |
| contributor → sample coordinator affiliation | checklist | — | narrowMatch 0.55 conditional |
| identifier → tolid | checklist | — | narrowMatch 0.55 conditional |
| isPartOf → culture or strain id | checklist | — | narrowMatch 0.55 conditional |
| isRelatedTo → bio material | checklist | — | narrowMatch 0.60 conditional |
| isRelatedTo → culture or strain id | checklist | — | narrowMatch 0.60 conditional |
| isRelatedTo → sample derived from | checklist | — | narrowMatch 0.60 conditional |
| maintainer → barcoding center | checklist | — | narrowMatch 0.55 conditional |
| maintainer → identified by | checklist | — | narrowMatch 0.55 conditional |
| maintainer → identifier affiliation | checklist | — | narrowMatch 0.55 conditional |
| project → barcoding center | checklist | — | narrowMatch 0.55 conditional |
| project → gal | checklist | — | narrowMatch 0.55 conditional |
| sampleType → symbiont | checklist | — | narrowMatch 0.55 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 66 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 40 (reference: 38)
- Positive rows without value_transformation: 0; without comment: 0

