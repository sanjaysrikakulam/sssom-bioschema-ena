# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000053

File: `bioschemas-biosample-0.2-DRAFT_to_ena-ERC000053.sssom.tsv` (next to its set config) · version 0.1.0 · 91 rows

Positive rows per predicate: `skos:closeMatch` 1, `skos:exactMatch` 6, `skos:narrowMatch` 15

No-match rows: 47 unmapped source properties, 22 target fields without a source.

Target status counts: conditional 19, direct 1, external 22

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalSystem (narrowMatch, conditional), anatomicalStructure (exactMatch, conditional) | anatomicalSystem: anatomicalSystem -> organism_part: write the AnatomicalSystem/DefinedTerm as its name; selected only when the record gives the sampled system as the anatomical part, not a broader system the sample merely belongs to. / anatomicalStructure: anatomicalStructure -> organism_part: write the AnatomicalStructure/DefinedTerm as its name (or a URL's label); no target condition, the value is the sampled organ or tissue. |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage -> lifestage: write the stage or age as text; selected only when the value fits one of ENA's 23 lifestage values, otherwise the submitter must choose one. |
| project name | mandatory | **direct** | project (narrowMatch, conditional), studyTitle (exactMatch, direct) | project: project -> project_name: take ResearchProject.name; precedence: studyTitle first, then project.name; if the project object has no name the target stays empty. / studyTitle: studyTitle -> project_name: copy the text; precedence over project.name when both are present. |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector -> collected_by: write the Person or Organization as its name; no target condition. |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected -> collection_date: write Date/DateTime as ISO 8601 text; default event - use unless the record documents a zoo, botanic-garden or culture-collection specimen whose original collection date feeds the original_collection_date row. |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin -> geographic_location_latitude: from GeoCoordinates.latitude or Place.geo.latitude; selected when the origin carries coordinates; joint with the longitude row (same point) and ordinary-event routing. |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin -> geographic_location_longitude: from GeoCoordinates.longitude or Place.geo.longitude; selected when the origin carries coordinates; joint with the latitude row (same point) and ordinary-event routing. |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin -> geographic_location_region_and_locality: from a Place take the region and locality parts of Place.address; from a Text value take the region/locality description; selected only for the ordinary collection event (a documented zoo or garden origin elsewhere uses the original_geographic_location row). |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem -> habitat: copy the Text, or write the DefinedTerm/URL as its name; no target condition. |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex -> sex: copy Text, or write a DefinedTerm/URL as its name; no target condition. |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin -> geographic_location_country_andor_sea: take Place.address.addressCountry (a Country or its name) or a country/sea name from a Text value; selected only for the ordinary collection event; the result must match one of the 294 INSDC country/sea values. |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector -> collecting_institution: for an Organization collector write its name; for a Person take the name of Person.affiliation; selected only when that institution is the one the collector belongs to for this collection; the target's address part must be supplied by the submitter. |
| specimen_voucher | recommended | **external** | — | The identifier of the physical specimen that remains after sequencing. No source property carries it, and the record's own identifiers are not the specimen's identifier (convention 6); the collection supplies it. |

### Source properties without a target in `enachecklist:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (28): additionalProperty, alternateIdentifier, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, hasPart, citation, isControl
- **Thing** (11): additionalType, description, disambiguatingDescription, identifier, image, mainEntityOfPage, name, potentialAction, sameAs, subjectOf, url

Optional fields (29): conditional 8, external 21

## Worked example

See `worked_example.md` (next to this report).
