# Inventory TSV contract

Both sides of a mapping are described by an inventory TSV. The builder, validator and report read only these
columns; anything else is kept for humans.

| Column | Required | Meaning |
|---|---|---|
| `id` | yes | CURIE used in the SSSOM file; its prefix must be in the set's `curie_map` |
| `label` | yes | Human label; for ENA, the attribute tag used in submissions (`<LABEL>`) |
| `category` | yes | Group: for sources, where the property comes from (own type vs inherited parent); for targets, the field group |
| `inherited` | yes | `true`/`false`. Drives the weighting rule (subject side only) |
| `requirement` | target | `mandatory` / `recommended` / `optional`. Drives the mandatory-field report |
| `declared_iri`, `html_iri`, `markup_iri`, `ranges_jsonld`, `ranges_html`, `range_conflict` | source, optional | Identity and range evidence. When they disagree, the builder adds identity/range notes to row comments |
| `multiplicity`, `units`, `regex`, `n_values`, `description` | target, optional | Constraints the curator must respect |

## Making inventories
- **BioSchemas / schema.org type:** `extract_bioschemas_type.py --html <type page> --jsonld <type JSON-LD files>
  --prefixes <prefix YAML> --own-group <Type> --out inventory/source_properties.tsv`. The page gives the roster
  and groups ("Properties from X"); the JSON-LD gives declared IRIs and ranges. Undeclared properties fall back
  to their schema.org link.
- **ENA checklist:** `extract_ena_checklist.py --xml <ERC xml> --prefix ERC0000xx --out inventory/target_fields.tsv`
  (download from `https://www.ebi.ac.uk/ena/browser/api/xml/ERC0000xx`).
- **XML schema elements** (e.g. ENA sample core fields): `xsd_paths.py main.xsd imported.xsd --root SAMPLE` lists
  paths and requiredness. Write the inventory rows by hand from that list, using path ids such as
  `ENASAMPLEXSD:SAMPLE/SAMPLE_NAME/TAXON_ID`.
- **Anything else** (MIxS, Darwin Core, a spreadsheet of fields): write the TSV by hand or with a small script,
  using the columns above. Keep the raw source in `sources/` and record how each row was derived.
