# Blind run: codex-astra

Run folder: `codex-astra`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `biosample_to_erc000053.sssom.tsv` | 94 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.7.1 | codex-astra |
|---|---|---|
| skos:broadMatch | 5 | 2 |
| skos:closeMatch | 2 | 1 |
| skos:exactMatch | 9 | 5 |
| skos:narrowMatch | 40 | 44 |
| skos:relatedMatch | 6 | 2 |
| **total** | 62 | 54 |

| Set | reference pairs | codex-astra pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 52 | 54 | 46 | 45 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 46 (same predicate: 45)
- Pairs only in the reference: 16
- Pairs only in codex-astra: 8

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | codex-astra |
|---|---|---|---|
| collectionMethod → sample collection method | checklist | exactMatch 0.8 conditional | narrowMatch 0.65 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | codex-astra |
|---|---|---|---|
| alternateIdentifier → alias | core | narrowMatch 0.55 conditional | — |
| alternateIdentifier → sample same as | checklist | narrowMatch 0.55 conditional | — |
| cellType → culture or strain id | checklist | narrowMatch 0.55 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 conditional | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| hasPart → relationship | checklist | broadMatch 0.55 conditional | — |
| identifier → alias | core | narrowMatch 0.6 conditional | — |
| isPartOf → relationship | checklist | broadMatch 0.55 conditional | — |
| maintainer → gal | checklist | narrowMatch 0.5 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sampleType → organism part | checklist | closeMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in codex-astra

| Pair | Set | Reference (predicate base disposition) | codex-astra |
|---|---|---|---|
| contributor → gal | checklist | — | narrowMatch 0.58 conditional |
| contributor → sample coordinator | checklist | — | narrowMatch 0.58 conditional |
| contributor → sample coordinator affiliation | checklist | — | narrowMatch 0.58 conditional |
| hasPart → specimen voucher | checklist | — | narrowMatch 0.55 conditional |
| identifier → tolid | checklist | — | narrowMatch 0.58 conditional |
| isRelatedTo → bio material | checklist | — | narrowMatch 0.58 conditional |
| isRelatedTo → culture or strain id | checklist | — | narrowMatch 0.58 conditional |
| isRelatedTo → sample derived from | checklist | — | narrowMatch 0.58 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 54 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 40 (reference: 38)
- Positive rows without value_transformation: 0; without comment: 0

