# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000053 (Tree of Life Checklist)

File: `biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 90 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 4, `skos:narrowMatch` 18, `skos:relatedMatch` 1

No-match rows: 43 unmapped source properties, 21 target fields without a source.

Target status counts: conditional 21, external 14, gap 7

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional) | anatomicalStructure: anatomicalStructure (AnatomicalStructure → name \| DefinedTerm → name \| Text as is) → organism_part ; precedence 1 of 2: before the anatomicalSystem row; a record with both uses the structure / anatomicalSystem: anatomicalSystem (AnatomicalSystem → name \| DefinedTerm → name \| Text as is) → organism_part ; precedence 2 of 2: used only when no anatomicalStructure value exists |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage (Text \| DefinedTerm → name; a QuantitativeValue has no counterpart) → lifestage ; condition: the value must be one of the 23 listed values (adult, egg, embryo, juvenile, larva, pupa, ..., not provided), else the submitter chooses |
| project name | mandatory | **conditional** | project (narrowMatch, conditional), studyTitle (relatedMatch, conditional) | project: project (ResearchProject).name → project_name ; precedence 1 of 2: before the studyTitle row ; condition: the submitter confirms this is the project within which the sequencing was organized / studyTitle: studyTitle (Text) → project_name ; precedence 2 of 2: only when no project row applies ; condition: the submitter confirms the study is the project within which sequencing was organized |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector (Person \| Organization → name) → collected_by |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected (Date \| DateTime → ISO 8601 text, right-truncated if needed) → collection_date |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin (GeoCoordinates \| Place.geo → GeoCoordinates).latitude → decimal degrees WGS84 ; joint with the geographic_location_longitude row (one GeoCoordinates object) ; only a GeoCoordinates value; a GeoShape line routes to the start/end rows, never to both |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin (GeoCoordinates \| Place.geo → GeoCoordinates).longitude → decimal degrees WGS84 ; joint with the geographic_location_latitude row (one GeoCoordinates object) ; only a GeoCoordinates value |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin (Place).address (PostalAddress).addressRegion + addressLocality → one text "region, locality" ; condition: Place with a PostalAddress |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem (Text as is \| DefinedTerm → name \| URL → label) → habitat |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex (Text as is \| DefinedTerm → name \| URL: only with a label) → sex ; condition: a DefinedTerm without a name cannot be written |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin (Place).address (PostalAddress).addressCountry (Country → name \| Text; ISO 3166 code → country name) → one of the 294 INSDC list values ; condition: the value must be on the INSDC list (not pinned in sources), else the submitter chooses |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector (Person).affiliation (Organization) → name, address as one text "Institute Name, Institute Address" ; condition: collector is a Person with an affiliation the record or submitter confirms was the affiliation when collecting |
| specimen_voucher | recommended | **gap** | — | Identifier of a physical specimen/material in a collection (institution_code:collection_code:id). Candidates identifier, alternateIdentifier, additionalProperty are generic carriers with no kind or issuer for this field, and a voucher may be a different object than the record; no key contract written, so not asserted. Origin unresolved. |

### Source properties without a target in `enachecklist:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (26): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 9, external 14, gap 6

## Worked example

See `worked_example.md` (next to this report).
