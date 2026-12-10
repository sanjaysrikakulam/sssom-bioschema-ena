# Coverage report

## BioSchemas BioSample (0.2-DRAFT) to ENA sample checklist ERC000053 (Tree of Life Checklist)

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 94 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 4, `skos:narrowMatch` 44

No-match rows: 39 unmapped source properties, 4 target fields without a source.

Target status counts: conditional 36, direct 1, external 3, gap 1, lookup 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional), sampleType (narrowMatch, conditional) | anatomicalStructure: anatomicalStructure (AnatomicalStructure\|URL\|DefinedTerm) → its name / term label ; precedence 1 of 3 (before anatomicalSystem and sampleType) ; values that are cells are excluded by the target / anatomicalSystem: anatomicalSystem (AnatomicalSystem\|URL\|DefinedTerm) → its name / term label ; precedence 2 of 3: only when anatomicalStructure is absent / sampleType: sampleType (Text\|URL\|DefinedTerm) → text ; condition (selector): the record or the submitter confirms that the value names a part of the organism or a substance arising from it (e.g. 'muscle', 'blood', 'whole organism'), not a preparation type (e.g. 'DNA extract') ; precedence 3 of 3 |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage (Text\|QuantitativeValue\|DefinedTerm) → one of the 23 lifestage values (Text/DefinedTerm.name matched to the list; a QuantitativeValue age has no list value) ; condition: the stage is that of the organism at collection |
| project name | mandatory | **conditional** | project (narrowMatch, conditional), studyTitle (narrowMatch, conditional) | project: project (ResearchProject) → ResearchProject.name ; condition (selector): the project is the one within which the sequencing was organized (record or submitter) ; precedence 1 of 2 (before studyTitle) / studyTitle: studyTitle (Text) → text ; condition (selector): the record or the submitter confirms the study is the project within which the sequencing was organized ; precedence 2 of 2: only when project gives no name |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector (Person\|Organization) → its name (Person.name, else givenName + familyName; Organization.name) ; condition: the agent has a name ; partner: collecting_institution row takes its institution from this same agent |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional), dateCreated (narrowMatch, conditional) | dateCollected: dateCollected (Date\|DateTime) → ISO 8601 text ; event routing: goes here unless the record or the submitter shows it is the original collection of a zoo / botanic garden / culture-collection specimen (then original_collection_date row; protocol/conventions.md C4) ; precedence 1 of 2 (before dateCreated) / dateCreated: dateCreated → ISO 8601 text ; condition (selector): the record or the submitter confirms that the creation date is the date the sample was collected (not the date it was added to a data feed or derived later) ; precedence 2 of 2: only when dateCollected is absent |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin → GeoCoordinates.latitude, or Place.geo (GeoCoordinates).latitude, or Place.latitude → decimal degrees ; event routing: ordinary field unless C4 sends the value to the original_* rows ; joint with the geographic_location_longitude row (same point; pairing from the target) |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin → GeoCoordinates.longitude, or Place.geo (GeoCoordinates).longitude, or Place.longitude → decimal degrees ; event routing as in the latitude row (C4) ; joint with the geographic_location_latitude row |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin → Place.address (PostalAddress).addressRegion (Text, or AdministrativeArea.name) + ' : ' + addressLocality, else Place.name as locality ; event routing as in the latitude row (C4) |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem (Text\|URL\|DefinedTerm) → text: Text as is; DefinedTerm.name (termCode kept if ENVO); URL → its term label ; condition: a URL or DefinedTerm without a label needs its label |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex (Text\|URL\|DefinedTerm) → text: Text as is; DefinedTerm.name; URL → its term label |
| geographic location (country and/or sea) | mandatory | **lookup** | locationOfOrigin (narrowMatch, lookup) | locationOfOrigin: locationOfOrigin → Place.address (PostalAddress).addressCountry, else GeoCoordinates/GeoShape.addressCountry, else a containedInPlace typed Country → its name ; ISO 3166-1 code or name → INSDC country name through a code list ; event routing as in the latitude row (C4) |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional, joint) | collector: collector → if Person: affiliation (else worksFor) → Organization.name + ', ' + Organization.address; if Organization: its own name + address ; condition: the institution is that of the agent who collected ; joint with the collector → collected_by row (one agent per role; pairing from the target definition) |
| specimen_voucher | recommended | **conditional** | identifier (narrowMatch, conditional), alternateIdentifier (narrowMatch, conditional), isPartOf (narrowMatch, conditional) | identifier: identifier → PropertyValue with propertyID 'specimen_voucher' → value (institution_code:collection_code:voucher_id; C1) ; condition: the record or the submitter confirms this record describes the voucher specimen itself ; precedence 1 of 3 (identifier, alternateIdentifier, then isPartOf) / alternateIdentifier: alternateIdentifier → PropertyValue with propertyID 'specimen_voucher' (C1) ; condition as the identifier → specimen_voucher row ; precedence 2 of 3 / isPartOf: isPartOf (Sample) → the linked specimen's identifier with propertyID 'specimen_voucher' ; condition (selector): the linked item is the specimen this sample was taken from (C2) ; precedence 3 of 3 |

### Source properties without a target in `enachecklist:ERC000053`

- **BioSample** (2): scientificName, associatedPhenotype
- **BioChemEntity** (5): taxonomicRange, associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation
- **Sample** (23): additionalProperty, keywords, datePublished, dateModified, dateProcessed, submitter, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, hasPart, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 24, direct 1, external 3, gap 1

## Worked example

See `worked_example.md` (next to this report).
