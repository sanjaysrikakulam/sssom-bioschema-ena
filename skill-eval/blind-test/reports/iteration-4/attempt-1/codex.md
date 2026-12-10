# Blind run: codex (iteration 4, attempt 1)

Run folder: `codex`

## Files and validation (reference validator, SSSOM 1.0.0 conformance only)

| File | Rows | Validator |
|---|---|---|
| `biosample-0.2-draft_to_ERC000053.sssom.tsv` | 95 | 0 errors |

## Coverage

- Source properties with at least one row: 60 of 60
- ERC000053 fields with at least one row: 42 of 42
- Objects that match no reference field: none

## Positive rows

| Predicate | reference 1.4.3 | codex (iteration 4, attempt 1) |
|---|---|---|
| skos:broadMatch | 3 | 1 |
| skos:closeMatch | 1 | 1 |
| skos:exactMatch | 9 | 4 |
| skos:narrowMatch | 0 | 1 |
| skos:relatedMatch | 32 | 40 |
| **total** | 45 | 47 |

| Set | reference pairs | codex (iteration 4, attempt 1) pairs | in both | same predicate |
|---|---|---|---|---|
| checklist | 35 | 47 | 30 | 28 |
| core | 10 | 0 | 0 | 0 |

- Pairs in both: 30 (same predicate: 28)
- Pairs only in the reference: 15
- Pairs only in codex (iteration 4, attempt 1): 17

### Same pair, different predicate

| Pair | Set | Reference (predicate base disposition) | codex (iteration 4, attempt 1) |
|---|---|---|---|
| collectionMethod → sample collection method | checklist | exactMatch 0.8 conditional | narrowMatch 0.85 conditional |
| project → project name | checklist | exactMatch 0.8 conditional | relatedMatch 0.60 conditional |

### Only in the reference

| Pair | Set | Reference (predicate base disposition) | codex (iteration 4, attempt 1) |
|---|---|---|---|
| alternateIdentifier → alias | core | relatedMatch 0.55 conditional | — |
| alternateIdentifier → sample same as | checklist | relatedMatch 0.55 conditional | — |
| anatomicalSystem → organism part | checklist | broadMatch 0.6 conditional | — |
| cellType → culture or strain id | checklist | relatedMatch 0.55 conditional | — |
| description → DESCRIPTION | core | exactMatch 0.85 direct | — |
| disambiguatingDescription → DESCRIPTION | core | broadMatch 0.75 conditional | — |
| identifier → alias | core | relatedMatch 0.6 conditional | — |
| name → TITLE | core | exactMatch 0.8 conditional | — |
| sampleType → organism part | checklist | relatedMatch 0.55 conditional | — |
| scientificName → COMMON_NAME | core | relatedMatch 0.8 lookup | — |
| scientificName → SCIENTIFIC_NAME | core | exactMatch 0.8 conditional | — |
| scientificName → TAXON_ID | core | relatedMatch 0.8 lookup | — |
| studyID → project name | checklist | relatedMatch 0.6 lookup | — |
| taxonomicRange → COMMON_NAME | core | relatedMatch 0.6 lookup | — |
| taxonomicRange → TAXON_ID | core | relatedMatch 0.6 lookup | — |

### Only in codex (iteration 4, attempt 1)

| Pair | Set | Reference (predicate base disposition) | codex (iteration 4, attempt 1) |
|---|---|---|---|
| alternateIdentifier → specimen voucher | checklist | — | relatedMatch 0.55 conditional |
| identifier → specimen voucher | checklist | — | relatedMatch 0.55 conditional |
| isRelatedTo → bio material | checklist | — | relatedMatch 0.55 conditional |
| isRelatedTo → culture or strain id | checklist | — | relatedMatch 0.55 conditional |
| isRelatedTo → proxy biomaterial | checklist | — | relatedMatch 0.55 conditional |
| isRelatedTo → proxy voucher | checklist | — | relatedMatch 0.55 conditional |
| isRelatedTo → sample derived from | checklist | — | relatedMatch 0.55 lookup |
| isRelatedTo → sample same as | checklist | — | relatedMatch 0.55 lookup |
| isRelatedTo → sample symbiont of | checklist | — | relatedMatch 0.55 lookup |
| isRelatedTo → specimen voucher | checklist | — | relatedMatch 0.55 conditional |
| isRelatedTo → symbiont | checklist | — | relatedMatch 0.55 conditional |
| locationOfOrigin → latitude end | checklist | — | relatedMatch 0.55 conditional |
| locationOfOrigin → latitude start | checklist | — | relatedMatch 0.55 conditional |
| locationOfOrigin → longitude end | checklist | — | relatedMatch 0.55 conditional |
| locationOfOrigin → longitude start | checklist | — | relatedMatch 0.55 conditional |
| maintainer → sample coordinator | checklist | — | relatedMatch 0.55 conditional |
| maintainer → sample coordinator affiliation | checklist | — | relatedMatch 0.55 conditional |

## Owner decisions applied

- Weighting (confidence = base × 0.75 for inherited): checked on 47 rows with both columns; all correct
- Rows below 0.5 base: 0
- No-match rows: 48 (reference: 57)
- Positive rows without value_transformation: 0; without comment: 0

