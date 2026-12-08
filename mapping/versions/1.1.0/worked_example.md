# Worked example: one BioSchemas BioSample record → ENA ERC000053 attributes

Mapping set version 1.1.0. The record is invented for illustration (a Tree of Life–style insect sample).

## Input (BioSchemas markup as typically published)

```json
{
  "@context": "https://schema.org",
  "@type": "BioSample",
  "identifier": "DTOL-INS-0042",
  "name": "Bombus terrestris thorax tissue, specimen 42",
  "description": "Thorax tissue from an adult worker collected by netting.",
  "scientificName": {"@type": "DefinedTerm", "name": "Bombus terrestris",
                      "termCode": "NCBITaxon:30195"},
  "anatomicalStructure": {"@type": "DefinedTerm", "name": "thorax",
                           "url": "http://purl.obolibrary.org/obo/UBERON_0000915"},
  "sex": "female",
  "developmentalStage": "adult",
  "dateCollected": "2026-06-14",
  "collector": {"@type": "Person", "name": "Ada Example",
                "affiliation": {"@type": "Organization", "name": "Natural History Museum",
                                "address": "Cromwell Road, London, UK"}},
  "collectionMethod": "hand netting",
  "locationOfOrigin": {"@type": "Place", "name": "Wytham Woods",
     "address": {"@type": "PostalAddress", "addressCountry": "United Kingdom",
                 "addressRegion": "Oxfordshire", "addressLocality": "Wytham"},
     "geo": {"@type": "GeoCoordinates", "latitude": 51.7722, "longitude": -1.3384, "elevation": 110}},
  "environmentalSystem": {"@type": "DefinedTerm", "name": "forested area",
                          "url": "http://purl.obolibrary.org/obo/ENVO_00000111"},
  "project": {"@type": "ResearchProject", "name": "DToL"},
  "additionalProperty": [{"@type": "PropertyValue", "name": "GAL", "value": "Natural History Museum"}]
}
```

**Identity step.** The context is pinned: `https://schema.org` (schema.org JSON-LD context, which maps every
term into `http://schema.org/`). With it every key expands to `http://schema.org/<name>`
(e.g. `http://schema.org/dateCollected`). The mapping rows use the IRIs as declared by BioSchemas
(`bioschemastypesdraftshttp:dateCollected`, `bioschemastypesdrafts:sex`, `schema:name`). The join goes through
the `markup_iri` column of `inventory/source_properties.tsv`: markup IRI → `id` → mapping rows. Every row whose
IRIs differ says so in an "Identity note" in its comment.

## Output: ERC000053 attributes the set yields

| ENA tag (object_label) | Value | Row (subject → predicate) | Path / rule applied |
|---|---|---|---|
| organism part | thorax | anatomicalStructure → broadMatch | DefinedTerm.name |
| lifestage | adult | developmentalStage → closeMatch | value is already one of the 23 ENA values |
| sex | female | sex → closeMatch | Text as is |
| collection date | 2026-06-14 | dateCollected → narrowMatch | ISO 8601 date, matches the ERC000053 regex |
| collected_by | Ada Example | collector → closeMatch | Person.name |
| collecting institution | Natural History Museum, Cromwell Road, London, UK | collector → relatedMatch | affiliation.name + address |
| sample collection method | hand netting | collectionMethod → narrowMatch | Text states the method |
| geographic location (latitude) | 51.7722 | locationOfOrigin → relatedMatch (joint) | Place.geo.latitude |
| geographic location (longitude) | -1.3384 | locationOfOrigin → relatedMatch (joint) | Place.geo.longitude |
| geographic location (region and locality) | Oxfordshire:Wytham | locationOfOrigin → relatedMatch | address.addressRegion + addressLocality |
| geographic location (country and/or sea) | United Kingdom | locationOfOrigin → relatedMatch | address.addressCountry, checked against the INSDC list |
| elevation | 110 | locationOfOrigin → relatedMatch | Place.geo.elevation (metres) |
| habitat | forested area | environmentalSystem → closeMatch | verified ENVO label of ENVO_00000111 |
| project name | DToL | project → relatedMatch | ResearchProject.name (submitter confirms DToL is the sequencing project) |
| GAL | Natural History Museum | — | **convention-supplied, not a mapping row**: carried by the BioSamples `additionalProperty` convention (name = exact ENA tag); value checked against the 55-value GAL list |

From the supplementary core-field set: `SCIENTIFIC_NAME` = Bombus terrestris (scientificName → closeMatch),
`TAXON_ID` = 30195 (scientificName → relatedMatch, lookup; here direct from the NCBITaxon termCode, namespace verified),
`COMMON_NAME` = buff-tailed bumblebee (scientificName → relatedMatch, GenBank common name of taxon 30195),
`TITLE` = the record name (name → closeMatch), `DESCRIPTION` (description → exactMatch),
`alias` = DTOL-INS-0042 (identifier → relatedMatch; valid only if unique in the submitter's account).

## What the submitter still has to supply

- **Mandatory fields:** none missing for this record. All 10 mandatory ERC000053 fields come from the mapping
  (organism part, lifestage, project name, collected_by, collection date, region and locality, habitat, sex,
  country and/or sea, collecting institution).
- **Recommended:** `specimen_voucher` is missing. It needs an `alternateIdentifier` PropertyValue typed as a
  voucher, or input from the submitter.
- **Optional:** tolid, specimen_id and GAL_sample_id *do* have conditional rows (typed `identifier`/
  `alternateIdentifier` PropertyValues with the matching `propertyID`); this record carries none, so they stay empty.
  identified_by, identifier_affiliation, barcoding center, sample coordinator, symbiont fields, proxy fields,
  depth and the marine start/end coordinates have no BioSchemas source (`external`).

**Conditions this record satisfies** (stated by the record owner, not inferable from the markup alone): the
specimen was collected in the wild at the stated origin for this sequencing project (so `locationOfOrigin` and
`dateCollected` fill the collection-event fields, not the `original_*` ones); the stage "adult" was recorded at
collection; elevation 110 is metres above mean sea level.

**In an ENA sample XML** the attributes go into `SAMPLE_ATTRIBUTES` with these tags, plus
`<SAMPLE_ATTRIBUTE><TAG>ENA-CHECKLIST</TAG><VALUE>ERC000053</VALUE></SAMPLE_ATTRIBUTE>` so that ENA validates
against the Tree of Life checklist.

## A failing example

The same record with `"locationOfOrigin": "near Oxford"` (Text) and
`"collector": {"@type": "Person", "name": "A. Example"}` (no affiliation):
- latitude/longitude and elevation: **no value**, since there are no coordinates (the condition in `curation_rule_text`
  fails).
- country and/or sea: **needs parsing or a lookup**; "near Oxford" names no country.
- collecting institution (mandatory): **missing**, because the collector has no affiliation. The submitter must supply it.
- region and locality (mandatory): "near Oxford" names neither a region nor a locality reliably, so it needs
  gazetteer lookup or submitter input.

So the record cannot be submitted until the submitter provides the collecting institution, the country and the region/locality (or ENA missing-value terms where allowed).
