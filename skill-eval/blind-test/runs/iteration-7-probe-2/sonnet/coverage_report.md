# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000053

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 91 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 5, `skos:narrowMatch` 34

No-match rows: 44 unmapped source properties, 5 target fields without a source.

Target status counts: conditional 34, direct 1, external 5, lookup 2

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional) | anatomicalStructure: anatomicalStructure (AnatomicalStructure\|URL\|DefinedTerm) → name text ; precedence 1 of 2 (before anatomicalSystem) / anatomicalSystem: anatomicalSystem (AnatomicalSystem\|URL\|DefinedTerm) → name text ; precedence 2 of 2 (only if anatomicalStructure is absent) |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage (Text\|DefinedTerm) → name text, matched to the 23 allowed lifestage values ; a QuantitativeValue (an age) feeds nothing |
| project name | mandatory | **conditional** | project (exactMatch, conditional) | project: project (ResearchProject) → ResearchProject.name |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector (Person\|Organization) → name of the person or organization |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected (Date\|DateTime) → ISO 8601 text ; event routing: goes to collection_date unless the record or submitter shows it is the original collection date of a specimen held in a zoo, botanic garden or culture collection (then the original_collection_date row) |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin → GeoCoordinates.latitude, or Place.geo (GeoCoordinates).latitude, or Place.latitude; decimal degrees WGS84 ; joint with the geographic_location_longitude row (one point, both or neither) ; only a point (GeoCoordinates); a GeoShape line feeds the start/end rows instead, never both |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin → GeoCoordinates.longitude, or Place.geo (GeoCoordinates).longitude, or Place.longitude; decimal degrees WGS84 ; joint with the geographic_location_latitude row ; only a point; never both ordinary and start/end |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin → Place.address (PostalAddress).addressRegion followed by .addressLocality, as one text (region first, locality second); GeoCoordinates.address likewise; a Text location only if the record or submitter confirms it names region and locality |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem (Text\|URL\|DefinedTerm) → text; DefinedTerm → its name (or ENVO label) |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: BioSample.sex → text; DefinedTerm → its name; URL kept as text |
| geographic location (country and/or sea) | mandatory | **lookup** | locationOfOrigin (narrowMatch, lookup) | locationOfOrigin: locationOfOrigin → Place.address.addressCountry (Country name, or ISO 3166-1 code) or GeoCoordinates.addressCountry → INSDC country list value ; lookup: ISO code → INSDC country/sea name |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector: if Person → Person.affiliation (Organization).name; if Organization → its own name, then address (Organization.address) as "Institute Name, Institute Address" ; joint with the collected_by row: same collector agent |
| specimen_voucher | recommended | **conditional** | isRelatedTo (narrowMatch, conditional) | isRelatedTo: isRelatedTo (Sample\|CreativeWork\|ImageObject\|Text\|URL) → identifier of the linked item (its identifier PropertyValue.value, or URL) ; condition: the submitter confirms the linked item is the physical voucher specimen kept after sequencing (convention C3) ; the linked item's identifier, never one of this record's own identifiers |

### Source properties without a target in `ena:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (27): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyTitle, studyID, sampleAvailability, hasPart, isPartOf, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 22, direct 1, external 5, lookup 1

## Worked example

See `worked_example.md` (next to this report).
