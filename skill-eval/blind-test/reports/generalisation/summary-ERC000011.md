# Generalisation summary: BioSample 0.2-DRAFT -> ENA ERC000011

Target: 30 fields (2 mandatory). No reference set exists for this target, so nothing here is scored as right or wrong; the table counts what each run asserted.

| Run | Rows | Positive rows | No-match (source) | No-match (target) | Fields with a positive row | Mandatory fields with a positive row | Source properties mapped | Validator (conformance) errors | Predicates |
|---|---|---|---|---|---|---|---|---|---|
| sonnet | 80 | 21 | 47 | 12 | 18 of 30 | 2 of 2 | 13 | 0 | broadMatch 3, exactMatch 4, narrowMatch 14 |
| codex | 83 | 40 | 42 | 1 | 29 of 30 | 2 of 2 | 18 | 0 | broadMatch 3, closeMatch 1, exactMatch 3, narrowMatch 33 |
| pi-deepseek | 81 | 12 | 51 | 18 | 12 of 30 | 2 of 2 | 9 | 0 | broadMatch 1, exactMatch 4, narrowMatch 7 |

## Pairs across runs

40 distinct pairs in all; 11 asserted by every run with the same predicate; 29 differ (missing in at least one run, or another predicate).

- sonnet vs codex: 21 shared pairs (20 same predicate), 0 only sonnet, 19 only codex.
- sonnet vs pi-deepseek: 12 shared pairs (12 same predicate), 9 only sonnet, 0 only pi-deepseek.
- codex vs pi-deepseek: 12 shared pairs (11 same predicate), 28 only codex, 0 only pi-deepseek.

| Source property | Target field | sonnet | codex | pi-deepseek |
|---|---|---|---|---|
| anatomicalStructure | isolation_source | broadMatch | broadMatch | – |
| anatomicalSystem | isolation_source | broadMatch | broadMatch | – |
| associatedPhenotype | mating_type | – | narrowMatch | – |
| associatedPhenotype | serotype | – | narrowMatch | – |
| associatedPhenotype | serovar | – | narrowMatch | – |
| developmentalStage | dev_stage | exactMatch | narrowMatch | exactMatch |
| hasPart | specimen_voucher | – | narrowMatch | – |
| isPartOf | bio_material | narrowMatch | narrowMatch | – |
| isPartOf | culture_collection | – | narrowMatch | – |
| isPartOf | isolate | – | narrowMatch | – |
| isPartOf | tissue_lib | – | narrowMatch | – |
| isRelatedTo | bio_material | narrowMatch | narrowMatch | – |
| isRelatedTo | culture_collection | narrowMatch | narrowMatch | – |
| isRelatedTo | isolate | – | narrowMatch | – |
| isRelatedTo | specimen_voucher | narrowMatch | narrowMatch | – |
| isRelatedTo | tissue_lib | – | narrowMatch | – |
| locationOfOrigin | isolation_source | – | closeMatch | – |
| sampleProcess | environmental_sample | – | narrowMatch | – |
| sampleType | environmental_sample | – | narrowMatch | – |
| scientificName | sub_species | – | narrowMatch | – |
| scientificName | variety | – | narrowMatch | – |
| taxonomicRange | cultivar | narrowMatch | narrowMatch | – |
| taxonomicRange | ecotype | – | narrowMatch | – |
| taxonomicRange | host_scientific_name | – | narrowMatch | – |
| taxonomicRange | lab_host | – | narrowMatch | – |
| taxonomicRange | strain | – | narrowMatch | – |
| taxonomicRange | sub_species | narrowMatch | narrowMatch | – |
| taxonomicRange | sub_strain | – | narrowMatch | – |
| taxonomicRange | variety | narrowMatch | narrowMatch | – |
