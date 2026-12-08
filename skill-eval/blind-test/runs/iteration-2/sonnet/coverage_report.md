# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA Tree of Life checklist ERC000053

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 91 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 5, `skos:relatedMatch` 14

No-match rows: 47 unmapped source properties, 22 target fields without a source.

Target status counts: conditional 14, direct 4, external 22, lookup 2

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional) | anatomicalStructure: DefinedTerm or AnatomicalStructure -> its name; URL -> label of the term if known, else URL text -> free text ; precedence: this row first; anatomicalSystem applies only when no anatomicalStructure value exists ; two different verified values -> review / anatomicalSystem: Only when no anatomicalStructure value exists: AnatomicalSystem or DefinedTerm -> its name, e.g. 'digestive system' ; value is a system, not a part, so mark in the submission that it is coarse; conflict with anatomicalStructure -> review |
| lifestage | mandatory | **lookup** | developmentalStage (closeMatch, lookup) | developmentalStage: Text or DefinedTerm name -> match case-insensitively against the 23 allowed lifestage values (adult, egg, embryo, gametophyte, juvenile, larva, pupa, spore-bearing structure, sporophyte, vegetative cell, vegetative structure, zygote and the not applicable/not collected/not provided/restricted access style 'missing' values) ; no match, or QuantitativeValue (an age) -> no value, send to the submitter ; only when the stage refers to the organism at the time of collection (source says 'when the sample was created') |
| project name | mandatory | **conditional** | project (relatedMatch, conditional) | project: Only when the ResearchProject is the project within which the sequencing was organised: ResearchProject.name -> text (target is multiple) ; otherwise no value, submitter supplies the sequencing project |
| collected_by | mandatory | **direct** | collector (exactMatch, direct) | collector: Person or Organization -> its name (Person.name, Organization.name) ; several collectors -> one text joined with ' \| ' (target is single) ; no name -> no value |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: Only when the record does not document an earlier origin of the specimen (see original_collection_date) ; Date -> ISO 8601 text as is ; DateTime with offset -> convert to the same instant in UTC and write as YYYY-MM-DDThh:mm:ss (offset is not allowed by the target regex, which only accepts Z or +/-h) ; fractional seconds -> no value, send to the submitter (the target cannot store them) ; validate calendar date and the target regex |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | locationOfOrigin: Only when the value is GeoCoordinates or a Place with geo (GeoCoordinates): .latitude -> decimal degrees WGS84 (-90..90), at most 8 decimals; Text -> no value ; joint with geographic_location_longitude: write both or neither ; only when no documented earlier origin applies (else original_geographic_location_latitude) |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | locationOfOrigin: Only when the value is GeoCoordinates or a Place with geo: .longitude -> decimal degrees WGS84 (-180..180), at most 8 decimals; Text -> no value ; joint with geographic_location_latitude: write both or neither ; only when no documented earlier origin applies |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Place.name / Place.address (locality, region parts, without the country) -> 'region, locality' text ; Text value -> copy whole text only if it names a region or locality; a bare country goes to the country field ; GeoCoordinates only -> no value |
| habitat | mandatory | **direct** | environmentalSystem (exactMatch, direct) | environmentalSystem: Text -> copy ; URL or DefinedTerm (ENVO) -> write its label (ENA asks for ENVO terms where possible) ; several values -> one text joined with '; ' |
| sex | mandatory | **direct** | sex (exactMatch, direct) | sex: Text -> copy as free text ; URL or DefinedTerm -> write its name (label), keep the term URL out of the value ; several values -> review (target is single) |
| geographic location (country and/or sea) | mandatory | **lookup** | locationOfOrigin (relatedMatch, lookup) | locationOfOrigin: Place.address.addressCountry (or country text in Text) -> look up in the INSDC country list (294 allowed values) ; country not in the list, or coordinates only -> no value, submitter decides; no inference from coordinates |
| collecting institution | mandatory | **conditional** | collector (relatedMatch, conditional) | collector: Only when the collector is an Organization: Organization.name; or when a Person: Person.affiliation.name (+ address if present, 'Institute Name, Institute Address') ; neither present -> no value |
| specimen_voucher | recommended | **external** | — | The submitter must supply this. Recommended field. Candidate: identifier typed with a propertyID (voucher), not asserted: it names a different object than the sample and no selector is declared. Evidence missing: a written propertyID contract and confirmation that the identifier names the retained specimen. |

### Source properties without a target in `ERC000053:checklist`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (30): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyTitle, studyID, sampleAvailability, isRelatedTo, hasPart, isPartOf, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 7, direct 1, external 21

## Worked example

See `worked_example.md` (next to this report).
