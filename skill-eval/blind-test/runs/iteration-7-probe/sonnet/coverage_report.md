# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000053 (Tree of Life Checklist)

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 97 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 5, `skos:narrowMatch` 43, `skos:relatedMatch` 1

No-match rows: 41 unmapped source properties, 4 target fields without a source.

Target status counts: conditional 35, direct 2, external 4, lookup 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional) | anatomicalStructure: anatomicalStructure -> AnatomicalStructure.name \| DefinedTerm.name \| URL label ; precedence 1 over anatomicalSystem; values that are cells are filtered (target excludes cells) / anatomicalSystem: anatomicalSystem -> AnatomicalSystem.name \| DefinedTerm.name \| URL label ; used only when anatomicalStructure is absent (precedence 2) |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage -> Text \| DefinedTerm.name matched to the 23-value lifestage list ; a QuantitativeValue (an age) has no stage and feeds nothing unless the submitter names the stage |
| project name | mandatory | **conditional** | project (exactMatch, conditional), studyTitle (relatedMatch, conditional) | project: project (ResearchProject) -> ResearchProject.name ; pooled with the studyTitle row (target is multiple) / studyTitle: studyTitle -> Text ; pooled with the project row, as a further project name; only if the study is the project within which the sequencing was organized |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector (Person \| Organization) -> name (Person.name \| Organization.name) |
| collection date | mandatory | **direct** | dateCollected (exactMatch, direct) | dateCollected: dateCollected (Date \| DateTime) -> ISO 8601 text, right-truncated or interval ; default event: the sampling of this sample |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin (GeoCoordinates \| Place) -> GeoCoordinates.latitude (directly, or via Place.geo \| Place.latitude) -> decimal degrees WGS 84 ; joint with the geographic_location_longitude row (a point has both or neither) ; default event (conventions C4, C6) |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin (GeoCoordinates \| Place) -> GeoCoordinates.longitude (directly, or via Place.geo \| Place.longitude) -> decimal degrees WGS 84 ; joint with the geographic_location_latitude row ; default event (C4, C6) |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin (GeoCoordinates \| Place) -> precedence 1: Place.address -> PostalAddress.addressRegion then addressLocality, written "region, locality"; precedence 2: Place.name; precedence 3: a Text value taken as written, only when it names a region and locality and not coordinates (the submitter confirms) ; one value is chosen by this precedence |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem -> Text \| DefinedTerm.name \| URL label (EnvO term where possible) |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex -> Text (a DefinedTerm is written as its name; a URL needs a label from the submitter) ; check: the value describes the individual the sample was obtained from |
| geographic location (country and/or sea) | mandatory | **lookup** | locationOfOrigin (narrowMatch, lookup) | locationOfOrigin: locationOfOrigin (GeoCoordinates \| Place) -> precedence 1: Place.address -> PostalAddress.addressCountry (Country.name or Text); precedence 2: GeoCoordinates.addressCountry; then -> INSDC country/sea name via a code/name list |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector (Person) -> Person.affiliation -> Organization.name, with Organization.address (PostalAddress) as "Institute Name, Institute Address" ; same collector agent as the collected_by row |
| specimen_voucher | recommended | **conditional** | identifier (narrowMatch, conditional), alternateIdentifier (narrowMatch, conditional) | identifier: identifier -> only the PropertyValue whose propertyID = "specimen_voucher" (key contract C1) -> PropertyValue.value ; precedence 1: identifier first, then alternateIdentifier ; the voucher form institution_code:collection_code:id is the target's own rule / alternateIdentifier: alternateIdentifier -> only the PropertyValue whose propertyID = "specimen_voucher" (key contract C1) -> PropertyValue.value ; precedence 2: identifier first, then alternateIdentifier ; the voucher form institution_code:collection_code:id is the target's own rule |

### Source properties without a target in `ena:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (24): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 24, direct 1, external 4

## Worked example

See `worked_example.md` (next to this report).
