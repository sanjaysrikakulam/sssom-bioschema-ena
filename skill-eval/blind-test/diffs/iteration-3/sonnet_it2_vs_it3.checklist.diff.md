Row-level comparison of sonnet-it2 → sonnet-it3, checklist set. Identifiers are rewritten to the reference ids by name; only decision columns are compared (predicate, base_confidence, confidence, disposition, combination). Produced by `diff_runs.py` with the skill's `compare_sets.py`.

# Comparison: version sonnet-it2 → sonnet-it3

- Old: `sonnet-it2` (checklist set, decision columns) (version sonnet-it2, 91 rows)
- New: `sonnet-it3` (checklist set, decision columns) (version sonnet-it3, 91 rows)
- Changed rows: 10 · Added rows: 10 · Removed rows: 10

Rows are matched on (subject_id, object_id).

## Header changes

| Key | Old | New |
|---|---|---|
| mapping_set_version | sonnet-it2 | sonnet-it3 |

## Predicate counts

| Predicate | sonnet-it2 | sonnet-it3 |
|---|---|---|
| skos:exactMatch | 5 | 7 |
| skos:closeMatch | 1 | 1 |
| skos:broadMatch | 2 | 1 |
| skos:narrowMatch | 0 | 0 |
| skos:relatedMatch | 14 | 10 |
| no-match rows (sssom:NoTermFound) | 69 | 72 |

## Changed rows

| Row | Field | Old | New |
|---|---|---|---|
| anatomicalSystem → organism part (bioschemastypesdrafts:anatomicalSystem → ERC000053:organism_part) | base_confidence | 0.55 | 0.6 |
| anatomicalSystem → organism part (bioschemastypesdrafts:anatomicalSystem → ERC000053:organism_part) | confidence | 0.55 | 0.6 |
| anatomicalStructure → organism part (bioschemastypesdrafts:anatomicalStructure → ERC000053:organism_part) | predicate_id | skos:broadMatch | skos:exactMatch |
| anatomicalStructure → organism part (bioschemastypesdrafts:anatomicalStructure → ERC000053:organism_part) | base_confidence | 0.75 | 0.8 |
| anatomicalStructure → organism part (bioschemastypesdrafts:anatomicalStructure → ERC000053:organism_part) | confidence | 0.75 | 0.8 |
| sex → sex (bioschemastypesdrafts:sex → ERC000053:sex) | disposition | direct | conditional |
| collector → collected_by (bioschemastypesdraftshttp:collector → ERC000053:collected_by) | base_confidence | 0.8 | 0.85 |
| collector → collected_by (bioschemastypesdraftshttp:collector → ERC000053:collected_by) | confidence | 0.6 | 0.638 |
| collector → collected_by (bioschemastypesdraftshttp:collector → ERC000053:collected_by) | disposition | direct | conditional |
| collectionMethod → sample collection method (bioschemastypesdraftshttp:collectionMethod → ERC000053:sample_collection_method) | base_confidence | 0.8 | 0.85 |
| collectionMethod → sample collection method (bioschemastypesdraftshttp:collectionMethod → ERC000053:sample_collection_method) | confidence | 0.6 | 0.638 |
| locationOfOrigin → geographic location (region and locality) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_region_and_locality) | base_confidence | 0.65 | 0.6 |
| locationOfOrigin → geographic location (region and locality) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_region_and_locality) | confidence | 0.488 | 0.45 |
| locationOfOrigin → geographic location (country and/or sea) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_country_andor_sea) | base_confidence | 0.7 | 0.6 |
| locationOfOrigin → geographic location (country and/or sea) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_country_andor_sea) | confidence | 0.525 | 0.45 |
| environmentalSystem → habitat (bioschemastypesdraftshttp:environmentalSystem → ERC000053:habitat) | disposition | direct | conditional |
| project → project name (bioschemastypesdraftshttp:project → ERC000053:project_name) | predicate_id | skos:relatedMatch | skos:exactMatch |
| project → project name (bioschemastypesdraftshttp:project → ERC000053:project_name) | base_confidence | 0.55 | 0.85 |
| project → project name (bioschemastypesdraftshttp:project → ERC000053:project_name) | confidence | 0.413 | 0.638 |
| sameAs → sample same as (schema:sameAs → ERC000053:sample_same_as) | base_confidence | 0.5 | 0.6 |
| sameAs → sample same as (schema:sameAs → ERC000053:sample_same_as) | confidence | 0.375 | 0.45 |

## Added rows

- isRelatedTo → relationship (bioschemastypesdraftshttp:isRelatedTo → ERC000053:relationship): skos:relatedMatch; subject_label isRelatedTo; object_label relationship; base_confidence 0.5; confidence 0.375; disposition conditional; combination alternative
- hasPart → relationship (bioschemastypesdraftshttp:hasPart → ERC000053:relationship): skos:relatedMatch; subject_label hasPart; object_label relationship; base_confidence 0.5; confidence 0.375; disposition conditional; combination alternative
- isPartOf → relationship (bioschemastypesdraftshttp:isPartOf → ERC000053:relationship): skos:relatedMatch; subject_label isPartOf; object_label relationship; base_confidence 0.5; confidence 0.375; disposition conditional; combination alternative
- identifier → sssom:NoTermFound (schema:identifier → sssom:NoTermFound): skos:exactMatch; subject_label identifier; disposition no-match
- sssom:NoTermFound → tolid (sssom:NoTermFound → ERC000053:tolid): skos:exactMatch; object_label tolid; disposition external
- sssom:NoTermFound → elevation (sssom:NoTermFound → ERC000053:elevation): skos:exactMatch; object_label elevation; disposition external
- sssom:NoTermFound → original collection date (sssom:NoTermFound → ERC000053:original_collection_date): skos:exactMatch; object_label original collection date; disposition external
- sssom:NoTermFound → original geographic location (sssom:NoTermFound → ERC000053:original_geographic_location): skos:exactMatch; object_label original geographic location; disposition external
- sssom:NoTermFound → original geographic location (latitude) (sssom:NoTermFound → ERC000053:original_geographic_location_latitude): skos:exactMatch; object_label original geographic location (latitude); disposition external
- sssom:NoTermFound → original geographic location (longitude) (sssom:NoTermFound → ERC000053:original_geographic_location_longitude): skos:exactMatch; object_label original geographic location (longitude); disposition external

## Removed rows

- dateCollected → original collection date (bioschemastypesdraftshttp:dateCollected → ERC000053:original_collection_date): skos:relatedMatch; subject_label dateCollected; object_label original collection date; base_confidence 0.5; confidence 0.375; disposition conditional; combination alone
- locationOfOrigin → elevation (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:elevation): skos:relatedMatch; subject_label locationOfOrigin; object_label elevation; base_confidence 0.55; confidence 0.413; disposition conditional; combination alone
- locationOfOrigin → original geographic location (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location): skos:relatedMatch; subject_label locationOfOrigin; object_label original geographic location; base_confidence 0.5; confidence 0.375; disposition conditional; combination alone
- locationOfOrigin → original geographic location (latitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location_latitude): skos:relatedMatch; subject_label locationOfOrigin; object_label original geographic location (latitude); base_confidence 0.5; confidence 0.375; disposition conditional; combination joint
- locationOfOrigin → original geographic location (longitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location_longitude): skos:relatedMatch; subject_label locationOfOrigin; object_label original geographic location (longitude); base_confidence 0.5; confidence 0.375; disposition conditional; combination joint
- isRelatedTo → sssom:NoTermFound (bioschemastypesdraftshttp:isRelatedTo → sssom:NoTermFound): skos:exactMatch; subject_label isRelatedTo; disposition no-match
- hasPart → sssom:NoTermFound (bioschemastypesdraftshttp:hasPart → sssom:NoTermFound): skos:exactMatch; subject_label hasPart; disposition no-match
- isPartOf → sssom:NoTermFound (bioschemastypesdraftshttp:isPartOf → sssom:NoTermFound): skos:exactMatch; subject_label isPartOf; disposition no-match
- identifier → tolid (schema:identifier → ERC000053:tolid): skos:relatedMatch; subject_label identifier; object_label tolid; base_confidence 0.55; confidence 0.413; disposition conditional; combination alone
- sssom:NoTermFound → relationship (sssom:NoTermFound → ERC000053:relationship): skos:exactMatch; object_label relationship; disposition external
