# Blind run: pi-qwen (iteration 5, attempt 2)

Run folder: `pi-qwen`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `biosample-0.2-draft_to_ena-sample-core.sssom.tsv` | 62 | 0 errors |
| `biosample-0.2-draft_to_erc000053.sssom.tsv` | 92 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.6.1 | pi-qwen (iteration 5, attempt 2) |
|---|---|---|
| skos:broadMatch | 5 | 2 |
| skos:closeMatch | 2 | 0 |
| skos:exactMatch | 9 | 11 |
| skos:narrowMatch | 41 | 32 |
| skos:relatedMatch | 6 | 0 |
| **total** | 63 | 45 |

| Set | reference pairs | pi-qwen (iteration 5, attempt 2) pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 53 | 41 | 34 | 25 |
| core | 10 | 4 | 4 | 4 |

- Pairs in both: 38 (same predicate: 29)
- Pairs only in the reference: 25
- Pairs only in pi-qwen (iteration 5, attempt 2): 7

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | pi-qwen (iteration 5, attempt 2) |
|---|---|---|---|
| developmentalStage → lifestage | checklist | closeMatch 0.8 conditional | narrowMatch 0.70 conditional |
| environmentalSystem → habitat | checklist | exactMatch 0.85 conditional | broadMatch 0.75 conditional |
| locationOfOrigin → geographic location country andor sea | checklist | narrowMatch 0.75 conditional | exactMatch 0.80 conditional |
| locationOfOrigin → geographic location latitude | checklist | narrowMatch 0.8 conditional | exactMatch 0.80 conditional |
| locationOfOrigin → geographic location longitude | checklist | narrowMatch 0.8 conditional | exactMatch 0.80 conditional |
| locationOfOrigin → geographic location region and locality | checklist | narrowMatch 0.7 conditional | exactMatch 0.80 conditional |
| project → project name | checklist | exactMatch 0.8 conditional | narrowMatch 0.80 direct |
| sampleType → organism part | checklist | closeMatch 0.55 conditional | narrowMatch 0.55 conditional |
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | narrowMatch 0.80 direct |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | pi-qwen (iteration 5, attempt 2) |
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
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| hasPart → relationship | checklist | broadMatch 0.55 conditional | — |
| isPartOf → bio material | checklist | narrowMatch 0.5 conditional | — |
| isPartOf → relationship | checklist | broadMatch 0.55 conditional | — |
| isRelatedTo → proxy biomaterial | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → proxy voucher | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → specimen voucher | checklist | narrowMatch 0.5 conditional | — |
| isRelatedTo → symbiont | checklist | narrowMatch 0.5 conditional | — |
| maintainer → gal | checklist | narrowMatch 0.5 conditional | — |
| sameAs → sample same as | checklist | narrowMatch 0.6 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in pi-qwen (iteration 5, attempt 2)

| Pair | Set | Reference (predicate base disposition) | pi-qwen (iteration 5, attempt 2) |
|---|---|---|---|
| contributor → collected by | checklist | — | narrowMatch 0.55 conditional |
| contributor → collecting institution | checklist | — | narrowMatch 0.50 conditional |
| isRelatedTo → sample derived from | checklist | — | narrowMatch 0.50 conditional |
| isRelatedTo → sample same as | checklist | — | narrowMatch 0.50 conditional |
| sampleProcess → sample collection method | checklist | — | narrowMatch 0.70 conditional |
| submitter → sample coordinator | checklist | — | narrowMatch 0.60 conditional |
| submitter → sample coordinator affiliation | checklist | — | narrowMatch 0.60 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 45 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 109 (reference: 38)
- Positive rows without value_transformation: 0; without comment: 0

