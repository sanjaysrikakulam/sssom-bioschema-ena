# Coverage report

## BioSample 0.2-DRAFT (BioSchemas) to ENA checklist ERC000053 (Tree of Life Checklist)

File: `biosample-0.2-DRAFT_to_ERC000053.sssom.tsv` (next to its set config) · version 0.1.0 · 98 rows

Positive rows per predicate: `skos:closeMatch` 1, `skos:exactMatch` 6, `skos:relatedMatch` 29

No-match rows: 47 unmapped source properties, 15 target fields without a source.

Target status counts: conditional 26, direct 1, external 15

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **external** | — | Candidate: anatomicalStructure ('the organ or tissues the sample was collected from') - not asserted: the target asks for the anatomy or substance the biomaterial was derived from (excluding cells), mandatory, and no check establishes that the record's structure is that substance. The submitter supplies the value (anatomicalStructure may be a starting point). |
| lifestage | mandatory | **external** | — | Candidate: developmentalStage - not asserted: the target is a fixed 23-value list, the source is free Text/QuantitativeValue/DefinedTerm, and there is no value correspondence for arbitrary stages nor a project key convention; untyped values are never routed. The submitter selects a list value (the target allows sentinels such as 'not applicable'). |
| project name | mandatory | **conditional** | project (exactMatch, conditional) | project: Value = project.name (the ResearchProject written as its name; a URL-only value -> no value, submitter) ; multiple projects -> the record/submitter selects the one under which sequencing was organized; conflicting names -> submitter |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: Value = collector's name (Person.name or Organization.name; an object without a name -> the record's identifier or the submitter supplies a name) ; multiple collectors -> join names with '; ' (the target is single-valued text) |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: Value = dateCollected as ISO 8601 text; Date stays as-is, DateTime with an offset is converted to the same instant in UTC (C4) ; must be a real calendar date and pass the target regex; right-truncated forms (2008-01, 2008) and instance/interval values are kept as the target allows ; an offset longer than 2 digits, fractional seconds, or a value that is not a real date -> submitter; never truncate silently |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Only when locationOfOrigin is GeoCoordinates (component: latitude) ; Value = latitude as decimal degrees, WGS84, signed, within +/-90 ; must pass the target regex (no 'not applicable' sentinels allowed here) ; Place or Text forms -> no value for this field ; precedence: this row is the only row for the ordinary latitude target |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Only when locationOfOrigin is GeoCoordinates (component: longitude) ; Value = longitude as decimal degrees, WGS84, signed, within +/-180 ; must pass the target regex (no 'not applicable' sentinels allowed here) ; Place or Text forms -> no value for this field ; precedence: this row is the only row for the ordinary longitude target |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Value = locationOfOrigin as a name: Place.name or the Text value; GeoCoordinates-only -> no value (the coordinate rows take it) ; format per the target: 'the specific region name followed by the locality name' - when the source is one free-text place name, the record/submitter splits it into region and locality ; multiple values -> submitter |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: Value = environmentalSystem as text (Text, or DefinedTerm.label; a URL-only value -> no value, submitter) |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: Value = sex as text (Text or DefinedTerm.label; a URL-only value -> no value, submitter) |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Value = locationOfOrigin as a name (Place.name or the Text value; GeoCoordinates-only -> no value) ; validate against the target's own 294-value INSDC country/sea list, carried by the checklist XML (protocol rule C5; the list is local to the target, so no external service is needed) ; a value that matches no list entry -> submitter; never the closest allowed value |
| collecting institution | mandatory | **conditional** | collector (relatedMatch, conditional) | collector: Only when collector is an Organization, or the record documents the collecting person's institution (component: the institution, not the person) ; Value = that organization's name in the target's own form 'Institute Name, Institute Address' - the address part comes from the record or the submitter ; collector is a Person with no documented institution -> no value (submitter) ; multiple organizations -> submitter |
| specimen_voucher | recommended | **conditional** | additionalProperty (relatedMatch, conditional) | additionalProperty: Only additionalProperty values whose PropertyValue.propertyID is 'specimen_voucher_id' (project convention C1, protocol/conventions.md; issued by the BioSchemas publisher) identifies the specimen voucher identifier ; Value = the propertyID's value as text in the INSDC biocollections structure institution_code:collection_code:voucher_id (the target's own form) ; multiple vouchers -> one entry each, duplicates removed ; untyped additionalProperty values are never routed; values with any other propertyID feed no ERC000053 field |

### Source properties without a target in `ena:ERC000053`

- **BioSample** (6): scientificName, anatomicalSystem, anatomicalStructure, developmentalStage, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (26): keywords, datePublished, dateModified, dateCreated, dateProcessed, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyTitle, studyID, sampleAvailability, hasPart, citation, isControl
- **Thing** (10): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, sameAs, subjectOf, url

Optional fields (29): conditional 15, direct 1, external 13

## Worked example

See `worked_example.md` (next to this report).
