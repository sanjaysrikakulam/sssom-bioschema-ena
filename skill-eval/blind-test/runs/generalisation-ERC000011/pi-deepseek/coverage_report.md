# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000011

File: `bioschemas-biosample-0.2_to_ena-ERC000011.sssom.tsv` (next to its set config) · version 0.1.0 · 81 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:exactMatch` 4, `skos:narrowMatch` 7

No-match rows: 51 unmapped source properties, 18 target fields without a source.

Target status counts: conditional 12, external 18

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected (Date \| DateTime) -> an ISO 8601 date or date-time text; a single Date or DateTime stays a single value |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin (Place \| GeoCoordinates \| Text) -> Place.address.addressCountry or GeoCoordinates.addressCountry, written as the country name and matched to the INSDC country list ; only when a country component is present; a Country object is written as its name |

### Source properties without a target in `ena:ERC000011`

- **BioSample** (3): scientificName, anatomicalSystem, associatedPhenotype
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (32): additionalProperty, alternateIdentifier, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contactPoint, collectionMethod, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, project, conditionsOfAccess, ethics, studyTitle, studyID, sampleAvailability, isRelatedTo, hasPart, isPartOf, citation, isControl
- **Thing** (11): additionalType, description, disambiguatingDescription, identifier, image, mainEntityOfPage, name, potentialAction, sameAs, subjectOf, url

Optional fields (28): conditional 10, external 18

## Worked example

See `worked_example.md` (next to this report).
