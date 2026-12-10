# Blind run: pi-qwen (iteration 5, attempt 3)

Run folder: `pi-qwen`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `biosample-0.2-draft_to_erc000053.sssom.tsv` | 91 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.6.1 | pi-qwen (iteration 5, attempt 3) |
|---|---|---|
| skos:broadMatch | 5 | 0 |
| skos:closeMatch | 2 | 2 |
| skos:exactMatch | 9 | 5 |
| skos:narrowMatch | 41 | 23 |
| skos:relatedMatch | 6 | 1 |
| **total** | 63 | 31 |

| Set | reference pairs | pi-qwen (iteration 5, attempt 3) pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 53 | 31 | 23 | 17 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 23 (same predicate: 17)
- Pairs only in the reference: 40
- Pairs only in pi-qwen (iteration 5, attempt 3): 8

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | pi-qwen (iteration 5, attempt 3) |
|---|---|---|---|
| anatomicalStructure → organism part | checklist | broadMatch 0.85 conditional | exactMatch 0.80 conditional |
| collector → collected by | checklist | exactMatch 0.85 conditional | narrowMatch 0.60 conditional |
| environmentalSystem → habitat | checklist | exactMatch 0.85 conditional | closeMatch 0.75 conditional |
| locationOfOrigin → geographic location country andor sea | checklist | narrowMatch 0.75 conditional | relatedMatch 0.60 lookup |
| project → project name | checklist | exactMatch 0.8 conditional | narrowMatch 0.80 conditional |
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | exactMatch 0.80 direct |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | pi-qwen (iteration 5, attempt 3) |
|---|---|---|---|
| alternateIdentifier → alias | core | narrowMatch 0.55 conditional | — |
| alternateIdentifier → gal sample id | checklist | narrowMatch 0.5 conditional | — |
| alternateIdentifier → sample same as | checklist | narrowMatch 0.55 conditional | — |
| alternateIdentifier → specimen id | checklist | narrowMatch 0.5 conditional | — |
| alternateIdentifier → tolid | checklist | narrowMatch 0.5 conditional | — |
| anatomicalSystem → organism part | checklist | broadMatch 0.6 conditional | — |
| cellType → culture or strain id | checklist | narrowMatch 0.55 conditional | — |
| contactPoint → sample coordinator | checklist | narrowMatch 0.5 conditional | — |
| contactPoint → sample coordinator affiliation | checklist | narrowMatch 0.5 conditional | — |
| contributor → barcoding center | checklist | narrowMatch 0.5 conditional | — |
| contributor → identifier affiliation | checklist | narrowMatch 0.5 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 conditional | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| hasPart → relationship | checklist | broadMatch 0.55 conditional | — |
| identifier → alias | core | narrowMatch 0.6 conditional | — |
| isPartOf → bio material | checklist | narrowMatch 0.5 conditional | — |
| isPartOf → relationship | checklist | broadMatch 0.55 conditional | — |
| isPartOf → sample derived from | checklist | narrowMatch 0.55 conditional | — |
| isRelatedTo → proxy biomaterial | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → proxy voucher | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → relationship | checklist | narrowMatch 0.6 conditional | — |
| isRelatedTo → sample symbiont of | checklist | narrowMatch 0.55 conditional | — |
| isRelatedTo → specimen voucher | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → symbiont | checklist | narrowMatch 0.5 conditional | — |
| locationOfOrigin → elevation | checklist | narrowMatch 0.7 conditional | — |
| locationOfOrigin → geographic location region and locality | checklist | narrowMatch 0.7 conditional | — |
| locationOfOrigin → latitude end | checklist | narrowMatch 0.6 conditional | — |
| locationOfOrigin → latitude start | checklist | narrowMatch 0.6 conditional | — |
| locationOfOrigin → longitude end | checklist | narrowMatch 0.6 conditional | — |
| locationOfOrigin → longitude start | checklist | narrowMatch 0.6 conditional | — |
| maintainer → gal | checklist | narrowMatch 0.5 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sameAs → sample same as | checklist | narrowMatch 0.6 conditional | — |
| sampleType → organism part | checklist | closeMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in pi-qwen (iteration 5, attempt 3)

| Pair | Set | Reference (predicate base disposition) | pi-qwen (iteration 5, attempt 3) |
|---|---|---|---|
| additionalProperty → sample collection method | checklist | — | narrowMatch 0.50 conditional |
| identifier → barcoding center | checklist | — | narrowMatch 0.50 conditional |
| identifier → culture or strain id | checklist | — | narrowMatch 0.50 conditional |
| identifier → gal | checklist | — | narrowMatch 0.50 conditional |
| maintainer → identified by | checklist | — | narrowMatch 0.55 conditional |
| maintainer → identifier affiliation | checklist | — | narrowMatch 0.55 conditional |
| name → specimen id | checklist | — | narrowMatch 0.60 conditional |
| submitter → sample coordinator | checklist | — | narrowMatch 0.55 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 31 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 60 (reference: 38)
- Positive rows without value_transformation: 0; without comment: 0

