# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA ERC000053

File: `bioschemas-biosample_to_ena-ERC000053.sssom.tsv` (next to its set config) · version 0.1.0 · 91 rows

Positive rows per predicate: `skos:closeMatch` 1, `skos:exactMatch` 8, `skos:narrowMatch` 15

No-match rows: 48 unmapped source properties, 19 target fields without a source.

Target status counts: conditional 20, direct 3, external 19

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (exactMatch, conditional) | anatomicalStructure: anatomicalStructure (AnatomicalStructure, DefinedTerm or URL) -> its name or label -> organism_part |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage (Text or DefinedTerm label) -> the matching value from the checklist's 23-value lifestage list; values with no match are not transferred |
| project name | mandatory | **direct** | studyTitle (exactMatch, direct), project (narrowMatch, conditional) | studyTitle: studyTitle (Text) -> project_name; first choice for project_name, ahead of project.name / project: project.name (ResearchProject) -> project_name; only when the project is the one within which sequencing was organized, or no separate sequencing project is given; lower precedence than studyTitle |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector (Person/Organization) -> its name -> collected_by; several collectors are pooled into the target's single value |
| collection date | mandatory | **direct** | dateCollected (exactMatch, direct) | dateCollected: dateCollected (Date/DateTime) -> ISO 8601 date or date-time text accepted by collection_date |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin.latitude, or locationOfOrigin.geo.latitude for a Place -> decimal degrees; only when the location is the ordinary collection site and a structured coordinate is present; joint with geographic_location_longitude (protocol/conventions.md C1) |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin.longitude, or locationOfOrigin.geo.longitude for a Place -> decimal degrees; only when the location is the ordinary collection site and a structured coordinate is present; joint with geographic_location_latitude (protocol/conventions.md C1) |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (exactMatch, conditional) | locationOfOrigin: locationOfOrigin (Place written as its name, or address.addressRegion followed by address.addressLocality; Text copied) -> region and locality; only when no earlier collection elsewhere is documented, otherwise the original_geographic_location row applies (protocol/conventions.md C1) |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem (Text, or DefinedTerm/URL written as its label) -> habitat text; ENVO terms are kept as their labels |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex -> the same text; a DefinedTerm or URL is written as its label -> sex |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.address.addressCountry (Place/PostalAddress) -> the matching INSDC country or sea name from the checklist's 294-value list; only when a structured country is present and the ordinary collection event applies (protocol/conventions.md C1, C5) |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector.affiliation.name for a Person collector, or collector.name for an Organization collector -> the institution name, with its address where available; only when the collector is an organization or the person's affiliation is given (protocol/conventions.md C2) |
| specimen_voucher | recommended | **external** | — | Needs the voucher identifier of the physical specimen from the collection database, not this sample record's identifier; BioSample has no specimen-voucher field. |

### Source properties without a target in `ena-checklist:ERC000053`

- **BioSample** (4): scientificName, anatomicalSystem, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (29): additionalProperty, alternateIdentifier, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, hasPart, isPartOf, citation, isControl
- **Thing** (10): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, sameAs, subjectOf, url

Optional fields (29): conditional 10, direct 1, external 18

## Worked example

See `worked_example.md` (next to this report).
