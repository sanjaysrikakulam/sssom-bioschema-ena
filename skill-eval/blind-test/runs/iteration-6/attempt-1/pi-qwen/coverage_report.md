# Coverage report

## BioSample 0.2-DRAFT (BioSchemas) to ENA ERC000053 Tree of Life Checklist

File: `biosamples-0.2-DRAFT_to_ERC000053.sssom.tsv` (next to its set config) · version 0.1.0 · 93 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:closeMatch` 1, `skos:exactMatch` 7, `skos:narrowMatch` 13

No-match rows: 46 unmapped source properties, 25 target fields without a source.

Target status counts: conditional 12, direct 5, external 25

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **direct** | anatomicalSystem (broadMatch, conditional), anatomicalStructure (exactMatch, direct) | anatomicalSystem: anatomicalSystem -> the organism part value ; conversion: the system, written as its name/label when given as AnatomicalSystem/DefinedTerm ; confirm the record or submitter states the collected part is the system itself (an organ-level value stays out of this row) / anatomicalStructure: anatomicalStructure -> the organism part value ; conversion: the organ or tissue, written as its name/label when given as AnatomicalStructure/DefinedTerm |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage -> the lifestage value ; conversion: the stage/age, mapped onto the 23 allowed lifestage values |
| project name | mandatory | **conditional** | project (exactMatch, conditional) | project: project.name -> the project name value ; conversion: the ResearchProject written as its name/label ; confirm the name is the project 'within which the sequencing was organized' |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector -> the collected by value ; conversion: the collector agent written as its name |
| collection date | mandatory | **direct** | dateCollected (exactMatch, direct) | dateCollected: dateCollected -> the collection date value ; conversion: Date/DateTime re-encoded as right-truncated ISO 8601 text |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin -> the latitude value ; conversion: the latitude taken from the GeoCoordinates value, as decimal degrees (WGS 84) text ; confirm the value is the location of the collection event (default event) |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin -> the longitude value ; conversion: the longitude taken from the GeoCoordinates value, as decimal degrees (WGS 84) text ; confirm the value is the location of the collection event (default event) |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin -> the region and locality value ; conversion: the place written as 'region name followed by locality name' (its Text value as-is) ; confirm the value is the location of the collection event (default event); if the specimen is from a zoo/culture collection and the value is its known origin elsewhere, it goes to the original_geographic_location row instead |
| habitat | mandatory | **direct** | environmentalSystem (exactMatch, direct) | environmentalSystem: environmentalSystem -> the habitat value ; conversion: the habitat category/description, written as its name/label when given as DefinedTerm/URL |
| sex | mandatory | **direct** | sex (exactMatch, direct) | sex: sex -> the sex value ; conversion: the sex of the individual, as text/label |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin -> the country/sea value ; conversion: the country (or sea) name taken from the Place, PostalAddress or Text value ; confirm the value is the country/sea of the collection event (default event) and it is in the INSDC country list (294 values) |
| collecting institution | mandatory | **external** | — | No source property records the institution of the collector: collector is a Person or Organization without a component naming the collector's institution, and the target requires the format 'Institute Name, Institute Address'. No selector is asserted; the value comes from the submitter. |
| specimen_voucher | recommended | **external** | — | Identifiers of the remaining physical specimen, in the INSDC biocollections form (recommended field); no source property records them. The values originate in curated collections (another system). Candidate carrier (no selector asserted): additionalProperty. |

### Source properties without a target in `ERC000053:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (27): additionalProperty, alternateIdentifier, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, experimentalPurpose, funding, conditionsOfAccess, ethics, studyTitle, studyID, sampleAvailability, citation, isControl
- **Thing** (11): additionalType, description, disambiguatingDescription, identifier, image, mainEntityOfPage, name, potentialAction, sameAs, subjectOf, url

Optional fields (29): conditional 5, direct 1, external 23

## Worked example

See `worked_example.md` (next to this report).
