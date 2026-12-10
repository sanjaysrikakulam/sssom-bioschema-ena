# Blind run: opus

Run folder: `opus`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` | 88 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.7.1 | opus |
|---|---|---|
| skos:broadMatch | 5 | 2 |
| skos:closeMatch | 2 | 1 |
| skos:exactMatch | 9 | 5 |
| skos:narrowMatch | 40 | 39 |
| skos:relatedMatch | 6 | 0 |
| **total** | 62 | 47 |

| Set | reference pairs | opus pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 52 | 47 | 39 | 37 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 39 (same predicate: 37)
- Pairs only in the reference: 23
- Pairs only in opus: 8

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | opus |
|---|---|---|---|
| collectionMethod → sample collection method | checklist | exactMatch 0.8 conditional | narrowMatch 0.75 direct |
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | narrowMatch 0.50 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | opus |
|---|---|---|---|
| alternateIdentifier → alias | core | narrowMatch 0.55 conditional | — |
| alternateIdentifier → gal sample id | checklist | narrowMatch 0.5 conditional | — |
| alternateIdentifier → specimen id | checklist | narrowMatch 0.5 conditional | — |
| alternateIdentifier → tolid | checklist | narrowMatch 0.5 conditional | — |
| contactPoint → sample coordinator | checklist | narrowMatch 0.5 conditional | — |
| contactPoint → sample coordinator affiliation | checklist | narrowMatch 0.5 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 conditional | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| hasPart → relationship | checklist | broadMatch 0.55 conditional | — |
| identifier → alias | core | narrowMatch 0.6 conditional | — |
| isPartOf → relationship | checklist | broadMatch 0.55 conditional | — |
| isRelatedTo → specimen voucher | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → symbiont | checklist | narrowMatch 0.5 conditional | — |
| maintainer → sample coordinator | checklist | narrowMatch 0.55 conditional | — |
| maintainer → sample coordinator affiliation | checklist | narrowMatch 0.55 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sampleType → organism part | checklist | closeMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in opus

| Pair | Set | Reference (predicate base disposition) | opus |
|---|---|---|---|
| biologicalRole → symbiont | checklist | — | narrowMatch 0.50 conditional |
| contributor → sample coordinator | checklist | — | narrowMatch 0.55 conditional |
| contributor → sample coordinator affiliation | checklist | — | narrowMatch 0.50 conditional |
| identifier → specimen voucher | checklist | — | narrowMatch 0.50 conditional |
| identifier → tolid | checklist | — | narrowMatch 0.50 conditional |
| isPartOf → specimen id | checklist | — | narrowMatch 0.50 conditional |
| isPartOf → specimen voucher | checklist | — | narrowMatch 0.50 conditional |
| isPartOf → tolid | checklist | — | narrowMatch 0.50 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 47 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 41 (reference: 38)
- Positive rows without value_transformation: 0; without comment: 0

