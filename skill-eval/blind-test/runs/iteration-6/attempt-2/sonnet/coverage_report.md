# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000053

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 89 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 6, `skos:narrowMatch` 28

No-match rows: 45 unmapped source properties, 7 target fields without a source.

Target status counts: conditional 34, direct 1, external 7

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional) | anatomicalStructure: anatomicalStructure (AnatomicalStructure\|URL\|DefinedTerm) -> name/label ; precedence: this row first, anatomicalSystem second / anatomicalSystem: anatomicalSystem (AnatomicalSystem\|URL\|DefinedTerm) -> name/label ; only if no anatomicalStructure value exists; precedence second |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage (Text\|QuantitativeValue\|DefinedTerm) -> text/label -> one of the 23 lifestage values ; a QuantitativeValue (an age number) gives no life stage unless the submitter supplies the class |
| project name | mandatory | **conditional** | project (exactMatch, conditional) | project: project (ResearchProject) -> ResearchProject.name ; ResearchProject definition pinned |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector (Person\|Organization) -> its name (Person.name / Organization.name) |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected (Date\|DateTime) -> ISO 8601 text ; default field; routing: goes to original_collection_date instead only under convention C4 (protocol/conventions.md), never to both |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin -> GeoCoordinates.latitude (or Place.latitude, or Place.geo -> GeoCoordinates.latitude) ; joint with the geographic_location_longitude row (one point), DD / WGS84 ; not used when the value feeds the original_* rows (C4) or the start/end rows |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin -> GeoCoordinates.longitude (or Place.longitude, or Place.geo -> GeoCoordinates.longitude) ; joint with the geographic_location_latitude row ; same routing note |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin -> Place.address (PostalAddress.addressRegion, addressLocality) written 'region, locality'; else Place.name; else the Text value as given ; precedence: address parts, then Place.name, then Text ; a GeoCoordinates-only value gives nothing here |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem (Text\|URL\|DefinedTerm) -> text; a DefinedTerm or URL -> its name/label (EnvO term preferred) |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex (Text\|URL\|DefinedTerm) -> text; object -> its name/label |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin -> Place.address -> PostalAddress.addressCountry (Country\|Text -> its name) or GeoCoordinates.addressCountry ; value must be an INSDC country/sea name from the list in the ERC000053 XML (294 values) ; precedence: Place.address, then GeoCoordinates |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector -> Person.affiliation -> Organization.name (+ Organization.address as text) ; if the collector is an Organization: that Organization's name and address ; Person/Organization/PostalAddress definitions pinned |
| specimen_voucher | recommended | **conditional** | identifier (narrowMatch, conditional) | identifier: identifier -> PropertyValue with propertyID 'specimen_voucher' -> value (project convention C1, protocol/conventions.md: kind, issuer, referent stated) |

### Source properties without a target in `ena:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (28): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyTitle, studyID, sampleAvailability, hasPart, isPartOf, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 21, direct 1, external 7

## Worked example

See `worked_example.md` (next to this report).
