# Blind run: codex-astra

Run folder: `codex-astra`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `biosample_to_ERC000053.sssom.tsv` | 130 | 0 errors |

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
| skos:narrowMatch | 40 | 82 |
| skos:relatedMatch | 6 | 2 |
| **total** | 62 | 92 |

| Set | reference pairs | codex-astra pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 52 | 92 | 49 | 45 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 49 (same predicate: 45)
- Pairs only in the reference: 13
- Pairs only in codex-astra: 43

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | codex-astra |
|---|---|---|---|
| collectionMethod → sample collection method | checklist | exactMatch 0.8 conditional | narrowMatch 0.76 conditional |
| hasPart → relationship | checklist | broadMatch 0.55 conditional | narrowMatch 0.6 conditional |
| isPartOf → relationship | checklist | broadMatch 0.55 conditional | narrowMatch 0.6 conditional |
| sampleType → organism part | checklist | closeMatch 0.55 conditional | narrowMatch 0.6 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | codex-astra |
|---|---|---|---|
| alternateIdentifier → alias | core | narrowMatch 0.55 conditional | — |
| alternateIdentifier → sample same as | checklist | narrowMatch 0.55 conditional | — |
| cellType → culture or strain id | checklist | narrowMatch 0.55 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 conditional | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| identifier → alias | core | narrowMatch 0.6 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in codex-astra

| Pair | Set | Reference (predicate base disposition) | codex-astra |
|---|---|---|---|
| alternateIdentifier → specimen voucher | checklist | — | narrowMatch 0.6 conditional |
| collector → barcoding center | checklist | — | narrowMatch 0.6 conditional |
| collector → gal | checklist | — | narrowMatch 0.6 conditional |
| collector → identified by | checklist | — | narrowMatch 0.6 conditional |
| collector → identifier affiliation | checklist | — | narrowMatch 0.6 conditional |
| collector → sample coordinator | checklist | — | narrowMatch 0.6 conditional |
| collector → sample coordinator affiliation | checklist | — | narrowMatch 0.6 conditional |
| contactPoint → barcoding center | checklist | — | narrowMatch 0.6 conditional |
| contactPoint → gal | checklist | — | narrowMatch 0.6 conditional |
| contactPoint → identified by | checklist | — | narrowMatch 0.6 conditional |
| contactPoint → identifier affiliation | checklist | — | narrowMatch 0.6 conditional |
| contributor → gal | checklist | — | narrowMatch 0.6 conditional |
| contributor → sample coordinator | checklist | — | narrowMatch 0.6 conditional |
| contributor → sample coordinator affiliation | checklist | — | narrowMatch 0.6 conditional |
| hasPart → bio material | checklist | — | narrowMatch 0.6 conditional |
| hasPart → culture or strain id | checklist | — | narrowMatch 0.6 conditional |
| hasPart → proxy biomaterial | checklist | — | narrowMatch 0.6 conditional |
| hasPart → proxy voucher | checklist | — | narrowMatch 0.6 conditional |
| hasPart → sample derived from | checklist | — | narrowMatch 0.6 conditional |
| hasPart → sample symbiont of | checklist | — | narrowMatch 0.6 conditional |
| hasPart → specimen voucher | checklist | — | narrowMatch 0.6 conditional |
| hasPart → symbiont | checklist | — | narrowMatch 0.6 conditional |
| identifier → specimen voucher | checklist | — | narrowMatch 0.6 conditional |
| identifier → tolid | checklist | — | narrowMatch 0.6 conditional |
| isPartOf → culture or strain id | checklist | — | narrowMatch 0.6 conditional |
| isPartOf → proxy biomaterial | checklist | — | narrowMatch 0.6 conditional |
| isPartOf → proxy voucher | checklist | — | narrowMatch 0.6 conditional |
| isPartOf → sample symbiont of | checklist | — | narrowMatch 0.6 conditional |
| isPartOf → specimen voucher | checklist | — | narrowMatch 0.6 conditional |
| isPartOf → symbiont | checklist | — | narrowMatch 0.6 conditional |
| isRelatedTo → bio material | checklist | — | narrowMatch 0.6 conditional |
| isRelatedTo → culture or strain id | checklist | — | narrowMatch 0.6 conditional |
| isRelatedTo → sample derived from | checklist | — | narrowMatch 0.6 conditional |
| maintainer → barcoding center | checklist | — | narrowMatch 0.6 conditional |
| maintainer → identified by | checklist | — | narrowMatch 0.6 conditional |
| maintainer → identifier affiliation | checklist | — | narrowMatch 0.6 conditional |
| name → gal sample id | checklist | — | relatedMatch 0.55 conditional |
| submitter → barcoding center | checklist | — | narrowMatch 0.6 conditional |
| submitter → gal | checklist | — | narrowMatch 0.6 conditional |
| submitter → identified by | checklist | — | narrowMatch 0.6 conditional |
| submitter → identifier affiliation | checklist | — | narrowMatch 0.6 conditional |
| submitter → sample coordinator | checklist | — | narrowMatch 0.6 conditional |
| submitter → sample coordinator affiliation | checklist | — | narrowMatch 0.6 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 92 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 38 (reference: 38)
- Positive rows without value_transformation: 0; without comment: 0

