# Coverage report

## BioSample 0.2-DRAFT (BioSchemas, incl. inherited properties) to ENA sample checklist ERC000053 (Tree of Life Checklist)

File: `biosample-0.2-draft_to_erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 90 rows

Positive rows per predicate: `skos:closeMatch` 2, `skos:exactMatch` 5, `skos:narrowMatch` 21

No-match rows: 46 unmapped source properties, 16 target fields without a source.

Target status counts: conditional 24, direct 1, external 16, lookup 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | scientificName (narrowMatch, conditional), anatomicalStructure (narrowMatch, conditional) | scientificName: scientificName -> the full scientific name text ; condition (convention C2): value goes here only when the biomaterial was derived from the whole organism (the organism name as the part designation; literal reading of the field's 'part of organism's anatomy', designer's call) ; precedence: after the anatomicalStructure organ/tissue row / anatomicalStructure: anatomicalStructure -> the term name or label (AnatomicalStructure.name or DefinedTerm.name; a URL value only if it resolves to the structure's name - converter work) ; condition (convention C2): only values that name an organ or tissue (the field excludes cells) ; precedence: before the scientificName reading |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage -> the value converted to one of the 23 controlled lifestage list values (a Text or DefinedTerm.name value; a QuantitativeValue only when its declared stage maps onto a list member) ; condition (convention C3): only a value the converter can map onto a list member |
| project name | mandatory | **conditional** | project (narrowMatch, conditional) | project: project (ResearchProject).name -> project name text |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector -> the agent's name (Person.name or Organization.name; the institution name when the collector is an organization) |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected -> ISO 8601 text (Date/DateTime) ; default event routing: value goes to collection_date unless a documented earlier collection event (convention C6) sends it to original_collection_date |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin (GeoCoordinates).latitude -> decimal degrees, WGS 84 ; joint with the geographic_location_longitude row |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin (GeoCoordinates).longitude -> decimal degrees, WGS 84 ; joint with the geographic_location_latitude row |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin (Place or Text) -> region name followed by locality name (Place.address.addressRegion + Place.address.addressLocality per the pinned PostalAddress definition, in that order; a Text value is used as-is) |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem -> the value as text (a Text value as-is; a DefinedTerm's name or termCode; a URL value only if it resolves to the habitat term - converter work) |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex -> sex text (a Text value as-is; a DefinedTerm's name; a URL value only if it resolves to the sex term - converter work) |
| geographic location (country and/or sea) | mandatory | **lookup** | locationOfOrigin (closeMatch, lookup) | locationOfOrigin: locationOfOrigin (GeoCoordinates.addressCountry or Place.address.addressCountry, the country's name; a Text/URL value only when it already is the country or sea name) -> a name from the INSDC country/sea list |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector -> the institution name (the collector's Organization.name; for a Person collector, its Person.affiliation/worksFor name or the submitter's statement of the institution) |
| specimen_voucher | recommended | **conditional** | identifier (narrowMatch, conditional) | identifier: identifier (a PropertyValue with propertyID 'specimen_voucher', or a Text/URL value the record/submitter identifies as the voucher id) -> the value text (institution:collection:voucher_id form) ; condition (convention C5): key contract, label issued by the data provider in the record, identifies the physical specimen/voucher of this record's specimen in a curated collection |

### Source properties without a target in `ERC000053:ERC000053`

- **Sample** (28): locationCreated, additionalProperty, alternateIdentifier, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, contributor, contactPoint, instrument, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyTitle, studyID, sampleAvailability, hasPart, citation, isControl
- **BioSample** (3): anatomicalSystem, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Thing** (10): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, sameAs, subjectOf, url

Optional fields (29): conditional 12, direct 1, external 16

## Worked example

See `worked_example.md` (next to this report).
