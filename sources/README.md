# Retrieved sources (data only — never executed)

Retrieved 2026-12-08. `manifest.tsv` lists URL, sha256 and licence for each file; check with
`python3 -I .claude/skills/sssom-crosswalk-mapping/scripts/manifest.py check sources/manifest.tsv`.

| File | Role |
|---|---|
| `bioschemas_BioSample_type_v0.2-DRAFT.html` | The source named by the user (https://bioschemas.org/types/BioSample/0.2-DRAFT). **Roster**: which properties are in scope and which group (BioSample / BioChemEntity / Sample / Thing) they come from. |
| `bioschemas_BioSample_type_v0.2-DRAFT.jsonld` | Declared IRIs and ranges of the 7 BioSample-own properties. |
| `bioschemas_Sample_type_v0.3-DRAFT.jsonld` | Declared IRIs and ranges of the 37 inherited Sample properties. |
| `ENA_ERC000053.xml` | Target: ENA "Tree of Life Checklist" (42 fields). No version in the XML; retrieval date + sha256 identify the snapshot. |
| `ena_SRA.sample.xsd`, `ena_SRA.common.xsd` | ENA sample XML schema at webin-xml commit `cb0226957b8522be5e6ca3a4d60817c18454de9b`; used only for the supplementary ENA core-field set. |
| `sssom_schema_v1.0.0.yaml` | SSSOM 1.0.0 LinkML schema, the validator's reference. |

## Known source quirks (recorded, not corrected)

- **Namespace scheme differs**: the BioSample JSON-LD declares `bioschemastypesdrafts` as
  `https://discovery.biothings.io/ns/bioschemastypesdrafts/`, the Sample JSON-LD as `http://…`. The mapping keeps
  each property's IRI as declared, using two prefixes (`bioschemastypesdrafts`, `bioschemastypesdraftshttp`).
- **HTML vs JSON-LD**: the type page links some Sample properties (e.g. `additionalProperty`, `keywords`) to
  schema.org, while the Sample JSON-LD declares them in the draft namespace; ranges also differ in places
  (`scientificName`: the page lists `TaxonName`, the JSON-LD does not). Both are recorded per property in
  `inventory/source_properties.tsv`.
- **Real-world markup** normally uses `"@context": "https://schema.org"`, under which every property name expands
  to `http://schema.org/<name>`; the inventory's `markup_iri` column records that form.
