Row-level comparison of reference-1.4.2 → codex-it3, checklist set. Identifiers are rewritten to the reference ids by name; only decision columns are compared (predicate, base_confidence, confidence, disposition, combination). Produced by `diff_runs.py` with the skill's `compare_sets.py`.

# Comparison: version reference-1.4.2 → codex-it3

- Old: `reference-1.4.2` (checklist set, decision columns) (version reference-1.4.2, 92 rows)
- New: `codex-it3` (checklist set, decision columns) (version codex-it3, 91 rows)
- Changed rows: 21 · Added rows: 13 · Removed rows: 14

Rows are matched on (subject_id, object_id).

## Header changes

| Key | Old | New |
|---|---|---|
| mapping_set_version | reference-1.4.2 | codex-it3 |

## Predicate counts

| Predicate | reference-1.4.2 | codex-it3 |
|---|---|---|
| skos:exactMatch | 5 | 5 |
| skos:closeMatch | 1 | 1 |
| skos:broadMatch | 1 | 1 |
| skos:narrowMatch | 0 | 1 |
| skos:relatedMatch | 28 | 13 |
| no-match rows (sssom:NoTermFound) | 57 | 70 |

## Changed rows

| Row | Field | Old | New |
|---|---|---|---|
| anatomicalStructure → organism part (bioschemastypesdrafts:anatomicalStructure → ERC000053:organism_part) | combination | alternative | alone |
| sex → sex (bioschemastypesdrafts:sex → ERC000053:sex) | base_confidence | 0.85 | 0.88 |
| sex → sex (bioschemastypesdrafts:sex → ERC000053:sex) | confidence | 0.85 | 0.88 |
| developmentalStage → lifestage (bioschemastypesdrafts:developmentalStage → ERC000053:lifestage) | base_confidence | 0.8 | 0.84 |
| developmentalStage → lifestage (bioschemastypesdrafts:developmentalStage → ERC000053:lifestage) | confidence | 0.8 | 0.84 |
| alternateIdentifier → tolid (bioschemastypesdraftshttp:alternateIdentifier → ERC000053:tolid) | base_confidence | 0.5 | 0.78 |
| alternateIdentifier → tolid (bioschemastypesdraftshttp:alternateIdentifier → ERC000053:tolid) | confidence | 0.375 | 0.585 |
| dateCollected → collection date (bioschemastypesdraftshttp:dateCollected → ERC000053:collection_date) | base_confidence | 0.8 | 0.88 |
| dateCollected → collection date (bioschemastypesdraftshttp:dateCollected → ERC000053:collection_date) | confidence | 0.6 | 0.66 |
| dateCollected → original collection date (bioschemastypesdraftshttp:dateCollected → ERC000053:original_collection_date) | base_confidence | 0.6 | 0.73 |
| dateCollected → original collection date (bioschemastypesdraftshttp:dateCollected → ERC000053:original_collection_date) | confidence | 0.45 | 0.548 |
| collector → collected_by (bioschemastypesdraftshttp:collector → ERC000053:collected_by) | base_confidence | 0.85 | 0.87 |
| collector → collected_by (bioschemastypesdraftshttp:collector → ERC000053:collected_by) | confidence | 0.638 | 0.653 |
| collector → collecting institution (bioschemastypesdraftshttp:collector → ERC000053:collecting_institution) | base_confidence | 0.7 | 0.83 |
| collector → collecting institution (bioschemastypesdraftshttp:collector → ERC000053:collecting_institution) | confidence | 0.525 | 0.623 |
| collectionMethod → sample collection method (bioschemastypesdraftshttp:collectionMethod → ERC000053:sample_collection_method) | base_confidence | 0.8 | 0.86 |
| collectionMethod → sample collection method (bioschemastypesdraftshttp:collectionMethod → ERC000053:sample_collection_method) | confidence | 0.6 | 0.645 |
| locationOfOrigin → geographic location (latitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_latitude) | base_confidence | 0.8 | 0.86 |
| locationOfOrigin → geographic location (latitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_latitude) | confidence | 0.6 | 0.645 |
| locationOfOrigin → geographic location (longitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_longitude) | base_confidence | 0.8 | 0.86 |
| locationOfOrigin → geographic location (longitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_longitude) | confidence | 0.6 | 0.645 |
| locationOfOrigin → geographic location (region and locality) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_region_and_locality) | base_confidence | 0.7 | 0.80 |
| locationOfOrigin → geographic location (region and locality) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_region_and_locality) | confidence | 0.525 | 0.6 |
| locationOfOrigin → elevation (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:elevation) | base_confidence | 0.7 | 0.76 |
| locationOfOrigin → elevation (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:elevation) | confidence | 0.525 | 0.57 |
| locationOfOrigin → original geographic location (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location) | base_confidence | 0.6 | 0.82 |
| locationOfOrigin → original geographic location (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location) | confidence | 0.45 | 0.615 |
| locationOfOrigin → original geographic location (latitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location_latitude) | base_confidence | 0.6 | 0.85 |
| locationOfOrigin → original geographic location (latitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location_latitude) | confidence | 0.45 | 0.638 |
| locationOfOrigin → original geographic location (longitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location_longitude) | base_confidence | 0.6 | 0.85 |
| locationOfOrigin → original geographic location (longitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location_longitude) | confidence | 0.45 | 0.638 |
| locationOfOrigin → geographic location (country and/or sea) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_country_andor_sea) | base_confidence | 0.75 | 0.83 |
| locationOfOrigin → geographic location (country and/or sea) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_country_andor_sea) | confidence | 0.563 | 0.623 |
| environmentalSystem → habitat (bioschemastypesdraftshttp:environmentalSystem → ERC000053:habitat) | base_confidence | 0.85 | 0.86 |
| environmentalSystem → habitat (bioschemastypesdraftshttp:environmentalSystem → ERC000053:habitat) | confidence | 0.638 | 0.645 |
| project → project name (bioschemastypesdraftshttp:project → ERC000053:project_name) | predicate_id | skos:relatedMatch | skos:narrowMatch |
| project → project name (bioschemastypesdraftshttp:project → ERC000053:project_name) | base_confidence | 0.8 | 0.86 |
| project → project name (bioschemastypesdraftshttp:project → ERC000053:project_name) | confidence | 0.6 | 0.645 |
| project → project name (bioschemastypesdraftshttp:project → ERC000053:project_name) | combination | alternative | alone |
| identifier → tolid (schema:identifier → ERC000053:tolid) | base_confidence | 0.5 | 0.81 |
| identifier → tolid (schema:identifier → ERC000053:tolid) | confidence | 0.375 | 0.608 |
| sameAs → sample same as (schema:sameAs → ERC000053:sample_same_as) | base_confidence | 0.6 | 0.84 |
| sameAs → sample same as (schema:sameAs → ERC000053:sample_same_as) | confidence | 0.45 | 0.63 |
| sameAs → sample same as (schema:sameAs → ERC000053:sample_same_as) | combination | alternative | alone |

## Added rows

- anatomicalSystem → sssom:NoTermFound (bioschemastypesdrafts:anatomicalSystem → sssom:NoTermFound): skos:exactMatch; subject_label anatomicalSystem; disposition no-match
- cellType → sssom:NoTermFound (bioschemastypesdrafts:cellType → sssom:NoTermFound): skos:exactMatch; subject_label cellType; disposition no-match
- sampleType → sssom:NoTermFound (bioschemastypesdraftshttp:sampleType → sssom:NoTermFound): skos:exactMatch; subject_label sampleType; disposition no-match
- studyTitle → sssom:NoTermFound (bioschemastypesdraftshttp:studyTitle → sssom:NoTermFound): skos:exactMatch; subject_label studyTitle; disposition no-match
- studyID → sssom:NoTermFound (bioschemastypesdraftshttp:studyID → sssom:NoTermFound): skos:exactMatch; subject_label studyID; disposition no-match
- isRelatedTo → sssom:NoTermFound (bioschemastypesdraftshttp:isRelatedTo → sssom:NoTermFound): skos:exactMatch; subject_label isRelatedTo; disposition no-match
- hasPart → sssom:NoTermFound (bioschemastypesdraftshttp:hasPart → sssom:NoTermFound): skos:exactMatch; subject_label hasPart; disposition no-match
- isPartOf → sssom:NoTermFound (bioschemastypesdraftshttp:isPartOf → sssom:NoTermFound): skos:exactMatch; subject_label isPartOf; disposition no-match
- sssom:NoTermFound → relationship (sssom:NoTermFound → ERC000053:relationship): skos:exactMatch; object_label relationship; disposition external
- sssom:NoTermFound → sample derived from (sssom:NoTermFound → ERC000053:sample_derived_from): skos:exactMatch; object_label sample derived from; disposition external
- sssom:NoTermFound → specimen_id (sssom:NoTermFound → ERC000053:specimen_id): skos:exactMatch; object_label specimen_id; disposition external
- sssom:NoTermFound → GAL_sample_id (sssom:NoTermFound → ERC000053:gal_sample_id): skos:exactMatch; object_label GAL_sample_id; disposition external
- sssom:NoTermFound → culture_or_strain_id (sssom:NoTermFound → ERC000053:culture_or_strain_id): skos:exactMatch; object_label culture_or_strain_id; disposition external

## Removed rows

- anatomicalSystem → organism part (bioschemastypesdrafts:anatomicalSystem → ERC000053:organism_part): skos:relatedMatch; subject_label anatomicalSystem; object_label organism part; base_confidence 0.6; confidence 0.6; disposition conditional; combination alternative
- cellType → culture_or_strain_id (bioschemastypesdrafts:cellType → ERC000053:culture_or_strain_id): skos:relatedMatch; subject_label cellType; object_label culture_or_strain_id; base_confidence 0.55; confidence 0.55; disposition conditional; combination alone
- alternateIdentifier → sample same as (bioschemastypesdraftshttp:alternateIdentifier → ERC000053:sample_same_as): skos:relatedMatch; subject_label alternateIdentifier; object_label sample same as; base_confidence 0.55; confidence 0.413; disposition conditional; combination alternative
- alternateIdentifier → specimen_id (bioschemastypesdraftshttp:alternateIdentifier → ERC000053:specimen_id): skos:relatedMatch; subject_label alternateIdentifier; object_label specimen_id; base_confidence 0.5; confidence 0.375; disposition conditional; combination alternative
- alternateIdentifier → GAL_sample_id (bioschemastypesdraftshttp:alternateIdentifier → ERC000053:gal_sample_id): skos:relatedMatch; subject_label alternateIdentifier; object_label GAL_sample_id; base_confidence 0.5; confidence 0.375; disposition conditional; combination alternative
- sampleType → organism part (bioschemastypesdraftshttp:sampleType → ERC000053:organism_part): skos:relatedMatch; subject_label sampleType; object_label organism part; base_confidence 0.55; confidence 0.413; disposition conditional; combination alternative
- studyTitle → project name (bioschemastypesdraftshttp:studyTitle → ERC000053:project_name): skos:relatedMatch; subject_label studyTitle; object_label project name; base_confidence 0.6; confidence 0.45; disposition conditional; combination alternative
- studyID → project name (bioschemastypesdraftshttp:studyID → ERC000053:project_name): skos:relatedMatch; subject_label studyID; object_label project name; base_confidence 0.6; confidence 0.45; disposition lookup; combination alternative
- isRelatedTo → relationship (bioschemastypesdraftshttp:isRelatedTo → ERC000053:relationship): skos:relatedMatch; subject_label isRelatedTo; object_label relationship; base_confidence 0.6; confidence 0.45; disposition conditional; combination alternative
- hasPart → relationship (bioschemastypesdraftshttp:hasPart → ERC000053:relationship): skos:relatedMatch; subject_label hasPart; object_label relationship; base_confidence 0.55; confidence 0.413; disposition conditional; combination alternative
- isPartOf → relationship (bioschemastypesdraftshttp:isPartOf → ERC000053:relationship): skos:relatedMatch; subject_label isPartOf; object_label relationship; base_confidence 0.55; confidence 0.413; disposition conditional; combination alternative
- isPartOf → sample derived from (bioschemastypesdraftshttp:isPartOf → ERC000053:sample_derived_from): skos:relatedMatch; subject_label isPartOf; object_label sample derived from; base_confidence 0.55; confidence 0.413; disposition conditional; combination alone
- identifier → specimen_id (schema:identifier → ERC000053:specimen_id): skos:relatedMatch; subject_label identifier; object_label specimen_id; base_confidence 0.5; confidence 0.375; disposition conditional; combination alternative
- identifier → GAL_sample_id (schema:identifier → ERC000053:gal_sample_id): skos:relatedMatch; subject_label identifier; object_label GAL_sample_id; base_confidence 0.5; confidence 0.375; disposition conditional; combination alternative
