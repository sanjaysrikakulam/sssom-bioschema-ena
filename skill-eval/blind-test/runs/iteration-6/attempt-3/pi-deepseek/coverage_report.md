# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000053 (Tree of Life)

File: `bioschemas-biosample-0.2draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.3 · 92 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:closeMatch` 4, `skos:exactMatch` 5, `skos:narrowMatch` 8

No-match rows: 47 unmapped source properties, 27 target fields without a source.

Target status counts: conditional 12, direct 3, external 23, gap 4

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (narrowMatch, conditional) | anatomicalStructure: anatomicalStructure -> organism part text: a DefinedTerm or AnatomicalStructure value is written as its name (or termCode), a URL as its text ; alternative: this row takes precedence over the anatomicalSystem row for the same target / anatomicalSystem: anatomicalSystem -> organism part text, written as its name/label ; alternative: second, after the anatomicalStructure row |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage -> lifestage: match the value against the target's 23-value list (adult, egg, embryo, gametophyte, juvenile, larva, ...); a QuantitativeValue is written as its value |
| project name | mandatory | **conditional** | project (narrowMatch, conditional), studyTitle (closeMatch, conditional) | project: project.name (ResearchProject) -> project name text ; alternative: first, ahead of the studyTitle row / studyTitle: studyTitle -> project name text ; alternative: second, after the project.name row |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector -> collected_by as the person's or organisation's name |
| collection date | mandatory | **direct** | dateCollected (exactMatch, direct) | dateCollected: dateCollected -> collection date as ISO 8601 text (the target regex accepts year, year-month, date and date-time forms, with an optional time zone) |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin.latitude (a GeoCoordinates value, or a Place's latitude or geo.latitude) -> decimal degrees, WGS 84 ; joint with the geographic_location_longitude row: one coordinate pair taken from the same location value, and ENA needs both |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin.longitude (a GeoCoordinates value, or a Place's longitude or geo.longitude) -> decimal degrees, WGS 84 ; joint with the geographic_location_latitude row: one coordinate pair taken from the same location value, and ENA needs both |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.address.addressRegion followed by locationOfOrigin.address.addressLocality (PostalAddress) -> 'region, locality' text in that order |
| habitat | mandatory | **direct** | environmentalSystem (exactMatch, direct) | environmentalSystem: environmentalSystem -> habitat text (an ENVO term IRI written as its label, or the text description as given) |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex -> sex text: a DefinedTerm or URL value is written as its label or text |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.address.addressCountry (or locationOfOrigin.addressCountry; a Country object written as its name, or the ISO 3166 code) -> an INSDC country or sea name from the target's 294-value list |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector -> collecting institution: for a Person, collector.affiliation (Organization) written as its name and address; for an Organization, its own name and address ; the target's format is 'Institute Name, Institute Address' |
| specimen_voucher | recommended | **external** | — | Candidates: identifier, alternateIdentifier, if the record's identifier happens to be a collection catalogue number (institution:collection:voucher). Nothing in the source says so - no type label or namespace - so no selector exists. Supplied by the collection's catalogue. |

### Source properties without a target in `ena-checklist:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (29): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, isRelatedTo, hasPart, isPartOf, citation, isControl
- **Thing** (10): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, sameAs, subjectOf, url

Optional fields (29): conditional 2, direct 1, external 22, gap 4

## Worked example

See `worked_example.md` (next to this report).
