# Prior-art search (checklist sheet Pre-mapping, cells C4 and C5)

Before mapping, the GBH2026 checklist asks whether a mapping already exists. This is the search and its result.

Search date: 2026-12-08. Method: web search ("Bioschemas Sample BioSample mapping ENA checklist crosswalk SSSOM",
"EBI BioSamples bioschemas JSON-LD additionalProperty"), plus the BioSchemas profiles page.

| Found | What it is | Why it does not serve this use case |
|---|---|---|
| Bioschemas profile "Cross Walk" links — https://bioschemas.org/profiles/ | Spreadsheet crosswalks from the profile development (schema.org and community vocabularies) | Not to ENA checklists; not SSSOM; not for BioSample 0.2-DRAFT |
| EBI BioSamples Bioschemas export — https://www.ebi.ac.uk/biosamples/docs/faq ; Sample profile 0.1 — https://bioschemas.org/profiles/Sample/0.1-DRAFT-2018_02_25 | BioSamples pages carry Bioschemas JSON-LD; every sample attribute (incl. ENA checklist attributes) is emitted as `additionalProperty` → `PropertyValue` {name = attribute tag, value, valueReference} | A generic key/value convention, not a property-level mapping; it does not say which BioSchemas property corresponds to which ERC000053 field. We reuse it as the convention for `additionalProperty` (see `conventions.md`, "`additionalProperty` carrier"). |
| NFDI4Biodiversity Bioschemas paper — https://f1000research.com/articles/14-1170 | ABCD → Bioschemas mappings; states that no official mapping between molecular-sequence metadata and schema.org/Bioschemas exists; a reviewer asked for SSSOM | Different source (ABCD), BioSample mapping "in progress", tables not SSSOM |
| Learning-resource crosswalk — https://zenodo.org/records/20190407 | Bioschemas TrainingMaterial crosswalks; notes SSSOM for property mappings is an open issue | Different domain; supports our choice to document property-level SKOS use explicitly |
| OxO2 — https://arxiv.org/pdf/2506.04286 | EBI SSSOM mapping browser | Ontology-term mappings, not schema properties |

Conclusion (C4 = "no"): no existing mapping between BioSchemas BioSample (any version) and ENA checklist ERC000053
was found; the BioSamples `additionalProperty` convention is reused as a documented carrier, not as a mapping.
