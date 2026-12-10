# Blind run: codex

Run folder: `codex`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `biosample-0.2-draft_to_erc000053.sssom.tsv` | 112 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.7.1 | codex |
|---|---|---|
| skos:broadMatch | 5 | 3 |
| skos:closeMatch | 2 | 0 |
| skos:exactMatch | 9 | 3 |
| skos:narrowMatch | 40 | 70 |
| skos:relatedMatch | 6 | 0 |
| **total** | 62 | 76 |

| Set | reference pairs | codex pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 52 | 76 | 49 | 41 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 49 (same predicate: 41)
- Pairs only in the reference: 13
- Pairs only in codex: 27

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | codex |
|---|---|---|---|
| collectionMethod → sample collection method | checklist | exactMatch 0.8 conditional | narrowMatch 0.84 conditional |
| dateCollected → collection date | checklist | exactMatch 0.8 conditional | broadMatch 0.84 conditional |
| developmentalStage → lifestage | checklist | closeMatch 0.8 conditional | narrowMatch 0.60 conditional |
| hasPart → relationship | checklist | broadMatch 0.55 conditional | narrowMatch 0.55 conditional |
| isPartOf → relationship | checklist | broadMatch 0.55 conditional | narrowMatch 0.55 conditional |
| project → project name | checklist | exactMatch 0.8 conditional | narrowMatch 0.60 conditional |
| sampleType → organism part | checklist | closeMatch 0.55 conditional | narrowMatch 0.55 conditional |
| studyTitle → project name | checklist | relatedMatch 0.6 conditional | narrowMatch 0.55 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | codex |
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

### Only in codex

| Pair | Set | Reference (predicate base disposition) | codex |
|---|---|---|---|
| alternateIdentifier → specimen voucher | checklist | — | narrowMatch 0.50 conditional |
| collector → identified by | checklist | — | narrowMatch 0.55 conditional |
| collector → identifier affiliation | checklist | — | narrowMatch 0.55 conditional |
| contributor → sample coordinator | checklist | — | narrowMatch 0.55 conditional |
| contributor → sample coordinator affiliation | checklist | — | narrowMatch 0.55 conditional |
| identifier → specimen voucher | checklist | — | narrowMatch 0.50 conditional |
| identifier → tolid | checklist | — | narrowMatch 0.55 conditional |
| isPartOf → culture or strain id | checklist | — | narrowMatch 0.55 conditional |
| isPartOf → sample symbiont of | checklist | — | narrowMatch 0.55 conditional |
| isPartOf → symbiont | checklist | — | narrowMatch 0.55 conditional |
| isRelatedTo → bio material | checklist | — | narrowMatch 0.55 conditional |
| isRelatedTo → culture or strain id | checklist | — | narrowMatch 0.55 conditional |
| isRelatedTo → sample derived from | checklist | — | narrowMatch 0.55 conditional |
| locationCreated → elevation | checklist | — | narrowMatch 0.55 conditional |
| locationCreated → geographic location country andor sea | checklist | — | narrowMatch 0.55 conditional |
| locationCreated → geographic location latitude | checklist | — | narrowMatch 0.55 conditional |
| locationCreated → geographic location longitude | checklist | — | narrowMatch 0.55 conditional |
| locationCreated → geographic location region and locality | checklist | — | narrowMatch 0.55 conditional |
| locationCreated → latitude end | checklist | — | narrowMatch 0.55 conditional |
| locationCreated → latitude start | checklist | — | narrowMatch 0.55 conditional |
| locationCreated → longitude end | checklist | — | narrowMatch 0.55 conditional |
| locationCreated → longitude start | checklist | — | narrowMatch 0.55 conditional |
| name → gal sample id | checklist | — | narrowMatch 0.55 conditional |
| project → barcoding center | checklist | — | narrowMatch 0.55 conditional |
| project → gal | checklist | — | narrowMatch 0.55 conditional |
| submitter → gal | checklist | — | narrowMatch 0.55 conditional |
| taxonomicRange → culture or strain id | checklist | — | narrowMatch 0.55 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 76 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 36 (reference: 38)
- Positive rows without value_transformation: 0; without comment: 0

