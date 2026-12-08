Row-level comparison of pi-deepseek-it2 → pi-deepseek-it3, checklist set. Identifiers are rewritten to the reference ids by name; only decision columns are compared (predicate, base_confidence, confidence, disposition, combination). Produced by `diff_runs.py` with the skill's `compare_sets.py`.

# Comparison: version pi-deepseek-it2 → pi-deepseek-it3

- Old: `pi-deepseek-it2` (checklist set, decision columns) (version pi-deepseek-it2, 92 rows)
- New: `pi-deepseek-it3` (checklist set, decision columns) (version pi-deepseek-it3, 90 rows)
- Changed rows: 14 · Added rows: 7 · Removed rows: 9

Rows are matched on (subject_id, object_id).

## Header changes

| Key | Old | New |
|---|---|---|
| mapping_set_version | pi-deepseek-it2 | pi-deepseek-it3 |

## Predicate counts

| Predicate | pi-deepseek-it2 | pi-deepseek-it3 |
|---|---|---|
| skos:exactMatch | 5 | 7 |
| skos:closeMatch | 1 | 1 |
| skos:broadMatch | 1 | 0 |
| skos:narrowMatch | 0 | 0 |
| skos:relatedMatch | 12 | 10 |
| no-match rows (sssom:NoTermFound) | 73 | 72 |

## Changed rows

| Row | Field | Old | New |
|---|---|---|---|
| anatomicalStructure → organism part (bioschemastypesdrafts:anatomicalStructure → ERC000053:organism_part) | predicate_id | skos:broadMatch | skos:exactMatch |
| anatomicalStructure → organism part (bioschemastypesdrafts:anatomicalStructure → ERC000053:organism_part) | base_confidence | 0.8 | 0.88 |
| anatomicalStructure → organism part (bioschemastypesdrafts:anatomicalStructure → ERC000053:organism_part) | confidence | 0.8 | 0.88 |
| anatomicalStructure → organism part (bioschemastypesdrafts:anatomicalStructure → ERC000053:organism_part) | disposition | direct | conditional |
| sex → sex (bioschemastypesdrafts:sex → ERC000053:sex) | disposition | direct | conditional |
| developmentalStage → lifestage (bioschemastypesdrafts:developmentalStage → ERC000053:lifestage) | base_confidence | 0.7 | 0.72 |
| developmentalStage → lifestage (bioschemastypesdrafts:developmentalStage → ERC000053:lifestage) | confidence | 0.7 | 0.72 |
| collector → collected_by (bioschemastypesdraftshttp:collector → ERC000053:collected_by) | base_confidence | 0.85 | 0.88 |
| collector → collected_by (bioschemastypesdraftshttp:collector → ERC000053:collected_by) | confidence | 0.638 | 0.66 |
| collector → collected_by (bioschemastypesdraftshttp:collector → ERC000053:collected_by) | disposition | direct | conditional |
| collector → collecting institution (bioschemastypesdraftshttp:collector → ERC000053:collecting_institution) | base_confidence | 0.6 | 0.60 |
| collectionMethod → sample collection method (bioschemastypesdraftshttp:collectionMethod → ERC000053:sample_collection_method) | base_confidence | 0.85 | 0.86 |
| collectionMethod → sample collection method (bioschemastypesdraftshttp:collectionMethod → ERC000053:sample_collection_method) | confidence | 0.638 | 0.645 |
| collectionMethod → sample collection method (bioschemastypesdraftshttp:collectionMethod → ERC000053:sample_collection_method) | disposition | conditional | direct |
| locationOfOrigin → geographic location (latitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_latitude) | base_confidence | 0.7 | 0.70 |
| locationOfOrigin → geographic location (longitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_longitude) | base_confidence | 0.7 | 0.70 |
| locationOfOrigin → geographic location (region and locality) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_region_and_locality) | base_confidence | 0.65 | 0.60 |
| locationOfOrigin → geographic location (region and locality) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_region_and_locality) | confidence | 0.488 | 0.45 |
| locationOfOrigin → geographic location (country and/or sea) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_country_andor_sea) | base_confidence | 0.7 | 0.62 |
| locationOfOrigin → geographic location (country and/or sea) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_country_andor_sea) | confidence | 0.525 | 0.465 |
| environmentalSystem → habitat (bioschemastypesdraftshttp:environmentalSystem → ERC000053:habitat) | base_confidence | 0.85 | 0.86 |
| environmentalSystem → habitat (bioschemastypesdraftshttp:environmentalSystem → ERC000053:habitat) | confidence | 0.638 | 0.645 |
| project → project name (bioschemastypesdraftshttp:project → ERC000053:project_name) | predicate_id | skos:relatedMatch | skos:exactMatch |
| project → project name (bioschemastypesdraftshttp:project → ERC000053:project_name) | base_confidence | 0.65 | 0.85 |
| project → project name (bioschemastypesdraftshttp:project → ERC000053:project_name) | confidence | 0.488 | 0.638 |
| project → project name (bioschemastypesdraftshttp:project → ERC000053:project_name) | combination | alternative | alone |
| studyTitle → project name (bioschemastypesdraftshttp:studyTitle → ERC000053:project_name) | base_confidence | 0.6 | 0.55 |
| studyTitle → project name (bioschemastypesdraftshttp:studyTitle → ERC000053:project_name) | confidence | 0.45 | 0.413 |
| sameAs → sample same as (schema:sameAs → ERC000053:sample_same_as) | base_confidence | 0.7 | 0.65 |
| sameAs → sample same as (schema:sameAs → ERC000053:sample_same_as) | confidence | 0.525 | 0.488 |

## Added rows

- alternateIdentifier → specimen_id (bioschemastypesdraftshttp:alternateIdentifier → ERC000053:specimen_id): skos:relatedMatch; subject_label alternateIdentifier; object_label specimen_id; base_confidence 0.55; confidence 0.413; disposition conditional; combination alternative
- isRelatedTo → relationship (bioschemastypesdraftshttp:isRelatedTo → ERC000053:relationship): skos:relatedMatch; subject_label isRelatedTo; object_label relationship; base_confidence 0.58; confidence 0.435; disposition conditional; combination alone
- identifier → specimen_id (schema:identifier → ERC000053:specimen_id): skos:relatedMatch; subject_label identifier; object_label specimen_id; base_confidence 0.60; confidence 0.45; disposition conditional; combination alone
- sssom:NoTermFound → elevation (sssom:NoTermFound → ERC000053:elevation): skos:exactMatch; object_label elevation; disposition external
- sssom:NoTermFound → original geographic location (sssom:NoTermFound → ERC000053:original_geographic_location): skos:exactMatch; object_label original geographic location; disposition external
- sssom:NoTermFound → original geographic location (latitude) (sssom:NoTermFound → ERC000053:original_geographic_location_latitude): skos:exactMatch; object_label original geographic location (latitude); disposition external
- sssom:NoTermFound → original geographic location (longitude) (sssom:NoTermFound → ERC000053:original_geographic_location_longitude): skos:exactMatch; object_label original geographic location (longitude); disposition external

## Removed rows

- alternateIdentifier → sssom:NoTermFound (bioschemastypesdraftshttp:alternateIdentifier → sssom:NoTermFound): skos:exactMatch; subject_label alternateIdentifier; disposition no-match
- locationOfOrigin → elevation (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:elevation): skos:relatedMatch; subject_label locationOfOrigin; object_label elevation; base_confidence 0.6; confidence 0.45; disposition conditional; combination alone
- locationOfOrigin → original geographic location (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location): skos:relatedMatch; subject_label locationOfOrigin; object_label original geographic location; base_confidence 0.65; confidence 0.488; disposition conditional; combination alone
- locationOfOrigin → original geographic location (latitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location_latitude): skos:relatedMatch; subject_label locationOfOrigin; object_label original geographic location (latitude); base_confidence 0.7; confidence 0.525; disposition conditional; combination joint
- locationOfOrigin → original geographic location (longitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location_longitude): skos:relatedMatch; subject_label locationOfOrigin; object_label original geographic location (longitude); base_confidence 0.7; confidence 0.525; disposition conditional; combination joint
- isRelatedTo → sssom:NoTermFound (bioschemastypesdraftshttp:isRelatedTo → sssom:NoTermFound): skos:exactMatch; subject_label isRelatedTo; disposition no-match
- identifier → sssom:NoTermFound (schema:identifier → sssom:NoTermFound): skos:exactMatch; subject_label identifier; disposition no-match
- sssom:NoTermFound → relationship (sssom:NoTermFound → ERC000053:relationship): skos:exactMatch; object_label relationship; disposition external
- sssom:NoTermFound → specimen_id (sssom:NoTermFound → ERC000053:specimen_id): skos:exactMatch; object_label specimen_id; disposition external
