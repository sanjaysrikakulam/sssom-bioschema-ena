Row-level comparison of pi-qwen-it2 → pi-qwen-it3, checklist set. Identifiers are rewritten to the reference ids by name; only decision columns are compared (predicate, base_confidence, confidence, disposition, combination). Produced by `diff_runs.py` with the skill's `compare_sets.py`.

# Comparison: version pi-qwen-it2 → pi-qwen-it3

- Old: `pi-qwen-it2` (checklist set, decision columns) (version pi-qwen-it2, 102 rows)
- New: `pi-qwen-it3` (checklist set, decision columns) (version pi-qwen-it3, 92 rows)
- Changed rows: 9 · Added rows: 14 · Removed rows: 24

Rows are matched on (subject_id, object_id).

## Header changes

| Key | Old | New |
|---|---|---|
| mapping_set_version | pi-qwen-it2 | pi-qwen-it3 |

## Predicate counts

| Predicate | pi-qwen-it2 | pi-qwen-it3 |
|---|---|---|
| skos:exactMatch | 5 | 9 |
| skos:closeMatch | 1 | 1 |
| skos:broadMatch | 1 | 0 |
| skos:narrowMatch | 0 | 0 |
| skos:relatedMatch | 10 | 9 |
| no-match rows (sssom:NoTermFound) | 85 | 73 |

## Changed rows

| Row | Field | Old | New |
|---|---|---|---|
| anatomicalStructure → organism part (bioschemastypesdrafts:anatomicalStructure → ERC000053:organism_part) | predicate_id | skos:broadMatch | skos:exactMatch |
| anatomicalStructure → organism part (bioschemastypesdrafts:anatomicalStructure → ERC000053:organism_part) | combination | alone | alternative |
| sex → sex (bioschemastypesdrafts:sex → ERC000053:sex) | base_confidence | 0.90 | 0.80 |
| sex → sex (bioschemastypesdrafts:sex → ERC000053:sex) | confidence | 0.9 | 0.8 |
| sex → sex (bioschemastypesdrafts:sex → ERC000053:sex) | disposition | direct | conditional |
| developmentalStage → lifestage (bioschemastypesdrafts:developmentalStage → ERC000053:lifestage) | base_confidence | 0.80 | 0.55 |
| developmentalStage → lifestage (bioschemastypesdrafts:developmentalStage → ERC000053:lifestage) | confidence | 0.8 | 0.55 |
| dateCollected → original collection date (bioschemastypesdraftshttp:dateCollected → ERC000053:original_collection_date) | predicate_id | skos:relatedMatch | skos:exactMatch |
| dateCollected → original collection date (bioschemastypesdraftshttp:dateCollected → ERC000053:original_collection_date) | base_confidence | 0.70 | 0.55 |
| dateCollected → original collection date (bioschemastypesdraftshttp:dateCollected → ERC000053:original_collection_date) | confidence | 0.525 | 0.413 |
| collectionMethod → sample collection method (bioschemastypesdraftshttp:collectionMethod → ERC000053:sample_collection_method) | base_confidence | 0.85 | 0.80 |
| collectionMethod → sample collection method (bioschemastypesdraftshttp:collectionMethod → ERC000053:sample_collection_method) | confidence | 0.638 | 0.6 |
| collectionMethod → sample collection method (bioschemastypesdraftshttp:collectionMethod → ERC000053:sample_collection_method) | disposition | conditional | direct |
| locationOfOrigin → geographic location (latitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_latitude) | base_confidence | 0.85 | 0.60 |
| locationOfOrigin → geographic location (latitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_latitude) | confidence | 0.638 | 0.45 |
| locationOfOrigin → geographic location (latitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_latitude) | combination | joint | alone |
| locationOfOrigin → geographic location (longitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_longitude) | base_confidence | 0.85 | 0.60 |
| locationOfOrigin → geographic location (longitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_longitude) | confidence | 0.638 | 0.45 |
| locationOfOrigin → geographic location (longitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_longitude) | combination | joint | alone |
| locationOfOrigin → geographic location (region and locality) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_region_and_locality) | predicate_id | skos:relatedMatch | skos:exactMatch |
| locationOfOrigin → geographic location (region and locality) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_region_and_locality) | base_confidence | 0.80 | 0.70 |
| locationOfOrigin → geographic location (region and locality) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_region_and_locality) | confidence | 0.6 | 0.525 |
| environmentalSystem → habitat (bioschemastypesdraftshttp:environmentalSystem → ERC000053:habitat) | base_confidence | 0.85 | 0.80 |
| environmentalSystem → habitat (bioschemastypesdraftshttp:environmentalSystem → ERC000053:habitat) | confidence | 0.638 | 0.6 |
| environmentalSystem → habitat (bioschemastypesdraftshttp:environmentalSystem → ERC000053:habitat) | disposition | conditional | direct |

## Added rows

- scientificName → organism part (bioschemastypesdrafts:scientificName → ERC000053:organism_part): skos:exactMatch; subject_label scientificName; object_label organism part; base_confidence 0.55; confidence 0.55; disposition conditional; combination alone
- locationOfOrigin → Latitude Start (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:latitude_start): skos:relatedMatch; subject_label locationOfOrigin; object_label Latitude Start; base_confidence 0.55; confidence 0.413; disposition conditional; combination joint
- locationOfOrigin → Longitude Start (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:longitude_start): skos:relatedMatch; subject_label locationOfOrigin; object_label Longitude Start; base_confidence 0.55; confidence 0.413; disposition conditional; combination joint
- locationOfOrigin → Latitude End (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:latitude_end): skos:relatedMatch; subject_label locationOfOrigin; object_label Latitude End; base_confidence 0.55; confidence 0.413; disposition conditional; combination joint
- locationOfOrigin → Longitude End (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:longitude_end): skos:relatedMatch; subject_label locationOfOrigin; object_label Longitude End; base_confidence 0.55; confidence 0.413; disposition conditional; combination joint
- itemLocation → original geographic location (bioschemastypesdraftshttp:itemLocation → ERC000053:original_geographic_location): skos:relatedMatch; subject_label itemLocation; object_label original geographic location; base_confidence 0.55; confidence 0.413; disposition conditional; combination alone
- itemLocation → bio_material (bioschemastypesdraftshttp:itemLocation → ERC000053:bio_material): skos:relatedMatch; subject_label itemLocation; object_label bio_material; base_confidence 0.55; confidence 0.413; disposition conditional; combination alone
- studyID → project name (bioschemastypesdraftshttp:studyID → ERC000053:project_name): skos:exactMatch; subject_label studyID; object_label project name; base_confidence 0.55; confidence 0.413; disposition conditional; combination alone
- isPartOf → sample derived from (bioschemastypesdraftshttp:isPartOf → ERC000053:sample_derived_from): skos:relatedMatch; subject_label isPartOf; object_label sample derived from; base_confidence 0.55; confidence 0.413; disposition conditional; combination alone
- sssom:NoTermFound → collected_by (sssom:NoTermFound → ERC000053:collected_by): skos:exactMatch; object_label collected_by; disposition external
- sssom:NoTermFound → original geographic location (latitude) (sssom:NoTermFound → ERC000053:original_geographic_location_latitude): skos:exactMatch; object_label original geographic location (latitude); disposition external
- sssom:NoTermFound → original geographic location (longitude) (sssom:NoTermFound → ERC000053:original_geographic_location_longitude): skos:exactMatch; object_label original geographic location (longitude); disposition external
- sssom:NoTermFound → geographic location (country and/or sea) (sssom:NoTermFound → ERC000053:geographic_location_country_andor_sea): skos:exactMatch; object_label geographic location (country and/or sea); disposition external
- sssom:NoTermFound → collecting institution (sssom:NoTermFound → ERC000053:collecting_institution): skos:exactMatch; object_label collecting institution; disposition external

## Removed rows

- scientificName → sssom:NoTermFound (bioschemastypesdrafts:scientificName → sssom:NoTermFound): skos:exactMatch; subject_label scientificName; disposition no-match
- collector → collected_by (bioschemastypesdraftshttp:collector → ERC000053:collected_by): skos:exactMatch; subject_label collector; object_label collected_by; base_confidence 0.85; confidence 0.638; disposition conditional; combination alone
- collector → collecting institution (bioschemastypesdraftshttp:collector → ERC000053:collecting_institution): skos:relatedMatch; subject_label collector; object_label collecting institution; base_confidence 0.70; confidence 0.525; disposition conditional; combination alone
- locationOfOrigin → original geographic location (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location): skos:relatedMatch; subject_label locationOfOrigin; object_label original geographic location; base_confidence 0.70; confidence 0.525; disposition conditional; combination alone
- locationOfOrigin → original geographic location (latitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location_latitude): skos:relatedMatch; subject_label locationOfOrigin; object_label original geographic location (latitude); base_confidence 0.65; confidence 0.488; disposition conditional; combination joint
- locationOfOrigin → original geographic location (longitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location_longitude): skos:relatedMatch; subject_label locationOfOrigin; object_label original geographic location (longitude); base_confidence 0.65; confidence 0.488; disposition conditional; combination joint
- locationOfOrigin → geographic location (country and/or sea) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_country_andor_sea): skos:relatedMatch; subject_label locationOfOrigin; object_label geographic location (country and/or sea); base_confidence 0.75; confidence 0.563; disposition lookup; combination alone
- itemLocation → sssom:NoTermFound (bioschemastypesdraftshttp:itemLocation → sssom:NoTermFound): skos:exactMatch; subject_label itemLocation; disposition no-match
- project → project name (bioschemastypesdraftshttp:project → ERC000053:project_name): skos:relatedMatch; subject_label project; object_label project name; base_confidence 0.75; confidence 0.563; disposition conditional; combination alone
- studyID → sssom:NoTermFound (bioschemastypesdraftshttp:studyID → sssom:NoTermFound): skos:exactMatch; subject_label studyID; disposition no-match
- isPartOf → sssom:NoTermFound (bioschemastypesdraftshttp:isPartOf → sssom:NoTermFound): skos:exactMatch; subject_label isPartOf; disposition no-match
- sssom:NoTermFound → Latitude Start (sssom:NoTermFound → ERC000053:latitude_start): skos:exactMatch; object_label Latitude Start; disposition external
- sssom:NoTermFound → Longitude Start (sssom:NoTermFound → ERC000053:longitude_start): skos:exactMatch; object_label Longitude Start; disposition external
- sssom:NoTermFound → Latitude End (sssom:NoTermFound → ERC000053:latitude_end): skos:exactMatch; object_label Latitude End; disposition external
- sssom:NoTermFound → Longitude End (sssom:NoTermFound → ERC000053:longitude_end): skos:exactMatch; object_label Longitude End; disposition external
- sssom:NoTermFound → sample derived from (sssom:NoTermFound → ERC000053:sample_derived_from): skos:exactMatch; object_label sample derived from; disposition external
- sssom:NoTermFound → bio_material (sssom:NoTermFound → ERC000053:bio_material): skos:exactMatch; object_label bio_material; disposition external
- anatomicalStructure → sssom:NoTermFound (bioschemastypesdrafts:anatomicalStructure → sssom:NoTermFound): skos:exactMatch; subject_label anatomicalStructure; disposition no-match
- sex → sssom:NoTermFound (bioschemastypesdrafts:sex → sssom:NoTermFound): skos:exactMatch; subject_label sex; disposition no-match
- developmentalStage → sssom:NoTermFound (bioschemastypesdrafts:developmentalStage → sssom:NoTermFound): skos:exactMatch; subject_label developmentalStage; disposition no-match
- dateCollected → sssom:NoTermFound (bioschemastypesdraftshttp:dateCollected → sssom:NoTermFound): skos:exactMatch; subject_label dateCollected; disposition no-match
- collectionMethod → sssom:NoTermFound (bioschemastypesdraftshttp:collectionMethod → sssom:NoTermFound): skos:exactMatch; subject_label collectionMethod; disposition no-match
- locationOfOrigin → sssom:NoTermFound (bioschemastypesdraftshttp:locationOfOrigin → sssom:NoTermFound): skos:exactMatch; subject_label locationOfOrigin; disposition no-match
- environmentalSystem → sssom:NoTermFound (bioschemastypesdraftshttp:environmentalSystem → sssom:NoTermFound): skos:exactMatch; subject_label environmentalSystem; disposition no-match
