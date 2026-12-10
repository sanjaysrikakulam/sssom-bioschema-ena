# inventory/

## What this folder is
Two plain lists: every property of the source (BioSchemas BioSample) and every field of the target (the ENA
checklist ERC000053). The mapping must make a decision for each entry, so these lists are its checklist of "what must be covered".

`source_properties.tsv` and `target_fields.tsv` are **generated** from `../sources/` by the skill's extractor
scripts (`reproduce.sh` checks 3 and 4 re-extract them). Do not edit them by hand; change the extractor or its
input. `ena_sample_core_fields.tsv` is a copy of the skill's asset of the same name (check 5 confirms its ids
exist in the ENA XSD). `prefixes.yaml` is written by hand and is an input to the source extractor.

## What's inside
| File | What it is | How to read it / what to expect |
|---|---|---|
| `source_properties.tsv` | One row per BioSchemas property, 60 in all: 7 of BioSample itself, and 53 inherited from parent types (37 Sample, 5 BioChemEntity, 11 Thing). | Open in a spreadsheet (tab-separated). Look at `id`, `label`, `category` (which type it comes from), `inherited` (true or false) and `description`. `declared_iri` and `markup_iri` are the web identifiers of the property; `ranges_*` are the allowed value types. `range_conflict` is true when the type page and the JSON-LD file disagree. |
| `target_fields.tsv` | One row per field of the ENA checklist ERC000053 (the Tree of Life sample checklist): 42 fields, 10 mandatory, 3 recommended, 29 optional. | Look at `label`, `category`, `requirement` (mandatory, recommended or optional), `units`, `regex` (the allowed pattern) and `description`. |
| `ena_sample_core_fields.tsv` | The 6 ENA sample fields that are not in the checklist, such as TAXON_ID and SCIENTIFIC_NAME. | Same columns as `target_fields.tsv`. Used by the second, "core" mapping set. |
| `prefixes.yaml` | The short prefixes (CURIE prefixes, such as `schema:`) and the URLs they stand for. | A list of `prefix: URL` lines. Read it to expand an id like `bioschemastypesdrafts:sex` to a full URL. |

## Start here
1. Open `source_properties.tsv` and `target_fields.tsv` in a spreadsheet and scan `label` and `description`.
2. Then open `../mapping/curation.main.tsv` to see how each row gets decided.

## See also
[sources/](../sources/README.md), [mapping/](../mapping/README.md), [docs/glossary.md](../docs/glossary.md)
