Row-level comparison of reference-1.4.2 → pi-qwen-it3, checklist set. Identifiers are rewritten to the reference ids by name; only decision columns are compared (predicate, base_confidence, confidence, disposition, combination). Produced by `diff_runs.py` with the skill's `compare_sets.py`.

# Comparison: version reference-1.4.2 → pi-qwen-it3

- Old: `reference-1.4.2` (checklist set, decision columns) (version reference-1.4.2, 92 rows)
- New: `pi-qwen-it3` (checklist set, decision columns) (version pi-qwen-it3, 92 rows)
- Changed rows: 11 · Added rows: 30 · Removed rows: 30

Rows are matched on (subject_id, object_id).

## Header changes

| Key | Old | New |
|---|---|---|
| mapping_set_version | reference-1.4.2 | pi-qwen-it3 |

## Predicate counts

| Predicate | reference-1.4.2 | pi-qwen-it3 |
|---|---|---|
| skos:exactMatch | 5 | 9 |
| skos:closeMatch | 1 | 1 |
| skos:broadMatch | 1 | 0 |
| skos:narrowMatch | 0 | 0 |
| skos:relatedMatch | 28 | 9 |
| no-match rows (sssom:NoTermFound) | 57 | 73 |

## Changed rows

| Row | Field | Old | New |
|---|---|---|---|
| anatomicalStructure → organism part (bioschemastypesdrafts:anatomicalStructure → ERC000053:organism_part) | predicate_id | skos:broadMatch | skos:exactMatch |
| sex → sex (bioschemastypesdrafts:sex → ERC000053:sex) | base_confidence | 0.85 | 0.80 |
| sex → sex (bioschemastypesdrafts:sex → ERC000053:sex) | confidence | 0.85 | 0.8 |
| developmentalStage → lifestage (bioschemastypesdrafts:developmentalStage → ERC000053:lifestage) | base_confidence | 0.8 | 0.55 |
| developmentalStage → lifestage (bioschemastypesdrafts:developmentalStage → ERC000053:lifestage) | confidence | 0.8 | 0.55 |
| developmentalStage → lifestage (bioschemastypesdrafts:developmentalStage → ERC000053:lifestage) | disposition | conditional | lookup |
| dateCollected → collection date (bioschemastypesdraftshttp:dateCollected → ERC000053:collection_date) | base_confidence | 0.8 | 0.85 |
| dateCollected → collection date (bioschemastypesdraftshttp:dateCollected → ERC000053:collection_date) | confidence | 0.6 | 0.638 |
| dateCollected → original collection date (bioschemastypesdraftshttp:dateCollected → ERC000053:original_collection_date) | predicate_id | skos:relatedMatch | skos:exactMatch |
| dateCollected → original collection date (bioschemastypesdraftshttp:dateCollected → ERC000053:original_collection_date) | base_confidence | 0.6 | 0.55 |
| dateCollected → original collection date (bioschemastypesdraftshttp:dateCollected → ERC000053:original_collection_date) | confidence | 0.45 | 0.413 |
| collectionMethod → sample collection method (bioschemastypesdraftshttp:collectionMethod → ERC000053:sample_collection_method) | base_confidence | 0.8 | 0.80 |
| collectionMethod → sample collection method (bioschemastypesdraftshttp:collectionMethod → ERC000053:sample_collection_method) | disposition | conditional | direct |
| locationOfOrigin → geographic location (latitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_latitude) | base_confidence | 0.8 | 0.60 |
| locationOfOrigin → geographic location (latitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_latitude) | confidence | 0.6 | 0.45 |
| locationOfOrigin → geographic location (latitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_latitude) | combination | joint | alone |
| locationOfOrigin → geographic location (longitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_longitude) | base_confidence | 0.8 | 0.60 |
| locationOfOrigin → geographic location (longitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_longitude) | confidence | 0.6 | 0.45 |
| locationOfOrigin → geographic location (longitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_longitude) | combination | joint | alone |
| locationOfOrigin → geographic location (region and locality) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_region_and_locality) | predicate_id | skos:relatedMatch | skos:exactMatch |
| locationOfOrigin → geographic location (region and locality) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_region_and_locality) | base_confidence | 0.7 | 0.70 |
| environmentalSystem → habitat (bioschemastypesdraftshttp:environmentalSystem → ERC000053:habitat) | base_confidence | 0.85 | 0.80 |
| environmentalSystem → habitat (bioschemastypesdraftshttp:environmentalSystem → ERC000053:habitat) | confidence | 0.638 | 0.6 |
| environmentalSystem → habitat (bioschemastypesdraftshttp:environmentalSystem → ERC000053:habitat) | disposition | conditional | direct |
| studyID → project name (bioschemastypesdraftshttp:studyID → ERC000053:project_name) | predicate_id | skos:relatedMatch | skos:exactMatch |
| studyID → project name (bioschemastypesdraftshttp:studyID → ERC000053:project_name) | base_confidence | 0.6 | 0.55 |
| studyID → project name (bioschemastypesdraftshttp:studyID → ERC000053:project_name) | confidence | 0.45 | 0.413 |
| studyID → project name (bioschemastypesdraftshttp:studyID → ERC000053:project_name) | disposition | lookup | conditional |
| studyID → project name (bioschemastypesdraftshttp:studyID → ERC000053:project_name) | combination | alternative | alone |

## Added rows

- scientificName → organism part (bioschemastypesdrafts:scientificName → ERC000053:organism_part): skos:exactMatch; subject_label scientificName; object_label organism part; base_confidence 0.55; confidence 0.55; disposition conditional; combination alone
- anatomicalSystem → sssom:NoTermFound (bioschemastypesdrafts:anatomicalSystem → sssom:NoTermFound): skos:exactMatch; subject_label anatomicalSystem; disposition no-match
- cellType → sssom:NoTermFound (bioschemastypesdrafts:cellType → sssom:NoTermFound): skos:exactMatch; subject_label cellType; disposition no-match
- alternateIdentifier → sssom:NoTermFound (bioschemastypesdraftshttp:alternateIdentifier → sssom:NoTermFound): skos:exactMatch; subject_label alternateIdentifier; disposition no-match
- collector → sssom:NoTermFound (bioschemastypesdraftshttp:collector → sssom:NoTermFound): skos:exactMatch; subject_label collector; disposition no-match
- locationOfOrigin → Latitude Start (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:latitude_start): skos:relatedMatch; subject_label locationOfOrigin; object_label Latitude Start; base_confidence 0.55; confidence 0.413; disposition conditional; combination joint
- locationOfOrigin → Longitude Start (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:longitude_start): skos:relatedMatch; subject_label locationOfOrigin; object_label Longitude Start; base_confidence 0.55; confidence 0.413; disposition conditional; combination joint
- locationOfOrigin → Latitude End (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:latitude_end): skos:relatedMatch; subject_label locationOfOrigin; object_label Latitude End; base_confidence 0.55; confidence 0.413; disposition conditional; combination joint
- locationOfOrigin → Longitude End (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:longitude_end): skos:relatedMatch; subject_label locationOfOrigin; object_label Longitude End; base_confidence 0.55; confidence 0.413; disposition conditional; combination joint
- itemLocation → original geographic location (bioschemastypesdraftshttp:itemLocation → ERC000053:original_geographic_location): skos:relatedMatch; subject_label itemLocation; object_label original geographic location; base_confidence 0.55; confidence 0.413; disposition conditional; combination alone
- itemLocation → bio_material (bioschemastypesdraftshttp:itemLocation → ERC000053:bio_material): skos:relatedMatch; subject_label itemLocation; object_label bio_material; base_confidence 0.55; confidence 0.413; disposition conditional; combination alone
- sampleType → sssom:NoTermFound (bioschemastypesdraftshttp:sampleType → sssom:NoTermFound): skos:exactMatch; subject_label sampleType; disposition no-match
- project → sssom:NoTermFound (bioschemastypesdraftshttp:project → sssom:NoTermFound): skos:exactMatch; subject_label project; disposition no-match
- studyTitle → sssom:NoTermFound (bioschemastypesdraftshttp:studyTitle → sssom:NoTermFound): skos:exactMatch; subject_label studyTitle; disposition no-match
- isRelatedTo → sssom:NoTermFound (bioschemastypesdraftshttp:isRelatedTo → sssom:NoTermFound): skos:exactMatch; subject_label isRelatedTo; disposition no-match
- hasPart → sssom:NoTermFound (bioschemastypesdraftshttp:hasPart → sssom:NoTermFound): skos:exactMatch; subject_label hasPart; disposition no-match
- identifier → sssom:NoTermFound (schema:identifier → sssom:NoTermFound): skos:exactMatch; subject_label identifier; disposition no-match
- sameAs → sssom:NoTermFound (schema:sameAs → sssom:NoTermFound): skos:exactMatch; subject_label sameAs; disposition no-match
- sssom:NoTermFound → relationship (sssom:NoTermFound → ERC000053:relationship): skos:exactMatch; object_label relationship; disposition external
- sssom:NoTermFound → sample same as (sssom:NoTermFound → ERC000053:sample_same_as): skos:exactMatch; object_label sample same as; disposition external
- sssom:NoTermFound → tolid (sssom:NoTermFound → ERC000053:tolid): skos:exactMatch; object_label tolid; disposition external
- sssom:NoTermFound → collected_by (sssom:NoTermFound → ERC000053:collected_by): skos:exactMatch; object_label collected_by; disposition external
- sssom:NoTermFound → elevation (sssom:NoTermFound → ERC000053:elevation): skos:exactMatch; object_label elevation; disposition external
- sssom:NoTermFound → original geographic location (latitude) (sssom:NoTermFound → ERC000053:original_geographic_location_latitude): skos:exactMatch; object_label original geographic location (latitude); disposition external
- sssom:NoTermFound → original geographic location (longitude) (sssom:NoTermFound → ERC000053:original_geographic_location_longitude): skos:exactMatch; object_label original geographic location (longitude); disposition external
- sssom:NoTermFound → geographic location (country and/or sea) (sssom:NoTermFound → ERC000053:geographic_location_country_andor_sea): skos:exactMatch; object_label geographic location (country and/or sea); disposition external
- sssom:NoTermFound → collecting institution (sssom:NoTermFound → ERC000053:collecting_institution): skos:exactMatch; object_label collecting institution; disposition external
- sssom:NoTermFound → specimen_id (sssom:NoTermFound → ERC000053:specimen_id): skos:exactMatch; object_label specimen_id; disposition external
- sssom:NoTermFound → GAL_sample_id (sssom:NoTermFound → ERC000053:gal_sample_id): skos:exactMatch; object_label GAL_sample_id; disposition external
- sssom:NoTermFound → culture_or_strain_id (sssom:NoTermFound → ERC000053:culture_or_strain_id): skos:exactMatch; object_label culture_or_strain_id; disposition external

## Removed rows

- scientificName → sssom:NoTermFound (bioschemastypesdrafts:scientificName → sssom:NoTermFound): skos:exactMatch; subject_label scientificName; disposition no-match
- anatomicalSystem → organism part (bioschemastypesdrafts:anatomicalSystem → ERC000053:organism_part): skos:relatedMatch; subject_label anatomicalSystem; object_label organism part; base_confidence 0.6; confidence 0.6; disposition conditional; combination alternative
- cellType → culture_or_strain_id (bioschemastypesdrafts:cellType → ERC000053:culture_or_strain_id): skos:relatedMatch; subject_label cellType; object_label culture_or_strain_id; base_confidence 0.55; confidence 0.55; disposition conditional; combination alone
- alternateIdentifier → sample same as (bioschemastypesdraftshttp:alternateIdentifier → ERC000053:sample_same_as): skos:relatedMatch; subject_label alternateIdentifier; object_label sample same as; base_confidence 0.55; confidence 0.413; disposition conditional; combination alternative
- alternateIdentifier → tolid (bioschemastypesdraftshttp:alternateIdentifier → ERC000053:tolid): skos:relatedMatch; subject_label alternateIdentifier; object_label tolid; base_confidence 0.5; confidence 0.375; disposition conditional; combination alternative
- alternateIdentifier → specimen_id (bioschemastypesdraftshttp:alternateIdentifier → ERC000053:specimen_id): skos:relatedMatch; subject_label alternateIdentifier; object_label specimen_id; base_confidence 0.5; confidence 0.375; disposition conditional; combination alternative
- alternateIdentifier → GAL_sample_id (bioschemastypesdraftshttp:alternateIdentifier → ERC000053:gal_sample_id): skos:relatedMatch; subject_label alternateIdentifier; object_label GAL_sample_id; base_confidence 0.5; confidence 0.375; disposition conditional; combination alternative
- collector → collected_by (bioschemastypesdraftshttp:collector → ERC000053:collected_by): skos:exactMatch; subject_label collector; object_label collected_by; base_confidence 0.85; confidence 0.638; disposition conditional; combination alone
- collector → collecting institution (bioschemastypesdraftshttp:collector → ERC000053:collecting_institution): skos:relatedMatch; subject_label collector; object_label collecting institution; base_confidence 0.7; confidence 0.525; disposition conditional; combination alone
- locationOfOrigin → elevation (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:elevation): skos:relatedMatch; subject_label locationOfOrigin; object_label elevation; base_confidence 0.7; confidence 0.525; disposition conditional; combination alone
- locationOfOrigin → original geographic location (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location): skos:relatedMatch; subject_label locationOfOrigin; object_label original geographic location; base_confidence 0.6; confidence 0.45; disposition conditional; combination alone
- locationOfOrigin → original geographic location (latitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location_latitude): skos:relatedMatch; subject_label locationOfOrigin; object_label original geographic location (latitude); base_confidence 0.6; confidence 0.45; disposition conditional; combination joint
- locationOfOrigin → original geographic location (longitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location_longitude): skos:relatedMatch; subject_label locationOfOrigin; object_label original geographic location (longitude); base_confidence 0.6; confidence 0.45; disposition conditional; combination joint
- locationOfOrigin → geographic location (country and/or sea) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_country_andor_sea): skos:relatedMatch; subject_label locationOfOrigin; object_label geographic location (country and/or sea); base_confidence 0.75; confidence 0.563; disposition conditional; combination alone
- itemLocation → sssom:NoTermFound (bioschemastypesdraftshttp:itemLocation → sssom:NoTermFound): skos:exactMatch; subject_label itemLocation; disposition no-match
- sampleType → organism part (bioschemastypesdraftshttp:sampleType → ERC000053:organism_part): skos:relatedMatch; subject_label sampleType; object_label organism part; base_confidence 0.55; confidence 0.413; disposition conditional; combination alternative
- project → project name (bioschemastypesdraftshttp:project → ERC000053:project_name): skos:relatedMatch; subject_label project; object_label project name; base_confidence 0.8; confidence 0.6; disposition conditional; combination alternative
- studyTitle → project name (bioschemastypesdraftshttp:studyTitle → ERC000053:project_name): skos:relatedMatch; subject_label studyTitle; object_label project name; base_confidence 0.6; confidence 0.45; disposition conditional; combination alternative
- isRelatedTo → relationship (bioschemastypesdraftshttp:isRelatedTo → ERC000053:relationship): skos:relatedMatch; subject_label isRelatedTo; object_label relationship; base_confidence 0.6; confidence 0.45; disposition conditional; combination alternative
- hasPart → relationship (bioschemastypesdraftshttp:hasPart → ERC000053:relationship): skos:relatedMatch; subject_label hasPart; object_label relationship; base_confidence 0.55; confidence 0.413; disposition conditional; combination alternative
- isPartOf → relationship (bioschemastypesdraftshttp:isPartOf → ERC000053:relationship): skos:relatedMatch; subject_label isPartOf; object_label relationship; base_confidence 0.55; confidence 0.413; disposition conditional; combination alternative
- identifier → tolid (schema:identifier → ERC000053:tolid): skos:relatedMatch; subject_label identifier; object_label tolid; base_confidence 0.5; confidence 0.375; disposition conditional; combination alternative
- identifier → specimen_id (schema:identifier → ERC000053:specimen_id): skos:relatedMatch; subject_label identifier; object_label specimen_id; base_confidence 0.5; confidence 0.375; disposition conditional; combination alternative
- identifier → GAL_sample_id (schema:identifier → ERC000053:gal_sample_id): skos:relatedMatch; subject_label identifier; object_label GAL_sample_id; base_confidence 0.5; confidence 0.375; disposition conditional; combination alternative
- sameAs → sample same as (schema:sameAs → ERC000053:sample_same_as): skos:relatedMatch; subject_label sameAs; object_label sample same as; base_confidence 0.6; confidence 0.45; disposition conditional; combination alternative
- sssom:NoTermFound → Latitude Start (sssom:NoTermFound → ERC000053:latitude_start): skos:exactMatch; object_label Latitude Start; disposition external
- sssom:NoTermFound → Longitude Start (sssom:NoTermFound → ERC000053:longitude_start): skos:exactMatch; object_label Longitude Start; disposition external
- sssom:NoTermFound → Latitude End (sssom:NoTermFound → ERC000053:latitude_end): skos:exactMatch; object_label Latitude End; disposition external
- sssom:NoTermFound → Longitude End (sssom:NoTermFound → ERC000053:longitude_end): skos:exactMatch; object_label Longitude End; disposition external
- sssom:NoTermFound → bio_material (sssom:NoTermFound → ERC000053:bio_material): skos:exactMatch; object_label bio_material; disposition external
