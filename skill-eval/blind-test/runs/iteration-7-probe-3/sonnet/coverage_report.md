# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000053

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 90 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 6, `skos:narrowMatch` 32, `skos:relatedMatch` 1

No-match rows: 43 unmapped source properties, 5 target fields without a source.

Target status counts: conditional 36, direct 1, external 5

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional) | anatomicalStructure: anatomicalStructure (AnatomicalStructure \| DefinedTerm → name; URL as text) → organism_part text ; precedence 1 over anatomicalSystem / anatomicalSystem: anatomicalSystem (AnatomicalSystem \| DefinedTerm → name; URL as text) → organism_part text ; precedence 2: only if anatomicalStructure is absent |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage (Text \| DefinedTerm → name) → one of the 23 listed lifestage values; a QuantitativeValue (an age) has no list value and is left for the submitter |
| project name | mandatory | **conditional** | project (exactMatch, conditional), studyTitle (relatedMatch, conditional) | project: project (ResearchProject → name) ; precedence 1 over studyTitle / studyTitle: studyTitle (Text) → project_name ; precedence 2: only if project gives no name |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector (Person \| Organization → name) → collected_by text |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected (Date \| DateTime) → ISO 8601 text ; event routing: the ordinary field by default; a value shown to be the ORIGINAL collection goes to original_collection_date instead (convention C4) |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin (GeoCoordinates, or Place → geo → GeoCoordinates) → latitude (decimal degrees, WGS 84) ; joint with the geographic_location_longitude row ; event routing: ordinary field by default (convention C4) |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin (GeoCoordinates, or Place → geo → GeoCoordinates) → longitude (decimal degrees, WGS 84) ; joint with the geographic_location_latitude row ; event routing: ordinary field by default (convention C4) |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin (Place) → address (PostalAddress) → addressRegion (AdministrativeArea → name \| Text) then addressLocality, as 'region, locality' ; or Place.name; a Text value as it is |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem (Text \| DefinedTerm → name \| URL as text) → habitat text (EnvO terms where possible) |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex (Text \| DefinedTerm → name \| URL as text) → sex text |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin (Place → address → addressCountry (Country → name \| Text); or GeoCoordinates.addressCountry) → a name on the INSDC country list (294 values) ; a sea name has no source path |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector (Person) → affiliation (Organization) → name and address, as 'Institute Name, Institute Address' ; a collector that is an Organization: its own name and address |
| specimen_voucher | recommended | **conditional** | isRelatedTo (narrowMatch, conditional) | isRelatedTo: isRelatedTo (linked item) → the linked item's own collection identifier institution_code:collection_code:id ; condition: the record or submitter states the kind 'voucher' for the linked item (convention C2) |

### Source properties without a target in `enachecklists:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **Thing** (9): name, description, additionalType, disambiguatingDescription, image, mainEntityOfPage, potentialAction, subjectOf, url
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (26): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, hasPart, isPartOf, citation, isControl

Optional fields (29): conditional 23, direct 1, external 5

## Worked example

See `worked_example.md` (next to this report).
