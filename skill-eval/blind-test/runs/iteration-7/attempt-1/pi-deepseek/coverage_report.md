# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA ERC000053 (Tree of Life Checklist)

File: `bioschemas-biosample_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 88 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:closeMatch` 1, `skos:exactMatch` 7, `skos:narrowMatch` 12

No-match rows: 45 unmapped source properties, 22 target fields without a source.

Target status counts: conditional 12, direct 6, external 22, lookup 2

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **direct** | anatomicalStructure (broadMatch, direct) | anatomicalStructure: anatomicalStructure (an AnatomicalStructure written as its name, or the text value) -> organism part. Whole value, copied as text. |
| lifestage | mandatory | **lookup** | developmentalStage (closeMatch, lookup) | developmentalStage: developmentalStage (Text, or a DefinedTerm written as its label) -> lifestage. Map the value to the checklist's 23-value list. |
| project name | mandatory | **direct** | project (exactMatch, conditional), studyTitle (exactMatch, direct) | project: project (a ResearchProject written as its name) -> project name. Whole project object re-encoded as its name. ; alternative with the studyTitle row: this row has precedence; studyTitle is used only when the project has no name. / studyTitle: studyTitle (Text) -> project name. Whole value, copied as text. ; alternative: used only when the project row yields no name (precedence: project, then studyTitle). |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector (a Person or Organization written as its name) -> collected_by. Whole value. |
| collection date | mandatory | **direct** | dateCollected (exactMatch, direct) | dateCollected: dateCollected (Date or DateTime) -> collection date. Write the value as ISO 8601 text. |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin.geo.latitude (Place.geo -> GeoCoordinates.latitude; a bare GeoCoordinates is the same) -> geographic location (latitude), in decimal degrees. ; joint with the longitude row: both come from the same GeoCoordinates, or neither is written. |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin.geo.longitude (Place.geo -> GeoCoordinates.longitude) -> geographic location (longitude), in decimal degrees. ; joint with the latitude row: both come from the same GeoCoordinates, or neither is written. |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.address.addressRegion + addressLocality (Place.address -> PostalAddress) -> geographic location (region and locality), joined in that order. |
| habitat | mandatory | **direct** | environmentalSystem (exactMatch, direct) | environmentalSystem: environmentalSystem (Text, or a DefinedTerm/URL written as its label) -> habitat. Whole value. |
| sex | mandatory | **direct** | sex (exactMatch, direct) | sex: sex (Text, or a DefinedTerm/URL written as its label) -> sex. Whole value, copied as text. |
| geographic location (country and/or sea) | mandatory | **lookup** | locationOfOrigin (narrowMatch, lookup) | locationOfOrigin: locationOfOrigin.address.addressCountry (Place.address -> PostalAddress.addressCountry; a Country object written as its name) -> geographic location (country and/or sea). Map the country name to the checklist's INSDC country list (294 values). |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector -> collecting institution. Use collector.name when the collector is an Organization, collector.affiliation.name when it is a Person. Each target takes its own value, so this row is not joint with the collected_by row. |
| specimen_voucher | recommended | **external** | — | External: the voucher specimen's collection identifier (institution_code:collection_code:voucher_id), issued by the holding collection for a linked object. Recommended, so the submitter should supply it; this record's own identifiers must not feed it (rubric, Linked items). |

### Source properties without a target in `ena:ERC000053`

- **BioSample** (4): scientificName, anatomicalSystem, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (27): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, isRelatedTo, hasPart, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 7, direct 1, external 21

## Worked example

See `worked_example.md` (next to this report).
