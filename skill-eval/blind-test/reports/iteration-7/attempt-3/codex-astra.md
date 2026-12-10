# Blind run: codex-astra

Run folder: `codex-astra`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `biosample_to_erc000053.sssom.tsv` | 118 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.7.1 | codex-astra |
|---|---|---|
| skos:broadMatch | 5 | 2 |
| skos:closeMatch | 2 | 1 |
| skos:exactMatch | 9 | 6 |
| skos:narrowMatch | 40 | 68 |
| skos:relatedMatch | 6 | 1 |
| **total** | 62 | 78 |

| Set | reference pairs | codex-astra pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 52 | 78 | 47 | 45 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 47 (same predicate: 45)
- Pairs only in the reference: 15
- Pairs only in codex-astra: 31

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | codex-astra |
|---|---|---|---|
| hasPart → relationship | checklist | broadMatch 0.55 conditional | narrowMatch 0.55 conditional |
| isPartOf → relationship | checklist | broadMatch 0.55 conditional | narrowMatch 0.55 conditional |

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
| sampleType → organism part | checklist | closeMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in codex-astra

| Pair | Set | Reference (predicate base disposition) | codex-astra |
|---|---|---|---|
| alternateIdentifier → specimen voucher | checklist | — | narrowMatch 0.5 conditional |
| collector → barcoding center | checklist | — | narrowMatch 0.55 conditional |
| collector → gal | checklist | — | narrowMatch 0.55 conditional |
| collector → identified by | checklist | — | narrowMatch 0.55 conditional |
| collector → identifier affiliation | checklist | — | narrowMatch 0.55 conditional |
| collector → sample coordinator | checklist | — | narrowMatch 0.55 conditional |
| collector → sample coordinator affiliation | checklist | — | narrowMatch 0.55 conditional |
| contactPoint → barcoding center | checklist | — | narrowMatch 0.55 conditional |
| contactPoint → gal | checklist | — | narrowMatch 0.55 conditional |
| contactPoint → identified by | checklist | — | narrowMatch 0.55 conditional |
| contactPoint → identifier affiliation | checklist | — | narrowMatch 0.55 conditional |
| contributor → gal | checklist | — | narrowMatch 0.55 conditional |
| contributor → sample coordinator | checklist | — | narrowMatch 0.55 conditional |
| contributor → sample coordinator affiliation | checklist | — | narrowMatch 0.55 conditional |
| hasPart → specimen voucher | checklist | — | narrowMatch 0.55 conditional |
| identifier → specimen voucher | checklist | — | narrowMatch 0.5 conditional |
| identifier → tolid | checklist | — | narrowMatch 0.5 conditional |
| isPartOf → culture or strain id | checklist | — | narrowMatch 0.55 conditional |
| isRelatedTo → bio material | checklist | — | narrowMatch 0.55 conditional |
| isRelatedTo → culture or strain id | checklist | — | narrowMatch 0.55 conditional |
| isRelatedTo → sample derived from | checklist | — | narrowMatch 0.55 conditional |
| maintainer → barcoding center | checklist | — | narrowMatch 0.55 conditional |
| maintainer → identified by | checklist | — | narrowMatch 0.55 conditional |
| maintainer → identifier affiliation | checklist | — | narrowMatch 0.55 conditional |
| name → gal sample id | checklist | — | relatedMatch 0.55 conditional |
| submitter → barcoding center | checklist | — | narrowMatch 0.55 conditional |
| submitter → gal | checklist | — | narrowMatch 0.55 conditional |
| submitter → identified by | checklist | — | narrowMatch 0.55 conditional |
| submitter → identifier affiliation | checklist | — | narrowMatch 0.55 conditional |
| submitter → sample coordinator | checklist | — | narrowMatch 0.55 conditional |
| submitter → sample coordinator affiliation | checklist | — | narrowMatch 0.55 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 78 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 40 (reference: 38)
- Positive rows without value_transformation: 0; without comment: 0

