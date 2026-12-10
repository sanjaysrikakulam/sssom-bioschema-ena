# Generalisation summary: BioSample 0.2-DRAFT -> ENA ERC000011

Target: 30 fields (2 mandatory). No reference set exists for this target, so nothing here is scored as right or wrong; the table counts what each run asserted.

| Run | Rows | Positive rows | No-match (source) | No-match (target) | Fields with a positive row | Mandatory fields with a positive row | Source properties mapped | Validator (conformance) errors | Predicates |
|---|---|---|---|---|---|---|---|---|---|
| sonnet | 80 | 21 | 47 | 12 | 18 of 30 | 2 of 2 | 13 | 0 | broadMatch 3, exactMatch 4, narrowMatch 14 |
| codex | 83 | 40 | 42 | 1 | 29 of 30 | 2 of 2 | 18 | 0 | broadMatch 3, closeMatch 1, exactMatch 3, narrowMatch 33 |
| codex-astra | 87 | 46 | 40 | 1 | 29 of 30 | 2 of 2 | 20 | 0 | broadMatch 3, exactMatch 3, narrowMatch 40 |
| pi-deepseek | 81 | 12 | 51 | 18 | 12 of 30 | 2 of 2 | 9 | 0 | broadMatch 1, exactMatch 4, narrowMatch 7 |
| opus-high | 87 | 43 | 41 | 3 | 27 of 30 | 2 of 2 | 19 | 0 | broadMatch 3, exactMatch 4, narrowMatch 36 |

## Pairs across runs

58 distinct pairs in all; 11 asserted by every run with the same predicate; 47 differ (missing in at least one run, or another predicate).

- sonnet vs codex: 21 shared pairs (20 same predicate), 0 only sonnet, 19 only codex.
- sonnet vs codex-astra: 20 shared pairs (19 same predicate), 1 only sonnet, 26 only codex-astra.
- sonnet vs pi-deepseek: 12 shared pairs (12 same predicate), 9 only sonnet, 0 only pi-deepseek.
- sonnet vs opus-high: 21 shared pairs (21 same predicate), 0 only sonnet, 22 only opus-high.
- codex vs codex-astra: 35 shared pairs (34 same predicate), 5 only codex, 11 only codex-astra.
- codex vs pi-deepseek: 12 shared pairs (11 same predicate), 28 only codex, 0 only pi-deepseek.
- codex vs opus-high: 35 shared pairs (34 same predicate), 5 only codex, 8 only opus-high.
- codex-astra vs pi-deepseek: 12 shared pairs (11 same predicate), 34 only codex-astra, 0 only pi-deepseek.
- codex-astra vs opus-high: 31 shared pairs (30 same predicate), 15 only codex-astra, 12 only opus-high.
- pi-deepseek vs opus-high: 12 shared pairs (12 same predicate), 0 only pi-deepseek, 31 only opus-high.

| Source property | Target field | sonnet | codex | codex-astra | pi-deepseek | opus-high |
|---|---|---|---|---|---|---|
| alternateIdentifier | specimen_voucher | – | – | – | – | narrowMatch |
| anatomicalStructure | isolation_source | broadMatch | broadMatch | broadMatch | – | broadMatch |
| anatomicalSystem | isolation_source | broadMatch | broadMatch | – | – | broadMatch |
| associatedPhenotype | mating_type | – | narrowMatch | narrowMatch | – | narrowMatch |
| associatedPhenotype | serotype | – | narrowMatch | – | – | narrowMatch |
| associatedPhenotype | serovar | – | narrowMatch | – | – | narrowMatch |
| collector | identified_by | – | – | narrowMatch | – | – |
| contactPoint | collected_by | – | – | narrowMatch | – | – |
| contactPoint | identified_by | – | – | narrowMatch | – | – |
| contributor | collected_by | – | – | narrowMatch | – | – |
| dateCreated | collection_date | – | – | – | – | narrowMatch |
| developmentalStage | dev_stage | exactMatch | narrowMatch | narrowMatch | exactMatch | exactMatch |
| hasPart | specimen_voucher | – | narrowMatch | narrowMatch | – | – |
| identifier | specimen_voucher | – | – | – | – | narrowMatch |
| isPartOf | bio_material | narrowMatch | narrowMatch | narrowMatch | – | narrowMatch |
| isPartOf | cell_line | – | – | – | – | narrowMatch |
| isPartOf | culture_collection | – | narrowMatch | narrowMatch | – | narrowMatch |
| isPartOf | isolate | – | narrowMatch | – | – | narrowMatch |
| isPartOf | specimen_voucher | – | – | narrowMatch | – | narrowMatch |
| isPartOf | tissue_lib | – | narrowMatch | – | – | narrowMatch |
| isRelatedTo | bio_material | narrowMatch | narrowMatch | narrowMatch | – | narrowMatch |
| isRelatedTo | cell_line | – | – | – | – | narrowMatch |
| isRelatedTo | culture_collection | narrowMatch | narrowMatch | narrowMatch | – | narrowMatch |
| isRelatedTo | isolate | – | narrowMatch | narrowMatch | – | narrowMatch |
| isRelatedTo | specimen_voucher | narrowMatch | narrowMatch | narrowMatch | – | narrowMatch |
| isRelatedTo | tissue_lib | – | narrowMatch | narrowMatch | – | narrowMatch |
| locationOfOrigin | isolation_source | – | closeMatch | broadMatch | – | – |
| maintainer | collected_by | – | – | narrowMatch | – | – |
| maintainer | identified_by | – | – | narrowMatch | – | – |
| sampleProcess | environmental_sample | – | narrowMatch | narrowMatch | – | – |
| sampleType | environmental_sample | – | narrowMatch | narrowMatch | – | narrowMatch |
| scientificName | cultivar | – | – | – | – | narrowMatch |
| scientificName | host_scientific_name | – | – | – | – | narrowMatch |
| scientificName | sub_species | – | narrowMatch | narrowMatch | – | narrowMatch |
| scientificName | variety | – | narrowMatch | narrowMatch | – | narrowMatch |
| submitter | collected_by | – | – | narrowMatch | – | – |
| submitter | identified_by | – | – | narrowMatch | – | – |
| taxonomicRange | cultivar | narrowMatch | narrowMatch | narrowMatch | – | narrowMatch |
| taxonomicRange | ecotype | – | narrowMatch | narrowMatch | – | – |
| taxonomicRange | host_scientific_name | – | narrowMatch | narrowMatch | – | narrowMatch |
| taxonomicRange | lab_host | – | narrowMatch | narrowMatch | – | narrowMatch |
| taxonomicRange | serotype | – | – | narrowMatch | – | – |
| taxonomicRange | serovar | – | – | narrowMatch | – | – |
| taxonomicRange | strain | – | narrowMatch | narrowMatch | – | narrowMatch |
| taxonomicRange | sub_species | narrowMatch | narrowMatch | narrowMatch | – | narrowMatch |
| taxonomicRange | sub_strain | – | narrowMatch | narrowMatch | – | – |
| taxonomicRange | variety | narrowMatch | narrowMatch | narrowMatch | – | narrowMatch |
