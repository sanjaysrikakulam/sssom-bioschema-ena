# Blind run: pi-qwen

Run folder: `pi-qwen`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` | 90 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.4.2 | pi-qwen |
|---|---|---|
| skos:broadMatch | 2 | 1 |
| skos:closeMatch | 1 | 4 |
| skos:exactMatch | 8 | 7 |
| skos:relatedMatch | 34 | 8 |
| **total** | 45 | 20 |

| Set | reference pairs | pi-qwen pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 35 | 20 | 17 | 12 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 17 (same predicate: 12)
- Pairs only in the reference: 28
- Pairs only in pi-qwen: 3

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | pi-qwen |
|---|---|---|---|
| alternateIdentifier → specimen id | checklist | relatedMatch 0.5 conditional | exactMatch 0.65 conditional |
| collector → collecting institution | checklist | relatedMatch 0.7 conditional | closeMatch 0.7 conditional |
| environmentalSystem → habitat | checklist | exactMatch 0.85 conditional | closeMatch 0.8 conditional |
| project → project name | checklist | relatedMatch 0.8 conditional | exactMatch 0.85 direct |
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | closeMatch 0.65 lookup |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | pi-qwen |
|---|---|---|---|
| alternateIdentifier → alias | core | relatedMatch 0.55 conditional | — |
| alternateIdentifier → gal sample id | checklist | relatedMatch 0.5 conditional | — |
| alternateIdentifier → sample same as | checklist | relatedMatch 0.55 conditional | — |
| alternateIdentifier → tolid | checklist | relatedMatch 0.5 conditional | — |
| anatomicalSystem → organism part | checklist | relatedMatch 0.6 conditional | — |
| cellType → culture or strain id | checklist | relatedMatch 0.55 conditional | — |
| dateCollected → original collection date | checklist | relatedMatch 0.6 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 direct | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| hasPart → relationship | checklist | relatedMatch 0.55 conditional | — |
| identifier → alias | core | relatedMatch 0.6 conditional | — |
| identifier → gal sample id | checklist | relatedMatch 0.5 conditional | — |
| identifier → specimen id | checklist | relatedMatch 0.5 conditional | — |
| identifier → tolid | checklist | relatedMatch 0.5 conditional | — |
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
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in pi-qwen

| Pair | Set | Reference (predicate base disposition) | pi-qwen |
|---|---|---|---|
| isRelatedTo → sample collection method | checklist | — | relatedMatch 0.6 conditional |
| isRelatedTo → sample symbiont of | checklist | — | relatedMatch 0.65 conditional |
| name → gal sample id | checklist | — | exactMatch 0.65 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 20 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 70 (reference: 57)
- Positive rows without value_transformation: 0; without comment: 0

