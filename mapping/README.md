# mapping/

The mapping itself: which BioSchemas BioSample property corresponds to which ENA ERC000053 field. It is written in
SSSOM, a table format for mappings between terms. It is an AI draft; no person has reviewed it yet (review
decision: provisional, 1 of 2).

- `curation.main.tsv`, `curation.core.tsv`: where decisions are made. Edit these, never the built files.
- `set_config.main.yaml`, `set_config.core.yaml`: set metadata, including `mapping_set_version`.
- `*.sssom.tsv`: the built mapping files (the `erc000053` one is the main set, the `sample-core` one is the extra set). Do not edit by hand.
- `coverage_report.md`: status of every target field and what the submitter must still supply.
- `worked_example.md`: an invented record run through the mapping.
- `versions/`: frozen snapshots of each released version.
- `comparison/`: old and new versions side by side, with a report of changed rows.

See also: [versions/](versions/README.md), [../protocol/conventions.md](../protocol/conventions.md), [../docs/glossary.md](../docs/glossary.md)
