Row-level comparison of codex-it2 → codex-it3, checklist set. Identifiers are rewritten to the reference ids by name; only decision columns are compared (predicate, base_confidence, confidence, disposition, combination). Produced by `diff_runs.py` with the skill's `compare_sets.py`.

# Comparison: version codex-it2 → codex-it3

- Old: `codex-it2` (checklist set, decision columns) (version codex-it2, 91 rows)
- New: `codex-it3` (checklist set, decision columns) (version codex-it3, 91 rows)
- Changed rows: 16 · Added rows: 3 · Removed rows: 3

Rows are matched on (subject_id, object_id).

## Header changes

| Key | Old | New |
|---|---|---|
| mapping_set_version | codex-it2 | codex-it3 |

## Predicate counts

| Predicate | codex-it2 | codex-it3 |
|---|---|---|
| skos:exactMatch | 5 | 5 |
| skos:closeMatch | 1 | 1 |
| skos:broadMatch | 1 | 1 |
| skos:narrowMatch | 1 | 1 |
| skos:relatedMatch | 14 | 13 |
| no-match rows (sssom:NoTermFound) | 69 | 70 |

## Changed rows

| Row | Field | Old | New |
|---|---|---|---|
| anatomicalStructure → organism part (bioschemastypesdrafts:anatomicalStructure → ERC000053:organism_part) | base_confidence | 0.86 | 0.85 |
| anatomicalStructure → organism part (bioschemastypesdrafts:anatomicalStructure → ERC000053:organism_part) | confidence | 0.86 | 0.85 |
| developmentalStage → lifestage (bioschemastypesdrafts:developmentalStage → ERC000053:lifestage) | base_confidence | 0.86 | 0.84 |
| developmentalStage → lifestage (bioschemastypesdrafts:developmentalStage → ERC000053:lifestage) | confidence | 0.86 | 0.84 |
| dateCollected → collection date (bioschemastypesdraftshttp:dateCollected → ERC000053:collection_date) | base_confidence | 0.89 | 0.88 |
| dateCollected → collection date (bioschemastypesdraftshttp:dateCollected → ERC000053:collection_date) | confidence | 0.668 | 0.66 |
| dateCollected → original collection date (bioschemastypesdraftshttp:dateCollected → ERC000053:original_collection_date) | base_confidence | 0.66 | 0.73 |
| dateCollected → original collection date (bioschemastypesdraftshttp:dateCollected → ERC000053:original_collection_date) | confidence | 0.495 | 0.548 |
| collector → collected_by (bioschemastypesdraftshttp:collector → ERC000053:collected_by) | base_confidence | 0.88 | 0.87 |
| collector → collected_by (bioschemastypesdraftshttp:collector → ERC000053:collected_by) | confidence | 0.66 | 0.653 |
| collector → collecting institution (bioschemastypesdraftshttp:collector → ERC000053:collecting_institution) | base_confidence | 0.82 | 0.83 |
| collector → collecting institution (bioschemastypesdraftshttp:collector → ERC000053:collecting_institution) | confidence | 0.615 | 0.623 |
| locationOfOrigin → geographic location (region and locality) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_region_and_locality) | base_confidence | 0.82 | 0.80 |
| locationOfOrigin → geographic location (region and locality) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_region_and_locality) | confidence | 0.615 | 0.6 |
| locationOfOrigin → elevation (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:elevation) | base_confidence | 0.72 | 0.76 |
| locationOfOrigin → elevation (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:elevation) | confidence | 0.54 | 0.57 |
| locationOfOrigin → original geographic location (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location) | base_confidence | 0.75 | 0.82 |
| locationOfOrigin → original geographic location (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location) | confidence | 0.563 | 0.615 |
| locationOfOrigin → original geographic location (latitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location_latitude) | base_confidence | 0.75 | 0.85 |
| locationOfOrigin → original geographic location (latitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location_latitude) | confidence | 0.563 | 0.638 |
| locationOfOrigin → original geographic location (longitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location_longitude) | base_confidence | 0.75 | 0.85 |
| locationOfOrigin → original geographic location (longitude) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:original_geographic_location_longitude) | confidence | 0.563 | 0.638 |
| locationOfOrigin → geographic location (country and/or sea) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_country_andor_sea) | base_confidence | 0.85 | 0.83 |
| locationOfOrigin → geographic location (country and/or sea) (bioschemastypesdraftshttp:locationOfOrigin → ERC000053:geographic_location_country_andor_sea) | confidence | 0.638 | 0.623 |
| environmentalSystem → habitat (bioschemastypesdraftshttp:environmentalSystem → ERC000053:habitat) | base_confidence | 0.85 | 0.86 |
| environmentalSystem → habitat (bioschemastypesdraftshttp:environmentalSystem → ERC000053:habitat) | confidence | 0.638 | 0.645 |
| project → project name (bioschemastypesdraftshttp:project → ERC000053:project_name) | base_confidence | 0.82 | 0.86 |
| project → project name (bioschemastypesdraftshttp:project → ERC000053:project_name) | confidence | 0.615 | 0.645 |
| identifier → tolid (schema:identifier → ERC000053:tolid) | base_confidence | 0.60 | 0.81 |
| identifier → tolid (schema:identifier → ERC000053:tolid) | confidence | 0.45 | 0.608 |
| identifier → tolid (schema:identifier → ERC000053:tolid) | combination | alone | alternative |
| sameAs → sample same as (schema:sameAs → ERC000053:sample_same_as) | base_confidence | 0.82 | 0.84 |
| sameAs → sample same as (schema:sameAs → ERC000053:sample_same_as) | confidence | 0.615 | 0.63 |

## Added rows

- alternateIdentifier → tolid (bioschemastypesdraftshttp:alternateIdentifier → ERC000053:tolid): skos:relatedMatch; subject_label alternateIdentifier; object_label tolid; base_confidence 0.78; confidence 0.585; disposition conditional; combination alternative
- sssom:NoTermFound → specimen_id (sssom:NoTermFound → ERC000053:specimen_id): skos:exactMatch; object_label specimen_id; disposition external
- sssom:NoTermFound → GAL_sample_id (sssom:NoTermFound → ERC000053:gal_sample_id): skos:exactMatch; object_label GAL_sample_id; disposition external

## Removed rows

- alternateIdentifier → sssom:NoTermFound (bioschemastypesdraftshttp:alternateIdentifier → sssom:NoTermFound): skos:exactMatch; subject_label alternateIdentifier; disposition no-match
- identifier → specimen_id (schema:identifier → ERC000053:specimen_id): skos:relatedMatch; subject_label identifier; object_label specimen_id; base_confidence 0.60; confidence 0.45; disposition conditional; combination alone
- identifier → GAL_sample_id (schema:identifier → ERC000053:gal_sample_id): skos:relatedMatch; subject_label identifier; object_label GAL_sample_id; base_confidence 0.60; confidence 0.45; disposition conditional; combination alone
