# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA ERC000011

File: `biosample-0.2-draft_to_erc000011.sssom.tsv` (next to its set config) · version 0.1.0 · 83 rows

Positive rows per predicate: `skos:broadMatch` 3, `skos:closeMatch` 1, `skos:exactMatch` 3, `skos:narrowMatch` 33

No-match rows: 42 unmapped source properties, 1 target field without a source.

Target status counts: conditional 29, external 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected → ISO collection date or date-time text |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin (Place or GeoCoordinates).address.addressCountry, GeoCoordinates.addressCountry, Place.geo (GeoCoordinates or GeoShape).addressCountry or .address.addressCountry, or Place.containedInPlace chain → country/sea label ; explicitly identified country/sea in the collection-place name or origin text |

### Source properties without a target in `enachecklist:ERC000011`

- **BioChemEntity** (4): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation
- **Sample** (27): additionalProperty, alternateIdentifier, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contactPoint, collectionMethod, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleStorageTemperature, experimentalPurpose, funding, project, conditionsOfAccess, ethics, studyTitle, studyID, sampleAvailability, citation, isControl
- **Thing** (11): additionalType, description, disambiguatingDescription, identifier, image, mainEntityOfPage, name, potentialAction, sameAs, subjectOf, url

Optional fields (28): conditional 27, external 1

### Optional target fields

| Field | Status | Source properties or external provider |
|---|---|---|
| cell_type | conditional | cellType |
| dev_stage | conditional | developmentalStage |
| germline | external | The submitter or specimen assay annotation supplies evidence of unrearranged inherited material. cellType classifies cell source, associatedPhenotype records expressed characteristics, and sampleState describes composition or condition. None establishes rearrangement history. An arbitrary additionalProperty key would carry the claim as transport only. |
| tissue_lib | conditional | isRelatedTo, isPartOf |
| tissue_type | conditional | anatomicalStructure |
| isolation_source | conditional | anatomicalSystem, anatomicalStructure, locationOfOrigin, environmentalSystem |
| lat_lon | conditional | locationOfOrigin |
| collected_by | conditional | collector |
| geographic location (region and locality) | conditional | locationOfOrigin |
| identified_by | conditional | contributor |
| environmental_sample | conditional | sampleType, sampleProcess |
| mating_type | conditional | associatedPhenotype |
| sex | conditional | sex |
| lab_host | conditional | taxonomicRange |
| host scientific name | conditional | taxonomicRange |
| bio_material | conditional | isRelatedTo, isPartOf |
| culture_collection | conditional | isRelatedTo, isPartOf |
| specimen_voucher | conditional | isRelatedTo, hasPart |
| cultivar | conditional | taxonomicRange |
| ecotype | conditional | taxonomicRange |
| isolate | conditional | isRelatedTo, isPartOf |
| sub_species | conditional | scientificName, taxonomicRange |
| variety | conditional | scientificName, taxonomicRange |
| sub_strain | conditional | taxonomicRange |
| cell_line | conditional | cellType |
| serotype | conditional | associatedPhenotype |
| serovar | conditional | associatedPhenotype |
| strain | conditional | taxonomicRange |

## Worked example

See `worked_example.md` (next to this report).
