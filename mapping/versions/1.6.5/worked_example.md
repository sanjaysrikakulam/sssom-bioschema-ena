# Worked example: one BioSchemas BioSample record → ENA ERC000053 attributes

Mapping set version 1.6.5 (protocol 1.7.4, strictness level 2). The record is invented for illustration (a Tree of Life–style insect sample). All outputs below are illustrative: they show what the rows say a converter would write; no converter was run.

## Input (BioSchemas markup as typically published)

```json
{
  "@context": "https://schema.org",
  "@type": "BioSample",
  "identifier": "DTOL-INS-0042",
  "name": "Bombus terrestris thorax tissue, specimen 42",
  "description": "Thorax tissue from an adult worker collected by netting.",
  "scientificName": {"@type": "DefinedTerm", "name": "Bombus terrestris",
                      "termCode": "NCBITaxon:30195",
                      "inDefinedTermSet": "https://www.ncbi.nlm.nih.gov/taxonomy"},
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
| collecting institution | Natural History Museum, Cromwell Road, London, UK | collector → narrowMatch | affiliation.name + address; *assumption for this example:* the submitter confirms this was the collector's affiliation at the time of collection |
| sample collection method | hand netting | collectionMethod → exactMatch | Text as is |
| geographic location (latitude) | 51.7722 | locationOfOrigin → narrowMatch (joint) | Place.geo.latitude, paired with the longitude from the same point |
| geographic location (longitude) | -1.3384 | locationOfOrigin → narrowMatch (joint) | Place.geo.longitude, paired with the latitude from the same point |
| geographic location (region and locality) | Oxfordshire:Wytham | locationOfOrigin → narrowMatch | address.addressRegion + addressLocality |
| geographic location (country and/or sea) | United Kingdom | locationOfOrigin → narrowMatch | address.addressCountry, checked against the INSDC list |
| elevation | 110 | locationOfOrigin → narrowMatch | Place.geo.elevation (metres) |
| habitat | forested area | environmentalSystem → exactMatch | verified ENVO label of ENVO_00000111; no evidence of another event, so by the P5 default it describes this sampling |
| project name | DToL | project → exactMatch | ResearchProject.name (submitter confirms DToL is the sequencing project); project has precedence over studyID and studyTitle |
| GAL | Natural History Museum | — | **convention-supplied, not a mapping row**: carried by the BioSamples `additionalProperty` convention (name = exact ENA tag); value checked against the 55-value GAL list (the record names no maintainer, so the maintainer → GAL row does not apply) |

From the supplementary core-field set: `SCIENTIFIC_NAME` = Bombus terrestris (scientificName → exactMatch),
`TAXON_ID` = 30195 (scientificName → relatedMatch, lookup; here direct from the NCBITaxon termCode, whose `inDefinedTermSet` is NCBI Taxonomy),
`COMMON_NAME` = buff-tailed bumblebee (scientificName → relatedMatch, GenBank common name of taxon 30195),
`TITLE` = the record name (name → exactMatch), `DESCRIPTION` (description → exactMatch; disambiguatingDescription
→ broadMatch only when description is absent), and `alias` = DTOL-INS-0042 (identifier → narrowMatch). The alias is
valid only if the submitter designates it as the alias (P6 never routes an untyped identifier; the submitter's designation is the exception; *assumed for this example*) and it is unique in their Webin account (*assumed*; not checked here).

## What the submitter still has to supply

- **Mandatory fields:** none missing for this record. All 10 mandatory ERC000053 fields come from the mapping
  (organism part, lifestage, project name, collected_by, collection date, region and locality, habitat, sex,
  country and/or sea, collecting institution).
- **Recommended:** `specimen_voucher` is missing. The record's own `identifier`/`alternateIdentifier` identify the
  sample itself, and it has no confirmed link to a voucher specimen (`isRelatedTo`, 1.5.1), so the submitter supplies
  it, or the record carries it as an `additionalProperty` with `name` "specimen_voucher" (`protocol/conventions.md`).
- **Optional:** tolid, specimen_id and GAL_sample_id *do* have conditional rows (typed `identifier`/
  `alternateIdentifier` PropertyValues with the matching `propertyID` and a stated issuer, P6); this record carries
  none, so they stay empty.
  identified_by, identifier_affiliation, barcoding center, sample coordinator, sample symbiont of, the proxy
  fields, symbiont, bio_material and the start/end coordinates
  have conditional rows from 1.5.0/1.5.1 (a confirmed role or relation, or a GeoShape
  line; see the marine example below); this record has none of those, so they stay empty. Its place is one point,
  which has no start or end, so if the sampling had a start and an end the submitter supplies the four Start/End
  values (P11). depth has no BioSchemas source (`external`).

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
- country and/or sea: **submitter input**; "near Oxford" names no country on the INSDC list, and there are no coordinates for a reverse-geocoding fallback.
- collecting institution (mandatory): **missing**, because the collector has no affiliation. The submitter must supply it.
- region and locality (mandatory): "near Oxford" names neither a region nor a locality reliably, so it goes to the submitter (a gazetteer lookup is only a fallback branch and needs a place name it can resolve).

So the record cannot be submitted until the submitter provides the collecting institution, the country and the region/locality (or ENA missing-value terms where allowed).

## An ex-situ record and an unclear record (P5 routing)

**Ex situ.** A leaf is sampled on 2026-05-02 from a plant growing in a botanic garden. The garden's accession record
documents that this same plant was collected from the wild in 2019. The BioSchemas record says in `description`:
"Leaf sampled in the garden on 2026-05-02; the plant itself was collected from the wild at the place and in the habitat given below". It
gives `dateCollected` 2026-05-02, `locationOfOrigin` Place with `address` (PostalAddress: addressCountry "Madagascar", addressLocality "Ankarafantsika") and coordinates and
`environmentalSystem` "tropical dry forest".
- Both parts of the P5 "Earlier collection" gate hold for the location: ex-situ provenance (the plant is held in a
  botanic garden) and a documented earlier collection of this same plant, distinct from today's sampling.
- `dateCollected`: the record identifies it as the date of this sampling, so **collection date = 2026-05-02**.
- `locationOfOrigin`: documented as the place where this same plant was collected earlier, so it goes **only** to
  `original geographic location` ("Madagascar | Ankarafantsika") and the original latitude and longitude. The
  ordinary geographic location fields (country, region and locality are mandatory) must come from the submitter:
  the garden's location. Ordinary and original coordinates are never mixed.
- `environmentalSystem`: the `description` documents it as the habitat of the earlier wild collection site. ERC000053 has no original habitat field, so it goes nowhere,
  and the mandatory **habitat** of the garden comes from the submitter.
- `original collection date` (2019) is not in the record. This record supplies one `dateCollected` value (routed above, P5), so the submitter
  supplies it, or it stays empty (it is optional).

A founder's or parent's origin, such as the wild origin of a zoo animal's parents, would **not** qualify for
`original_*`. Those fields describe an earlier collection of the same specimen or of its source material. Nor would a
tissue subsample taken today from an insect caught in the wild last year: it has no ex-situ provenance, so the
`original_*` fields stay empty. A date and place the record identifies as today's sampling go to the ordinary
fields, and last year's capture values then go nowhere. An unlabelled value next to the documented capture values is
not the default: it is not identified as today's sampling. Only when the record identifies no value as today's
sampling do the values go to review, where the submitter says which values describe this sample's collection (P5
"Earlier, not ex situ"; test records R24 and R26). A value documented as another event altogether, such as an
earlier survey of the site, goes nowhere (P5 "Other event"; test record R33).

**Unclear.** A record with `locationOfOrigin` "native range: Western Ghats" and no other information points to
another event ("native range" is not a collection site), so none of the geographic location fields is filled. The
submitter is asked which event the place describes before it is used.

## A marine record: a line, a confirmed coordinator, a host (rows new in 1.5.0)

Invented for illustration. A symbiont sample from a net tow; the record gives the tow as a line and names a
maintainer; the submitter confirms that the tow ran from the first point to the last, that the maintainer coordinates the
sample, and that the linked sample is the host.

```json
{
  "@type": "BioSample",
  "dateCollected": "2026-07-03",
  "locationOfOrigin": {"@type": "Place", "name": "Tow 12, North Sea",
     "geo": {"@type": "GeoShape", "line": "54.1001,3.2002 54.1500,3.2600 54.2003,3.3004"}},
  "maintainer": {"@type": "Person", "name": "Bo Example",
                 "affiliation": {"@type": "Organization", "name": "Marine Station"}},
  "isRelatedTo": {"@type": "BioSample", "identifier": {"@type": "PropertyValue",
                  "propertyID": "INSDC sample accession", "value": "ERS0000001"}}
}
```

| ENA tag | Value | Row | Rule |
|---|---|---|---|
| Latitude Start / Longitude Start | 54.1001 / 3.2002 | locationOfOrigin → narrowMatch (joint) | first point of the one line; point order confirmed as the sampling order (P11) |
| Latitude End / Longitude End | 54.2003 / 3.3004 | locationOfOrigin → narrowMatch (joint) | last point of the same line |
| sample coordinator | Bo Example | maintainer → narrowMatch | role confirmed by the submitter (P10); one agent (P7) |
| sample coordinator affiliation | Marine Station | maintainer → narrowMatch | the same agent's affiliation.name |
| sample symbiont of | ERS0000001 | isRelatedTo → narrowMatch | host relation confirmed (one confirmation for both symbiont rows); the linked sample's accession, typed by its propertyID (P6); the regex checks only its form; that it is registered rests on the submitter's confirmation, not checked here |
| symbiont | Y | isRelatedTo → narrowMatch | this record is the symbiont in the confirmed relation |

The ordinary latitude/longitude get no value: the line is not one point. If the point order were not confirmed, all
four Start/End fields would go to the submitter (a reversed line would swap them). Without the submitter's confirmations the
coordinator, affiliation and host fields stay empty.

**Failing variants.** With `"geo": {"@type": "GeoShape", "polygon": "54.1,3.2 54.2,3.2 54.2,3.3 54.1,3.2"}` none of
the four Start/End fields is filled (an area has no start or end; P11). With two maintainers and no confirmation of
either as coordinator, both coordinator fields stay empty; with both confirmed, the submitter picks one, because the
fields are single-valued (P7).

