# Blind run: pi-qwen

Run folder: `pi-qwen`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `bioschemas-biosample-0.2-DRAFT_to_ENA-ERC000053.sssom.tsv` | 92 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.4.2 | pi-qwen |
|---|---|---|
| skos:broadMatch | 2 | 0 |
| skos:closeMatch | 1 | 1 |
| skos:exactMatch | 8 | 9 |
| skos:relatedMatch | 34 | 9 |
| **total** | 45 | 19 |

| Set | reference pairs | pi-qwen pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 35 | 19 | 12 | 8 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 12 (same predicate: 8)
- Pairs only in the reference: 33
- Pairs only in pi-qwen: 7

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | pi-qwen |
|---|---|---|---|
| anatomicalStructure → organism part | checklist | broadMatch 0.85 conditional | exactMatch 0.85 conditional |
| dateCollected → original collection date | checklist | relatedMatch 0.6 conditional | exactMatch 0.55 conditional |
| locationOfOrigin → geographic location region and locality | checklist | relatedMatch 0.7 conditional | exactMatch 0.70 conditional |
| studyID → project name | checklist | relatedMatch 0.6 lookup | exactMatch 0.55 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | pi-qwen |
|---|---|---|---|
| alternateIdentifier → alias | core | relatedMatch 0.55 conditional | — |
| alternateIdentifier → gal sample id | checklist | relatedMatch 0.5 conditional | — |
| alternateIdentifier → sample same as | checklist | relatedMatch 0.55 conditional | — |
| alternateIdentifier → specimen id | checklist | relatedMatch 0.5 conditional | — |
| alternateIdentifier → tolid | checklist | relatedMatch 0.5 conditional | — |
| anatomicalSystem → organism part | checklist | relatedMatch 0.6 conditional | — |
| cellType → culture or strain id | checklist | relatedMatch 0.55 conditional | — |
| collector → collected by | checklist | exactMatch 0.85 conditional | — |
| collector → collecting institution | checklist | relatedMatch 0.7 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 direct | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| hasPart → relationship | checklist | relatedMatch 0.55 conditional | — |
| identifier → alias | core | relatedMatch 0.6 conditional | — |
| identifier → gal sample id | checklist | relatedMatch 0.5 conditional | — |
| identifier → specimen id | checklist | relatedMatch 0.5 conditional | — |
| identifier → tolid | checklist | relatedMatch 0.5 conditional | — |
| isPartOf → relationship | checklist | relatedMatch 0.55 conditional | — |
| isRelatedTo → relationship | checklist | relatedMatch 0.6 conditional | — |
| locationOfOrigin → elevation | checklist | relatedMatch 0.7 conditional | — |
| locationOfOrigin → geographic location country andor sea | checklist | relatedMatch 0.75 conditional | — |
| locationOfOrigin → original geographic location | checklist | relatedMatch 0.6 conditional | — |
| locationOfOrigin → original geographic location latitude | checklist | relatedMatch 0.6 conditional | — |
| locationOfOrigin → original geographic location longitude | checklist | relatedMatch 0.6 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| project → project name | checklist | relatedMatch 0.8 conditional | — |
| sameAs → sample same as | checklist | relatedMatch 0.6 conditional | — |
| sampleType → organism part | checklist | relatedMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in pi-qwen

| Pair | Set | Reference (predicate base disposition) | pi-qwen |
|---|---|---|---|
| itemLocation → bio material | checklist | — | relatedMatch 0.55 conditional |
| itemLocation → original geographic location | checklist | — | relatedMatch 0.55 conditional |
| locationOfOrigin → latitude end | checklist | — | relatedMatch 0.55 conditional |
| locationOfOrigin → latitude start | checklist | — | relatedMatch 0.55 conditional |
| locationOfOrigin → longitude end | checklist | — | relatedMatch 0.55 conditional |
| locationOfOrigin → longitude start | checklist | — | relatedMatch 0.55 conditional |
| scientificName → organism part | checklist | — | exactMatch 0.55 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 19 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 73 (reference: 57)
- Positive rows without value_transformation: 0; without comment: 0

