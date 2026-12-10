# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA ERC000053 (Tree of Life checklist)

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 89 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 2, `skos:exactMatch` 7, `skos:narrowMatch` 16

No-match rows: 45 unmapped source properties, 17 target fields without a source.

Target status counts: conditional 21, direct 3, external 17, lookup 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional) | anatomicalStructure: anatomicalStructure -> the term's label (AnatomicalStructure/DefinedTerm.name; a bare URL is written as given) ; alternative: this row first, then anatomicalSystem / anatomicalSystem: anatomicalSystem -> the term's label ; alternative: anatomicalStructure first, this row second |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage -> one value from the target's 23-value list ; condition: the submitter confirms the list value matches the recorded age/stage |
| project name | mandatory | **direct** | studyTitle (exactMatch, direct), project (exactMatch, conditional) | studyTitle: studyTitle -> text ; alternative: this row first, then project.name / project: project.name -> text ; alternative: studyTitle first, this row second ; condition: the project has a name |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector -> the agent's name/label (Person.name or Organization.name) ; same agent as the collecting_institution row |
| collection date | mandatory | **direct** | dateCollected (exactMatch, direct) | dateCollected: dateCollected -> ISO 8601 date/date-time text |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.latitude, or locationOfOrigin.geo.latitude (GeoCoordinates) -> decimal degrees (WGS 84) ; condition: the location carries coordinates |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.longitude, or locationOfOrigin.geo.longitude (GeoCoordinates) -> decimal degrees (WGS 84) ; condition: the location carries coordinates |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.address.addressRegion + locationOfOrigin.address.addressLocality -> 'Region, locality' ; condition: both parts are present |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem -> text (a DefinedTerm/URL is written as its label) ; condition: a URL/term label can be resolved; ERC000053 recommends EnvO terms |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex -> text (a DefinedTerm/URL is written as its label) ; condition: the term label exists; ERC000053 leaves the field free text |
| geographic location (country and/or sea) | mandatory | **lookup** | locationOfOrigin (closeMatch, lookup) | locationOfOrigin: locationOfOrigin.address.addressCountry, or locationOfOrigin.name when the place is a Country, or locationOfOrigin.addressCountry on GeoCoordinates -> INSDC country/sea name selected from the target's 294-value list ; lookup: INSDC country list |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector.affiliation (Organization.name + address) when the collector is a Person, or collector.name + address when the collector is an Organization ; condition: institution name and address are present ; same agent as the collected_by row |
| specimen_voucher | recommended | **external** | — | The voucher identifier of the physical specimen that remains after sequencing needs an INSDC institution:collection:voucher format. BioSchemas has no voucher property and its generic identifier is not typed as a voucher; the collection or submitter supplies it. |

### Source properties without a target in `ena-checklist:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (27): additionalProperty, alternateIdentifier, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, hasPart, citation, isControl
- **Thing** (10): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, sameAs, subjectOf, url

Optional fields (29): conditional 12, direct 1, external 16

## Worked example

See `worked_example.md` (next to this report).
