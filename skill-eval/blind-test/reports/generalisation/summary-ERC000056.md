# Generalisation summary: BioSample 0.2-DRAFT -> ENA ERC000056

Target: 273 fields (2 mandatory). No reference set exists for this target, so nothing here is scored as right or wrong; the table counts what each run asserted.

| Run | Rows | Positive rows | No-match (source) | No-match (target) | Fields with a positive row | Mandatory fields with a positive row | Source properties mapped | Validator (conformance) errors | Predicates |
|---|---|---|---|---|---|---|---|---|---|
| sonnet | 311 | 42 | 36 | 233 | 40 of 273 | 2 of 2 | 24 | 0 | broadMatch 1, exactMatch 8, narrowMatch 31, relatedMatch 2 |
| codex | 313 | 106 | 29 | 178 | 95 of 273 | 2 of 2 | 31 | 0 | closeMatch 1, exactMatch 4, narrowMatch 101 |
| codex-astra | 317 | 75 | 31 | 211 | 62 of 273 | 2 of 2 | 29 | 0 | exactMatch 4, narrowMatch 71 |
| pi-deepseek | 312 | 29 | 37 | 246 | 27 of 273 | 2 of 2 | 23 | 0 | closeMatch 4, exactMatch 6, narrowMatch 18, relatedMatch 1 |
| opus-high | 309 | 51 | 30 | 228 | 45 of 273 | 2 of 2 | 30 | 0 | broadMatch 1, exactMatch 7, narrowMatch 41, relatedMatch 2 |

## Pairs across runs

127 distinct pairs in all; 17 asserted by every run with the same predicate; 110 differ (missing in at least one run, or another predicate).

- sonnet vs codex: 35 shared pairs (29 same predicate), 7 only sonnet, 71 only codex.
- sonnet vs codex-astra: 39 shared pairs (33 same predicate), 3 only sonnet, 36 only codex-astra.
- sonnet vs pi-deepseek: 26 shared pairs (21 same predicate), 16 only sonnet, 3 only pi-deepseek.
- sonnet vs opus-high: 36 shared pairs (32 same predicate), 6 only sonnet, 15 only opus-high.
- codex vs codex-astra: 61 shared pairs (61 same predicate), 45 only codex, 14 only codex-astra.
- codex vs pi-deepseek: 27 shared pairs (20 same predicate), 79 only codex, 2 only pi-deepseek.
- codex vs opus-high: 41 shared pairs (36 same predicate), 65 only codex, 10 only opus-high.
- codex-astra vs pi-deepseek: 28 shared pairs (22 same predicate), 47 only codex-astra, 1 only pi-deepseek.
- codex-astra vs opus-high: 44 shared pairs (39 same predicate), 31 only codex-astra, 7 only opus-high.
- pi-deepseek vs opus-high: 28 shared pairs (22 same predicate), 1 only pi-deepseek, 23 only opus-high.

| Source property | Target field | sonnet | codex | codex-astra | pi-deepseek | opus-high |
|---|---|---|---|---|---|---|
| alternateIdentifier | lot_number | – | narrowMatch | – | – | – |
| alternateIdentifier | multiplex_identifiers | – | narrowMatch | – | – | – |
| alternateIdentifier | source_material_identifiers | narrowMatch | – | narrowMatch | narrowMatch | narrowMatch |
| anatomicalStructure | local_environmental_context | – | narrowMatch | narrowMatch | – | narrowMatch |
| anatomicalStructure | plant_reproductive_part | – | narrowMatch | narrowMatch | – | – |
| anatomicalSystem | local_environmental_context | – | narrowMatch | narrowMatch | – | – |
| associatedPhenotype | food_animal_body_condition | – | narrowMatch | narrowMatch | – | – |
| associatedPhenotype | growth_habit | – | narrowMatch | – | – | – |
| associatedPhenotype | host_dry_mass | – | narrowMatch | – | – | – |
| associatedPhenotype | host_height | – | narrowMatch | – | – | – |
| associatedPhenotype | host_length | – | narrowMatch | – | – | – |
| associatedPhenotype | host_total_mass | – | narrowMatch | – | – | – |
| associatedPhenotype | relationship_to_oxygen | – | narrowMatch | – | – | – |
| associatedPhenotype | trophic_level | – | narrowMatch | – | – | – |
| citation | isolation_and_growth_condition | narrowMatch | – | – | – | narrowMatch |
| citation | reference_for_biomaterial | narrowMatch | narrowMatch | narrowMatch | – | narrowMatch |
| citation | relevant_electronic_resources | broadMatch | narrowMatch | narrowMatch | relatedMatch | narrowMatch |
| collectionMethod | food_harvesting_process | – | narrowMatch | – | – | – |
| collectionMethod | sizefraction_lower_threshold | – | narrowMatch | – | – | – |
| collectionMethod | sizefraction_upper_threshold | – | narrowMatch | – | – | – |
| contributor | sequencing_location | – | – | – | – | narrowMatch |
| dateCollected | purchase_date | – | narrowMatch | – | – | – |
| dateCollected | season | relatedMatch | – | narrowMatch | – | – |
| dateCreated | collection_date | – | – | – | – | narrowMatch |
| dateProcessed | culture_isolation_date | – | narrowMatch | narrowMatch | narrowMatch | narrowMatch |
| developmentalStage | food_source_age | narrowMatch | narrowMatch | narrowMatch | – | narrowMatch |
| developmentalStage | host_age | narrowMatch | narrowMatch | narrowMatch | – | narrowMatch |
| environmentalSystem | broadscale_environmental_context | narrowMatch | narrowMatch | narrowMatch | closeMatch | narrowMatch |
| environmentalSystem | collection_site_geographic_feature | – | – | – | – | narrowMatch |
| environmentalSystem | environment_adjacent_to_site | – | narrowMatch | – | – | – |
| environmentalSystem | environmental_medium | – | narrowMatch | narrowMatch | – | narrowMatch |
| environmentalSystem | local_environmental_context | narrowMatch | narrowMatch | narrowMatch | – | narrowMatch |
| environmentalSystem | soil_type | – | narrowMatch | – | – | – |
| experimentalPurpose | experimental_factor | – | narrowMatch | – | – | – |
| experimentalPurpose | purpose_of_sampling | narrowMatch | narrowMatch | narrowMatch | – | – |
| experimentalPurpose | study_design | exactMatch | narrowMatch | narrowMatch | closeMatch | broadMatch |
| experimentalPurpose | study_treatment | – | narrowMatch | – | – | – |
| hasPart | sample_pooling | – | – | – | – | narrowMatch |
| hasPart | source_material_identifiers | – | narrowMatch | – | – | – |
| identifier | lot_number | – | narrowMatch | – | – | – |
| identifier | multiplex_identifiers | – | narrowMatch | – | – | – |
| identifier | source_material_identifiers | narrowMatch | – | narrowMatch | narrowMatch | narrowMatch |
| instrument | library_preparation_kit | – | narrowMatch | – | – | – |
| instrument | nucleic_acid_extraction_kit | – | narrowMatch | – | – | – |
| instrument | sequencing_kit | – | narrowMatch | narrowMatch | – | – |
| isPartOf | bio_material | – | narrowMatch | narrowMatch | – | narrowMatch |
| isPartOf | source_material_identifiers | – | narrowMatch | narrowMatch | – | – |
| isRelatedTo | bio_material | narrowMatch | narrowMatch | narrowMatch | – | – |
| isRelatedTo | host_taxid | – | narrowMatch | – | – | – |
| isRelatedTo | relevant_electronic_resources | – | narrowMatch | narrowMatch | – | narrowMatch |
| isRelatedTo | relevant_standard_operating_procedures | – | – | narrowMatch | – | – |
| isRelatedTo | source_material_identifiers | – | narrowMatch | narrowMatch | – | – |
| itemLocation | food_distribution_point_geographic_location | – | – | narrowMatch | – | – |
| itemLocation | food_distribution_point_geographic_location_city | – | – | narrowMatch | – | – |
| locationCreated | food_product_origin_geographic_location | – | – | narrowMatch | – | – |
| locationCreated | sequencing_location | – | narrowMatch | narrowMatch | – | – |
| locationOfOrigin | altitude | narrowMatch | narrowMatch | narrowMatch | – | – |
| locationOfOrigin | collection_site_geographic_feature | – | narrowMatch | narrowMatch | narrowMatch | – |
| locationOfOrigin | depth | – | narrowMatch | narrowMatch | – | – |
| locationOfOrigin | facility_type | – | narrowMatch | narrowMatch | – | – |
| locationOfOrigin | food_distribution_point_geographic_location | – | narrowMatch | narrowMatch | – | narrowMatch |
| locationOfOrigin | food_distribution_point_geographic_location_city | – | narrowMatch | narrowMatch | – | narrowMatch |
| locationOfOrigin | food_product_origin_geographic_location | – | narrowMatch | narrowMatch | – | narrowMatch |
| locationOfOrigin | relative_location_of_sample | – | narrowMatch | narrowMatch | – | – |
| locationOfOrigin | sampling_floor | – | narrowMatch | – | – | – |
| locationOfOrigin | sampling_room_id_or_name | – | – | narrowMatch | – | – |
| locationOfOrigin | season | – | – | narrowMatch | – | – |
| project | project_name | exactMatch | narrowMatch | narrowMatch | narrowMatch | exactMatch |
| sampleProcess | enrichment_protocol | – | narrowMatch | narrowMatch | – | narrowMatch |
| sampleProcess | food_cleaning_process | – | narrowMatch | – | – | – |
| sampleProcess | food_cooking_process | – | narrowMatch | – | – | – |
| sampleProcess | food_preservation_process | – | narrowMatch | – | – | – |
| sampleProcess | food_treatment_process | – | narrowMatch | – | – | – |
| sampleProcess | isolation_and_growth_condition | – | narrowMatch | – | – | – |
| sampleProcess | nucleic_acid_amplification | narrowMatch | narrowMatch | narrowMatch | – | – |
| sampleProcess | nucleic_acid_extraction | narrowMatch | narrowMatch | narrowMatch | – | narrowMatch |
| sampleProcess | relevant_standard_operating_procedures | – | narrowMatch | – | – | – |
| sampleProcess | sample_pooling | – | narrowMatch | narrowMatch | – | – |
| sampleProcess | single_cell_or_viral_particle_lysis_approach | – | narrowMatch | narrowMatch | – | – |
| sampleProcess | single_cell_or_viral_particle_lysis_kit_protocol | – | narrowMatch | – | – | – |
| sampleQuantity | amount_or_size_of_sample_collected | exactMatch | narrowMatch | narrowMatch | exactMatch | exactMatch |
| sampleQuantity | area_sampled_size | exactMatch | narrowMatch | – | exactMatch | exactMatch |
| sampleQuantity | quantity_purchased | – | narrowMatch | – | – | – |
| sampleQuantity | sample_volume_or_weight_for_dna_extraction | – | narrowMatch | narrowMatch | – | – |
| sampleState | food_product_by_quality | – | closeMatch | – | – | – |
| sampleStorageTemperature | food_stored_by_consumer_storage_temperature | – | narrowMatch | narrowMatch | – | – |
| sampleStorageTemperature | sample_transportation_temperature | – | narrowMatch | – | – | – |
| sampleType | environmental_medium | narrowMatch | – | – | – | – |
| sampleType | food_product_type | narrowMatch | narrowMatch | narrowMatch | – | narrowMatch |
| sampleType | negative_control_type | – | – | narrowMatch | – | – |
| sampleType | positive_control_type | – | – | narrowMatch | – | – |
| sampleType | sample_source_material_category | – | narrowMatch | narrowMatch | closeMatch | relatedMatch |
| scientificName | culture_result_organism | – | – | narrowMatch | – | – |
| scientificName | food_source | narrowMatch | – | narrowMatch | – | narrowMatch |
| scientificName | host_scientific_name | narrowMatch | narrowMatch | narrowMatch | – | narrowMatch |
| scientificName | host_taxid | narrowMatch | – | narrowMatch | – | relatedMatch |
| studyTitle | project_name | relatedMatch | narrowMatch | narrowMatch | closeMatch | narrowMatch |
| subjectOf | relevant_electronic_resources | – | – | – | – | narrowMatch |
| taxonomicRange | culture_result_organism | – | narrowMatch | – | – | – |
| taxonomicRange | culture_target_microbial_analyte | – | narrowMatch | – | – | – |
| taxonomicRange | food_source | – | narrowMatch | – | – | – |
| taxonomicRange | host_scientific_name | – | narrowMatch | – | – | – |
| taxonomicRange | host_specificity_or_range | – | narrowMatch | narrowMatch | – | – |
| taxonomicRange | host_subspecific_genetic_lineage | – | narrowMatch | – | – | – |
| taxonomicRange | host_taxid | – | narrowMatch | narrowMatch | – | – |
| taxonomicRange | microbial_starter | – | narrowMatch | – | – | – |
| taxonomicRange | microbial_starter_ncbi_taxonomy_id | – | narrowMatch | – | – | – |
| taxonomicRange | serovar_or_serotype | – | narrowMatch | – | – | – |
| taxonomicRange | spikein_organism | – | narrowMatch | – | – | – |
| taxonomicRange | subspecific_genetic_lineage | – | narrowMatch | – | – | – |
