# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000053

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.2 · 90 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:closeMatch` 1, `skos:exactMatch` 7, `skos:narrowMatch` 9

No-match rows: 47 unmapped source properties, 25 target fields without a source.

Target status counts: conditional 14, direct 3, external 25

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional) | anatomicalStructure: bioschemastypesdrafts:anatomicalStructure -> organ/tissue name ; write a DefinedTerm or URL as its label ; the value must be the part/tissue the sample came from, not an anatomical system or a cell line ; target organism_part also admits organismal substance |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: bioschemastypesdrafts:developmentalStage -> stage label ; map to the 23-value ERC000053 lifestage list; an age (QuantitativeValue) must be assigned to a stage class ; the value must be the stage at collection |
| project name | mandatory | **direct** | studyTitle (exactMatch, direct), project (exactMatch, conditional) | studyTitle: bioschemastypesdraftshttp:studyTitle -> text ; precedence 2: use when project.name is absent; if both are present and differ, both may be emitted because project_name is multiple-valued ; combine with the project row / project: bioschemastypesdraftshttp:project -> ResearchProject.name ; write the project object as its name ; precedence 1: use project.name when present, else studyTitle; if both are present and differ, both may be emitted because project_name is multiple-valued |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: bioschemastypesdraftshttp:collector -> Person/Organization name ; write the agent as its name ; the agent must be the collector, not the submitter or maintainer |
| collection date | mandatory | **direct** | dateCollected (exactMatch, direct) | dateCollected: bioschemastypesdraftshttp:dateCollected -> ISO 8601 text ; write Date/DateTime as ISO 8601; the target also accepts right-truncated values ; the date must be the collection date, not dateCreated or dateProcessed |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: bioschemastypesdraftshttp:locationOfOrigin -> Place.latitude or GeoCoordinates.latitude ; decimal degrees, WGS 84 ; only when the location carries a coordinate; a text-only location feeds nothing ; do not use for the start/end fields |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: bioschemastypesdraftshttp:locationOfOrigin -> Place.longitude or GeoCoordinates.longitude ; decimal degrees, WGS 84 ; only when the location carries a coordinate; a text-only location feeds nothing ; do not use for the start/end fields |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: bioschemastypesdraftshttp:locationOfOrigin -> Place.address.addressRegion + addressLocality (or GeoCoordinates.address) ; join region then locality; else use the place name/text if it already states region and locality ; only when region and locality are available |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: bioschemastypesdraftshttp:environmentalSystem -> text/DefinedTerm label ; write a DefinedTerm or URL as its label; both recommend ENVO ; the value must describe the habitat where the sample was collected |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: bioschemastypesdrafts:sex -> text ; write a DefinedTerm or URL as its name/label ; the value must state biological sex, not gender or a free-text note |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: bioschemastypesdraftshttp:locationOfOrigin -> Place.address.addressCountry or GeoCoordinates.addressCountry ; take Country.name or the country text; match to the 294-value INSDC country/sea list (a 2-letter code is resolved through that list) ; only when the location carries a country |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: bioschemastypesdraftshttp:collector -> Person.affiliation (Organization.name + address) or, when the collector is an Organization, Organization.name + address ; format 'Institute Name, Institute Address' ; only when the collector is a Person with an affiliation or an Organization collector |
| specimen_voucher | recommended | **external** | — | Voucher identifier for the remaining specimen; BioSample has no voucher field. The submitter or collection must supply it. |

### Source properties without a target in `ena:ERC000053`

- **BioSample** (4): scientificName, anatomicalSystem, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (28): additionalProperty, alternateIdentifier, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, hasPart, citation, isControl
- **Thing** (10): additionalType, description, disambiguatingDescription, identifier, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 4, direct 1, external 24

## Worked example

See `worked_example.md` (next to this report).
