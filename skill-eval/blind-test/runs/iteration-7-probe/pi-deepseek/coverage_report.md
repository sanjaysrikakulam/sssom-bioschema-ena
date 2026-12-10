# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA ERC000053 (Tree of Life Checklist)

File: `bioschemas-biosample_to_ena-ERC000053.sssom.tsv` (next to its set config) · version 0.1.0 · 89 rows

Positive rows per predicate: `skos:closeMatch` 1, `skos:exactMatch` 9, `skos:narrowMatch` 20

No-match rows: 43 unmapped source properties, 16 target fields without a source.

Target status counts: conditional 25, direct 1, external 16

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (exactMatch, conditional) | anatomicalStructure: anatomicalStructure -> organism_part ; write the AnatomicalStructure (or DefinedTerm) as its name, or keep the URL when only a URL is given ; condition: the object has a name/label; a value that names a cell is not used because the target excludes cells |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage -> lifestage ; take the stage/age text (or a DefinedTerm's name) and choose the matching ERC000053 lifestage value ; condition: the value names one of the 23 allowed classes (adult, egg, embryo, juvenile, larva, ...); a value with no class (e.g. an age in days) has no target value |
| project name | mandatory | **conditional** | project (exactMatch, conditional), studyTitle (exactMatch, conditional) | project: project (ResearchProject) -> project_name ; write the ResearchProject as its name ; condition: the project object has a name; precedence: this row first, studyTitle is the fallback / studyTitle: studyTitle -> project_name ; copy the title text ; condition: the study is the project within which the sequencing was organized; precedence: project.name first, this title as the fallback |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector -> collected_by ; write the Person or Organization as its name, or keep the URL when only a URL is given ; condition: the object has a name |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected -> collection_date ; write the Date/DateTime as ISO 8601 text (the target allows right-truncated dates) ; default route: this ordinary field unless the record shows the value is the original collection event of a zoo/botanic-garden/culture-collection specimen, in which case it goes to original_collection_date instead (protocol/conventions.md C1) |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin (GeoCoordinates) or locationOfOrigin (Place).geo (GeoCoordinates) -> geographic_location_latitude ; take the latitude number and write it in decimal degrees (WGS 84 is already the schema.org convention) ; condition: the location is a GeoCoordinates/Place with a latitude; an area (GeoShape) or free text has no single latitude; default route: the ordinary field (the original_* row applies only to a held specimen's earlier origin) |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin (GeoCoordinates) or locationOfOrigin (Place).geo (GeoCoordinates) -> geographic_location_longitude ; take the longitude number and write it in decimal degrees (WGS 84 is already the schema.org convention) ; condition: the location is a GeoCoordinates/Place with a longitude; an area (GeoShape) or free text has no single longitude; default route: the ordinary field |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin (Place).address (PostalAddress) -> geographic_location_region_and_locality ; take addressRegion followed by addressLocality (join as 'region, locality'); when locationOfOrigin is Text, use the place description as the region/locality text ; condition: a Place has a postal address, or the text names a region and a locality; default route: the ordinary field |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem -> habitat ; write the value as text; a DefinedTerm is written as its name/term and a URL is kept ; condition: a DefinedTerm/URL value must have a label; ENVO is the preferred vocabulary on both sides |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex -> sex ; copy the value; a DefinedTerm or URL is written as its label/name ; condition: a DefinedTerm/URL value must have a label; the target declares no value list |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin (Place).address.addressCountry -> geographic_location_country_andor_sea ; take the country/sea and match it to one of the 294 INSDC names (an ISO code is converted to its name); when locationOfOrigin is Text, find the country/sea name in the text and match the list ; condition: the address has a country, or the text names one; default route: the ordinary field |
| collecting institution | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector -> collecting_institution ; if the collector is an Organization, write it as 'name, address'; if it is a Person, write the collector's affiliation Organization as 'name, address' (precedence: the Organization itself, then its affiliation) ; condition: the Organization or its affiliation has a name; the address may be missing |
| specimen_voucher | recommended | **external** | — | Identifier of the physical specimen that remains after sequencing. No source property types a voucher identifier. Origin: the curated collection. Candidate: identifier/alternateIdentifier (with a voucher type label), or isRelatedTo to the voucher record. |

### Source properties without a target in `ERC000053:ERC000053`

- **BioSample** (4): scientificName, anatomicalSystem, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (25): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, hasPart, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 13, direct 1, external 15

## Worked example

See `worked_example.md` (next to this report).
