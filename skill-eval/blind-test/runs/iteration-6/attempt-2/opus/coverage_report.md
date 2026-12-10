# Coverage report

## BioSchemas BioSample (0.2-DRAFT) to ENA sample checklist ERC000053 (Tree of Life Checklist)

File: `BioSample-0.2-DRAFT_to_ENA-ERC000053.sssom.tsv` (next to its set config) · version 0.1.0 · 95 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 4, `skos:narrowMatch` 44

No-match rows: 40 unmapped source properties, 4 target fields without a source.

Target status counts: conditional 37, external 4, lookup 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional) | anatomicalStructure: anatomicalStructure (AnatomicalStructure.name; DefinedTerm.name; URL → term label) → text ; precedence 1 (before anatomicalSystem) ; cell-level values are excluded by the target / anatomicalSystem: anatomicalSystem (AnatomicalSystem.name; DefinedTerm.name; URL → term label) → text ; precedence 2: only when anatomicalStructure gives no value |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage (Text; DefinedTerm.name) → one of the 23 ERC000053 lifestage values ; a QuantitativeValue (an age) only when the submitter states the stage |
| project name | mandatory | **conditional** | project (narrowMatch, conditional), studyTitle (narrowMatch, conditional) | project: project (ResearchProject).name → text ; only a project the record or the submitter confirms as the one within which the sequencing is organised ; precedence 1, before studyTitle / studyTitle: studyTitle (Text) → text ; only when the submitter confirms the study is the project within which the sequencing is organised ; precedence 2, after project |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector (Person\|Organization) → its name ; same agent as the collector → collecting_institution row |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected (Date\|DateTime) → ISO 8601 text ; ordinary collection event only: a value shown to belong to the original collection of a zoo, botanic garden or culture-collection specimen goes to the corresponding original_* row instead |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin as GeoCoordinates → .latitude; as Place → .geo (GeoCoordinates).latitude, else Place.latitude → decimal degrees (WGS 84) ; ordinary collection event only: a value shown to belong to the original collection of a zoo, botanic garden or culture-collection specimen goes to the corresponding original_* row instead ; joint with locationOfOrigin → geographic_location_longitude (same point; pairing from the target's latitude/longitude pair) |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin as GeoCoordinates → .longitude; as Place → .geo (GeoCoordinates).longitude, else Place.longitude → decimal degrees (WGS 84) ; ordinary collection event only: a value shown to belong to the original collection of a zoo, botanic garden or culture-collection specimen goes to the corresponding original_* row instead ; joint with locationOfOrigin → geographic_location_latitude (same point; pairing from the target's latitude/longitude pair) |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin (Place).address (PostalAddress): addressRegion (AdministrativeArea → name, or Text) followed by addressLocality → one text ; ordinary collection event only: a value shown to belong to the original collection of a zoo, botanic garden or culture-collection specimen goes to the corresponding original_* row instead |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem (Text; DefinedTerm.name; URL → ENVO term label) → text |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex (Text; DefinedTerm.name; URL → term label) → text |
| geographic location (country and/or sea) | mandatory | **lookup** | locationOfOrigin (narrowMatch, lookup) | locationOfOrigin: locationOfOrigin (Place).address (PostalAddress).addressCountry, or GeoCoordinates.addressCountry / GeoCoordinates.address.addressCountry → INSDC country name via the INSDC country list ; ordinary collection event only: a value shown to belong to the original collection of a zoo, botanic garden or culture-collection specimen goes to the corresponding original_* row instead |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: "collector: a Person → affiliation (Organization) name + address; an Organization → its own name + address → ""Institute Name, Institute Address"" ; the affiliation the collector held at collection, confirmed by the submitter when several ; same agent as collector → collected_by" |
| specimen_voucher | recommended | **conditional** | identifier (narrowMatch, conditional), alternateIdentifier (narrowMatch, conditional) | identifier: "identifier (PropertyValue) with propertyID ""specimen_voucher"" → PropertyValue.value ; key contract protocol/conventions.md (kind, issuer, referent) ; precedence 1 of 2 (identifier first)" / alternateIdentifier: "alternateIdentifier (PropertyValue) with propertyID ""specimen_voucher"" → PropertyValue.value ; key contract protocol/conventions.md (kind, issuer, referent) ; precedence 2 of 2 (identifier first)" |

### Source properties without a target in `enachecklist:ERC000053`

- **BioSample** (2): scientificName, associatedPhenotype
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (24): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 25, external 4

## Worked example

See `worked_example.md` (next to this report).
