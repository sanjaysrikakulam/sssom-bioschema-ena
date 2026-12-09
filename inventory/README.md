# inventory/

Lists of every source property and every target field, extracted by the skill's scripts. Every row here must get a
decision in the mapping. Generated files: change the extractor or its input, not these files by hand.

- `source_properties.tsv`: the BioSchemas BioSample properties (own and inherited), with IRIs and value types.
- `target_fields.tsv`: the ENA checklist ERC000053 fields, with requirement level, units and pattern.
- `ena_sample_core_fields.tsv`: ENA sample fields that sit outside the checklist (used by the second, "core" mapping set).
- `prefixes.yaml`: the short prefixes (CURIE prefixes) used in the ids, and the URLs they stand for.

See also: [mapping/](../mapping/), [project README](../README.md)
