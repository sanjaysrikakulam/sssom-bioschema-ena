# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000053 (field-level crosswalk)

File: `bioschemas-biosample_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 93 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:exactMatch` 6, `skos:narrowMatch` 8

No-match rows: 50 unmapped source properties, 28 target fields without a source.

Target status counts: conditional 12, direct 2, external 22, gap 6

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional) | anatomicalStructure: anatomicalStructure -> its name/label as text ; only when the value is an AnatomicalStructure or DefinedTerm with a usable name; a URL is kept as text ; no partner |
| lifestage | mandatory | **conditional** | developmentalStage (narrowMatch, conditional) | developmentalStage: developmentalStage -> text or DefinedTerm label, mapped to the ERC000053 life-stage list ; only when the value names a life stage present in the 23 substantive list values; a quantitative age (QuantitativeValue) is not converted ; no partner |
| project name | mandatory | **direct** | studyTitle (exactMatch, direct), project (exactMatch, conditional) | studyTitle: studyTitle -> text, unchanged ; first precedence for project_name; the project ResearchProject.name row is the alternative ; alternative with bioschemastypesdraftshttp:project -> ERC000053:project_name (studyTitle first) / project: project.name (ResearchProject) -> text ; only when the ResearchProject has a name; the studyTitle row takes precedence ; alternative after bioschemastypesdraftshttp:studyTitle -> ERC000053:project_name |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector -> name (Person) or name (Organization) as text ; only when the Person/Organization has a name ; no partner |
| collection date | mandatory | **direct** | dateCollected (exactMatch, direct) | dateCollected: dateCollected (Date/DateTime) -> ISO 8601 date or date-time text, lexical form unchanged ; no condition ; no partner |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.latitude when it is a GeoCoordinates or Place, or locationOfOrigin.geo.latitude when it is a Place with geo ; only when a latitude is present ; no partner |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.longitude when it is a GeoCoordinates or Place, or locationOfOrigin.geo.longitude when it is a Place with geo ; only when a longitude is present ; no partner |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.address.addressRegion + locationOfOrigin.address.addressLocality (Place/PostalAddress), or a Text location that already names region and locality ; only when the location names both a region and a locality; coordinates alone do not qualify ; no partner |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem -> text; a DefinedTerm is written as its name/label, a URL is kept as text ; only when a text or label is available ; no partner |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex -> text; a DefinedTerm is written as its name/label, a URL is kept as text ; only when a text or label is available ; no partner |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.address.addressCountry (Place/PostalAddress) or locationOfOrigin.addressCountry (GeoCoordinates) -> a name in the ERC000053 country/sea list ; only when a country is present; map its name or code to the INSDC list ; no partner |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector.affiliation.name when collector is a Person; collector.name when collector is an Organization ; only when the Person has an affiliation or the collector is an Organization ; no partner |
| specimen_voucher | recommended | **external** | — | The physical specimen voucher ID is not recorded in BioSample. Submitter supplies. External. |

### Source properties without a target in `ena:ERC000053`

- **BioSample** (4): scientificName, anatomicalSystem, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (30): additionalProperty, alternateIdentifier, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, isRelatedTo, hasPart, isPartOf, citation, isControl
- **Thing** (11): additionalType, description, disambiguatingDescription, identifier, image, mainEntityOfPage, name, potentialAction, sameAs, subjectOf, url

Optional fields (29): conditional 2, external 21, gap 6

## Worked example

See `worked_example.md` (next to this report).
