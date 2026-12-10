# sources/

## What this folder is
The input files the mapping was built from, kept exactly as downloaded (2026-12-08; the schema.org pages
2026-12-09; the ENVO record, the NCBI biocollections lists and the two generalisation-test checklists 2026-12-10). They are **untrusted data**: read them as text, never run them. `manifest.tsv` records where each
file came from.

## What's inside
| File | What it is | How to read it / what to expect |
|---|---|---|
| `manifest.tsv` | One row per source file: `url`, `retrieved` (date), `sha256` (a fingerprint that proves the file is unchanged), `licence` and a note. | Open in a spreadsheet. Check it with `python3 -I .claude/skills/sssom-crosswalk-mapping/scripts/manifest.py check sources/manifest.tsv`. Licences: BioSchemas files CC-BY-SA 4.0; ENA checklist under EMBL-EBI terms of use; ENA XSDs Apache-2.0; SSSOM schema CC-BY 4.0; schema.org pages CC BY-SA 3.0; the three lookup-evidence files: ENVO CC0 1.0 (via EMBL-EBI OLS), NCBI BioCollections no NCBI restriction (checked 2026-12-10). |
| `bioschemas_BioSample_type_v0.2-DRAFT.html` | The BioSchemas BioSample 0.2-DRAFT type page (https://bioschemas.org/types/BioSample/0.2-DRAFT). It sets which properties are in scope and which type each comes from. | Open in a browser, or read as text. |
| `bioschemas_BioSample_type_v0.2-DRAFT.jsonld` | Machine-readable definitions (JSON-LD) of the 7 properties BioSample declares itself: identifiers and allowed value types. | Text file; look for the property names. |
| `bioschemas_Sample_type_v0.3-DRAFT.jsonld` | The same for the 37 properties inherited from the Sample type. | Text file. |
| `ENA_ERC000053.xml` | The target: ENA's Tree of Life sample checklist (42 fields). The XML has no version number, so date plus sha256 identify it. | Text file; each field has a name, description and requirement level. |
| `ENA_ERC000011.xml`, `ENA_ERC000056.xml` | Two more ENA checklists, retrieved 2026-12-10, used only as targets of the blind generalisation test (`skill-eval/blind-test/GENERALISATION.md`): the ENA default sample checklist (30 fields) and GSC MIxS Food and Production (273 fields, the largest of the 50 checklists ENA listed that day). No mapping of this project uses them. | Text files; same layout as `ENA_ERC000053.xml`. |
| `ena_SRA.sample.xsd`, `ena_SRA.common.xsd` | ENA's sample XML schema (XSD), pinned to one commit of the webin-xml repository. Used only for the extra "core" fields. | Text files, long. Mostly for the scripts. |
| `sssom_schema_v1.0.0.yaml` | The SSSOM 1.0.0 schema (in LinkML, a schema language). The validator uses it as its reference. | Text file, long. |
| `schemaorg_*.html` (16 files) | schema.org V30.1 pages of the nested types that mapped values pass through, e.g. `Place`, `GeoShape`, `Person`, `PropertyValue` (protocol P12, pinned definitions of nested types). They let anyone check a row's path offline. | Open in a browser; the `note` column of `manifest.tsv` says which protocol version added each page. |
| `envo_ENVO_01000174_ols4.json` | The ENVO term record for ENVO:01000174 (label "forest biome") from the OLS API. Evidence for one test record's habitat label (review 12). | JSON, short. |
| `ncbi_biocollections_Institution_codes.txt`, `ncbi_biocollections_Collection_codes.txt` | The INSDC biocollections code lists from NCBI. Evidence that the institution and collection codes in the test records are listed (review 12). | Text tables (`\t\|\t`-separated), about 1.5 MB each. |

## Known source quirks (recorded, not corrected)
- **Two namespaces.** The BioSample JSON-LD uses `https://discovery.biothings.io/ns/bioschemastypesdrafts/`, the Sample one `http://...`. The mapping keeps each IRI (web identifier) as declared, using two prefixes (`bioschemastypesdrafts`, `bioschemastypesdraftshttp`).
- **HTML and JSON-LD disagree in places.** The page links some Sample properties (such as `additionalProperty`, `keywords`) to schema.org, while the JSON-LD declares them in the draft namespace. Ranges (allowed value types) also differ for some, for example `scientificName`. Both are recorded per property in `../inventory/source_properties.tsv`.
- **Real-world markup** normally uses `"@context": "https://schema.org"`, so each property name expands to `http://schema.org/<name>`. The inventory column `markup_iri` records that form.

## Start here
1. Read `manifest.tsv` to see what each file is.
2. Open the ENA XML and the BioSchemas HTML page to see the two sides of the mapping.

## See also
[inventory/](../inventory/README.md), [project README](../README.md)
