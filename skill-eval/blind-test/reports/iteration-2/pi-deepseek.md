# Blind run: pi-deepseek

Run folder: `pi-deepseek`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` | 92 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.4.2 | pi-deepseek |
|---|---|---|
| skos:broadMatch | 2 | 1 |
| skos:closeMatch | 1 | 1 |
| skos:exactMatch | 8 | 5 |
| skos:relatedMatch | 34 | 12 |
| **total** | 45 | 19 |

| Set | reference pairs | pi-deepseek pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 35 | 19 | 19 | 19 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 19 (same predicate: 19)
- Pairs only in the reference: 26
- Pairs only in pi-deepseek: 0

### Same pair, different predicate

None.

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | pi-deepseek |
|---|---|---|---|
| alternateIdentifier → alias | core | relatedMatch 0.55 conditional | — |
| alternateIdentifier → gal sample id | checklist | relatedMatch 0.5 conditional | — |
| alternateIdentifier → sample same as | checklist | relatedMatch 0.55 conditional | — |
| alternateIdentifier → specimen id | checklist | relatedMatch 0.5 conditional | — |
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
| isPartOf → relationship | checklist | relatedMatch 0.55 conditional | — |
| isPartOf → sample derived from | checklist | relatedMatch 0.55 conditional | — |
| isRelatedTo → relationship | checklist | relatedMatch 0.6 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sampleType → organism part | checklist | relatedMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in pi-deepseek

None.

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 19 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 73 (reference: 57)
- Positive rows without value_transformation: 0; without comment: 0

