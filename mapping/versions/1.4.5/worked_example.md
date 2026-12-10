# Worked example: one BioSchemas BioSample record → ENA ERC000053 attributes

Mapping set version 1.4.5 (protocol 1.5.2, strictness level 2). The record is invented for illustration (a Tree of Life–style insect sample).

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

**Identity step.** `https://schema.org` is the live schema.org context and is not versioned at that URL. For a
reproducible conversion, pin a release context (e.g. `data/releases/<version>/schemaorgcontext.jsonld` in the
schemaorg/schemaorg repository) and check that it expands `@type` and every key used here, including the draft
BioSchemas terms. Either context maps every term into `http://schema.org/`. With it every key expands to `http://schema.org/<name>`
(e.g. `http://schema.org/dateCollected`). The mapping rows use the IRIs as declared by BioSchemas
(`bioschemastypesdraftshttp:dateCollected`, `bioschemastypesdrafts:sex`, `schema:name`). The join goes through
the `markup_iri` column of `inventory/source_properties.tsv`: markup IRI → `id` → mapping rows. Every row whose
IRIs differ says so in an "Identity note" in its comment.

## Output: ERC000053 attributes the set yields

| ENA tag (object_label) | Value | Row (subject → predicate) | Path / rule applied |
|---|---|---|---|
| organism part | thorax | anatomicalStructure → broadMatch | DefinedTerm.name |
| lifestage | adult | developmentalStage → closeMatch | value is already one of the 23 ENA values; the sample was collected directly, so its stage is the organism's stage at collection |
| sex | female | sex → exactMatch | Text as is |
| collection date | 2026-06-14 | dateCollected → exactMatch | real calendar date in ISO 8601, matches the ERC000053 regex |
| collected_by | Ada Example | collector → exactMatch | Person.name |
| collecting institution | Natural History Museum, Cromwell Road, London, UK | collector → relatedMatch | affiliation.name + address; *assumption for this example:* the submitter confirms this was the collector's affiliation at the time of collection |
| sample collection method | hand netting | collectionMethod → exactMatch | Text as is |
| geographic location (latitude) | 51.7722 | locationOfOrigin → relatedMatch (joint) | Place.geo.latitude, paired with the longitude from the same point |
| geographic location (longitude) | -1.3384 | locationOfOrigin → relatedMatch (joint) | Place.geo.longitude, paired with the latitude from the same point |
| geographic location (region and locality) | Oxfordshire:Wytham | locationOfOrigin → relatedMatch | address.addressRegion + addressLocality |
| geographic location (country and/or sea) | United Kingdom | locationOfOrigin → relatedMatch | address.addressCountry, checked against the INSDC list |
| elevation | 110 | locationOfOrigin → relatedMatch | Place.geo.elevation (metres) |
| habitat | forested area | environmentalSystem → exactMatch | verified ENVO label of ENVO_00000111; no evidence of another event, so by the P5 default it describes this sampling |
| project name | DToL | project → exactMatch | ResearchProject.name (submitter confirms DToL is the sequencing project); project has precedence over studyID and studyTitle |
| GAL | Natural History Museum | — | **convention-supplied, not a mapping row**: carried by the BioSamples `additionalProperty` convention (name = exact ENA tag); value checked against the 55-value GAL list |

From the supplementary core-field set: `SCIENTIFIC_NAME` = Bombus terrestris (scientificName → exactMatch),
`TAXON_ID` = 30195 (scientificName → relatedMatch, lookup; here direct from the NCBITaxon termCode, namespace verified),
`COMMON_NAME` = buff-tailed bumblebee (scientificName → relatedMatch, GenBank common name of taxon 30195),
`TITLE` = the record name (name → exactMatch), `DESCRIPTION` (description → exactMatch; disambiguatingDescription
→ broadMatch only when description is absent), and `alias` = DTOL-INS-0042 (identifier → relatedMatch). The alias is
valid only if the submitter designates it as the alias (P6 never routes an untyped identifier; the submitter's designation is the exception; *assumed for this example*) and it is unique in their Webin account.

## What the submitter still has to supply

- **Mandatory fields:** none missing for this record. All 10 mandatory ERC000053 fields come from the mapping
  (organism part, lifestage, project name, collected_by, collection date, region and locality, habitat, sex,
  country and/or sea, collecting institution).
- **Recommended:** `specimen_voucher` is missing. No BioSchemas property identifies a voucher specimen
  (`identifier`/`alternateIdentifier` identify the sample itself), so the submitter supplies it, or the record
  carries it as an `additionalProperty` with `name` "specimen_voucher" (`protocol/conventions.md`).
- **Optional:** tolid, specimen_id and GAL_sample_id *do* have conditional rows (typed `identifier`/
  `alternateIdentifier` PropertyValues with the matching `propertyID` and a stated issuer, P6); this record carries
  none, so they stay empty.
  identified_by, identifier_affiliation, barcoding center, sample coordinator, symbiont fields, proxy fields,
  depth and the marine start/end coordinates have no BioSchemas source (`external`).

**Conditions this record satisfies:**
- Nothing in the record points to another event: no ex-situ, banked or derived specimen, and no conflicting
  values. So, by default (P5), `locationOfOrigin`, `dateCollected` and `environmentalSystem` fill the ordinary
  collection fields, not the `original_*` ones.
- The thorax tissue was taken directly from the bee, so "adult" is the stage of the organism at collection.
- "hand netting" states a method, not only conditions.
- Elevation 110 is metres above mean sea level, as stated by the record owner.
- *Assumption for this example:* the submitter has confirmed that DToL is the sequencing project. Without that
  confirmation, project name stays empty and is asked for.

**In an ENA sample XML** the attributes go into `SAMPLE_ATTRIBUTES` with these tags, plus
`<SAMPLE_ATTRIBUTE><TAG>ENA-CHECKLIST</TAG><VALUE>ERC000053</VALUE></SAMPLE_ATTRIBUTE>` so that ENA validates
against the Tree of Life checklist.

## A failing example

The same record with `"locationOfOrigin": "near Oxford"` (Text) and
`"collector": {"@type": "Person", "name": "A. Example"}` (no affiliation):
- latitude/longitude and elevation: **no value**, since there are no coordinates (the condition in `value_transformation`
  fails).
- country and/or sea: **needs parsing or a lookup**; "near Oxford" names no country.
- collecting institution (mandatory): **missing**, because the collector has no affiliation. The submitter must supply it.
- region and locality (mandatory): "near Oxford" names neither a region nor a locality reliably, so it needs
  gazetteer lookup or submitter input.

So the record cannot be submitted until the submitter provides the collecting institution, the country and the region/locality (or ENA missing-value terms where allowed).

## An ex-situ record and an unclear record (P5 routing)

**Ex situ.** A leaf is sampled on 2026-05-02 from a plant growing in a botanic garden. The garden's accession record
documents that this same plant was collected from the wild in 2019. The BioSchemas record says in `description`:
"Leaf sampled in the garden on 2026-05-02; the plant itself was collected from the wild at the place given below". It
gives `dateCollected` 2026-05-02, `locationOfOrigin` Place "Ankarafantsika, Madagascar" (with coordinates) and
`environmentalSystem` "tropical dry forest".
- `dateCollected`: the record identifies it as the date of this sampling, so **collection date = 2026-05-02**.
- `locationOfOrigin`: documented as the place where this same plant was collected earlier, so it goes **only** to
  `original geographic location` ("Madagascar | Ankarafantsika") and the original latitude and longitude. The
  ordinary geographic location fields (country, region and locality are mandatory) must come from the submitter:
  the garden's location. Ordinary and original coordinates are never mixed.
- `environmentalSystem`: it describes the wild site. ERC000053 has no original habitat field, so it goes nowhere,
  and the mandatory **habitat** of the garden comes from the submitter.
- `original collection date` (2019) is not in the record. This record supplies one `dateCollected` value (routed above, P5), so the submitter
  supplies it, or it stays empty (it is optional).

A founder's or parent's origin, such as the wild origin of a zoo animal's parents, would **not** qualify for
`original_*`. Those fields describe an earlier collection of the same specimen or of its source material.

**Unclear.** A record with `locationOfOrigin` "native range: Western Ghats" and no other information points to
another event ("native range" is not a collection site), so none of the geographic location fields is filled. The
submitter is asked which event the place describes before it is used.

