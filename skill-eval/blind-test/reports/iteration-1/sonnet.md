# Blind run: sonnet

Run folder: `sonnet`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` | 90 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.4.2 | sonnet |
|---|---|---|
| skos:broadMatch | 2 | 2 |
| skos:closeMatch | 1 | 1 |
| skos:exactMatch | 8 | 5 |
| skos:narrowMatch | 0 | 4 |
| skos:relatedMatch | 34 | 13 |
| **total** | 45 | 25 |

| Set | reference pairs | sonnet pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 35 | 25 | 25 | 20 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 25 (same predicate: 20)
- Pairs only in the reference: 20
- Pairs only in sonnet: 0

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | sonnet |
|---|---|---|---|
| alternateIdentifier → sample same as | checklist | relatedMatch 0.55 conditional | narrowMatch 0.6 conditional |
| alternateIdentifier → tolid | checklist | relatedMatch 0.5 conditional | narrowMatch 0.55 conditional |
| anatomicalSystem → organism part | checklist | relatedMatch 0.6 conditional | broadMatch 0.6 conditional |
| isRelatedTo → relationship | checklist | relatedMatch 0.6 conditional | narrowMatch 0.6 conditional |
| sameAs → sample same as | checklist | relatedMatch 0.6 conditional | narrowMatch 0.65 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | sonnet |
|---|---|---|---|
| alternateIdentifier → alias | core | relatedMatch 0.55 conditional | — |
| alternateIdentifier → gal sample id | checklist | relatedMatch 0.5 conditional | — |
| alternateIdentifier → specimen id | checklist | relatedMatch 0.5 conditional | — |
| cellType → culture or strain id | checklist | relatedMatch 0.55 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 direct | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| hasPart → relationship | checklist | relatedMatch 0.55 conditional | — |
| identifier → alias | core | relatedMatch 0.6 conditional | — |
| identifier → gal sample id | checklist | relatedMatch 0.5 conditional | — |
| identifier → specimen id | checklist | relatedMatch 0.5 conditional | — |
| identifier → tolid | checklist | relatedMatch 0.5 conditional | — |
| isPartOf → relationship | checklist | relatedMatch 0.55 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sampleType → organism part | checklist | relatedMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in sonnet

None.

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 25 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 65 (reference: 57)
- Positive rows without value_transformation: 0; without comment: 0

