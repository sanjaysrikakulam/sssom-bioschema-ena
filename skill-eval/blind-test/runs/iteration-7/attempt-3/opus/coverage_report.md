# Coverage report

## BioSchemas BioSample (0.2-DRAFT) to ENA sample checklist ERC000053 (Tree of Life)

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 88 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 5, `skos:narrowMatch` 39

No-match rows: 40 unmapped source properties, 1 target field without a source.

Target status counts: conditional 39, direct 1, external 1, lookup 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional) | anatomicalStructure: anatomicalStructure (AnatomicalStructure → name \| DefinedTerm → name \| URL → term label) → text ; precedence 1 of 2 (before anatomicalSystem) / anatomicalSystem: anatomicalSystem (AnatomicalSystem → name \| DefinedTerm → name \| URL → term label) → text ; precedence 2 of 2: only when anatomicalStructure is absent |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage (Text \| DefinedTerm → name \| QuantitativeValue → age) → one of the 23 lifestage values |
| project name | mandatory | **conditional** | project (exactMatch, conditional), studyTitle (narrowMatch, conditional) | project: project (ResearchProject) → name ; precedence 1 of 2 (before studyTitle) / studyTitle: studyTitle (Text) → text ; precedence 2 of 2: only when project is absent and the submitter confirms the study is the project within which sequencing was organized |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector (Person \| Organization) → name |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected (Date\|DateTime) → ISO 8601 text ; event routing: goes here unless the record or the submitter shows the date is the original collection of a zoo/botanic-garden/culture-collection specimen (then the original_collection_date row; conventions.md §1) |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin as GeoCoordinates .latitude, or Place.latitude, or Place.geo (GeoCoordinates).latitude → decimal degrees ; event routing: ordinary field unless the record or the submitter shows an original location elsewhere (conventions.md §1) ; joint with the locationOfOrigin → geographic_location_longitude row (one point; pairing from the target: both define the same origin) |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin as GeoCoordinates .longitude, or Place.longitude, or Place.geo (GeoCoordinates).longitude → decimal degrees ; event routing: ordinary field unless the record or the submitter shows an original location elsewhere (conventions.md §1) ; joint with the locationOfOrigin → geographic_location_latitude row |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin as Place → address (PostalAddress) .addressRegion (Text, or AdministrativeArea → name) followed by .addressLocality ; event routing: ordinary field unless the record or the submitter shows an original location elsewhere (conventions.md §1) |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem (Text \| DefinedTerm → name \| URL → ENVO label) → text |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex (Text \| DefinedTerm → name \| URL → term label) → text |
| geographic location (country and/or sea) | mandatory | **lookup** | locationOfOrigin (narrowMatch, lookup) | locationOfOrigin: locationOfOrigin as Place → address (PostalAddress) .addressCountry, or GeoCoordinates.addressCountry (Country → name, or ISO 3166-1 code/name as Text) → INSDC country name through the ISO 3166 → INSDC country list ; event routing: ordinary field unless the record or the submitter shows an original location elsewhere (conventions.md §1) |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional, joint) | collector: collector as Person → affiliation (Organization) → name + ", " + address; collector as Organization → its own name + address ; joint with the collector → collected_by row (same agent; pairing from the target: "the institution to which the person collecting the specimen belongs") |
| specimen_voucher | recommended | **conditional** | isPartOf (narrowMatch, conditional), identifier (narrowMatch, conditional) | isPartOf: isPartOf (a Sample value) → its identifier typed specimen_voucher ; only when the parent is confirmed as the vouchered specimen ; alternative to the identifier → specimen_voucher row (exclusive conditions) / identifier: identifier as PropertyValue with propertyID "specimen_voucher" → value ; only when the record describes the vouchered specimen itself (e.g. a herbarium sheet) ; alternative to the isPartOf → specimen_voucher row (exclusive conditions) (key contract, conventions.md §3) |

### Source properties without a target in `enachecklist:ERC000053`

- **BioSample** (2): scientificName, associatedPhenotype
- **BioChemEntity** (4): associatedDisease, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (25): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, hasPart, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 27, direct 1, external 1

## Worked example

See `worked_example.md` (next to this report).
