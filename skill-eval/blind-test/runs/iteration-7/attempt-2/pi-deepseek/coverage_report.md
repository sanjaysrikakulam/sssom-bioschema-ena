# Coverage report

## BioSchemas BioSample (0.2-DRAFT) to ENA sample checklist ERC000053 (Tree of Life Checklist)

File: `BioSample_v0.2-DRAFT_to_ERC000053.sssom.tsv` (next to its set config) · version 0.1.0 · 86 rows

Positive rows per predicate: `skos:closeMatch` 1, `skos:exactMatch` 7, `skos:narrowMatch` 22

No-match rows: 43 unmapped source properties, 13 target fields without a source.

Target status counts: conditional 28, external 13, lookup 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (exactMatch, conditional) | anatomicalStructure: anatomicalStructure (AnatomicalStructure or URL or DefinedTerm) -> organism_part ; write an AnatomicalStructure object as its name or label; a URL or DefinedTerm as its preferred term label ; only the organ or tissue the sample was taken from |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage (Text or QuantitativeValue or DefinedTerm) -> lifestage ; map the stage name to one of the 23 allowed values of the target list ; only where the stage can be expressed as one of that list (adult, egg, embryo, juvenile, larva, pupa, ...); a QuantitativeValue age does not select a value by itself |
| project name | mandatory | **conditional** | project (exactMatch, conditional), studyTitle (exactMatch, conditional) | project: project (ResearchProject) -> ResearchProject.name ; write the project object as its name ; precedence: this row first, then the studyTitle row / studyTitle: studyTitle (Text) -> project_name ; copy the text ; precedence: after the project.name row, only when the project has no name |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector (Person or Organization) -> collected_by ; write the agent as its name (Person.name or Organization.name) ; no condition beyond the name conversion |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected (Date or DateTime) -> ISO 8601 date or interval text ; event routing: the ordinary collection date unless the record or submitter documents an earlier original collection ; partner row: the earlier-event row for original_collection_date (never both) |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin -> GeoCoordinates.latitude or Place.latitude ; copy the decimal-degree value (WGS 84) ; event routing as for collection_date: the ordinary field unless an earlier original location is documented |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin -> GeoCoordinates.longitude or Place.longitude ; copy the decimal-degree value (WGS 84) ; event routing as for collection_date: the ordinary field unless an earlier original location is documented |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin -> Place.name or Place.address or GeoCoordinates.address (PostalAddress or Text) or the Text value ; write the region followed by the locality ; event routing as for collection_date |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem (Text or URL or DefinedTerm) -> habitat ; copy the text; write a DefinedTerm or URL as its label (an ENVO term name is preferred) ; no condition beyond the label conversion |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex (Text or URL or DefinedTerm) -> sex ; copy a Text value; write a DefinedTerm or URL as its preferred term or label |
| geographic location (country and/or sea) | mandatory | **lookup** | locationOfOrigin (narrowMatch, lookup) | locationOfOrigin: locationOfOrigin -> Place.addressCountry or GeoCoordinates.addressCountry (Country or Text) ; take the country component and resolve it to the INSDC country or sea name (for example an ISO 3166 code to the list name) ; event routing as for collection_date |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector -> (Person.affiliation or the Organization itself) -> Organization.name and address ; write 'Institute Name, Institute Address' ; only when the collector is a Person with an affiliation or an Organization |
| specimen_voucher | recommended | **conditional** | identifier (narrowMatch, conditional) | identifier: identifier -> specimen_voucher ; take the value whose PropertyValue.propertyID is 'specimen_voucher', or the identifier the submitter designates as the collection voucher number; keep the institution_code:collection_code:voucher_id form ; key contract in protocol/conventions.md C1 |

### Source properties without a target in `ena:ERC000053`

- **BioSample** (4): scientificName, anatomicalSystem, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (25): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, hasPart, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 16, external 13

## Worked example

See `worked_example.md` (next to this report).
