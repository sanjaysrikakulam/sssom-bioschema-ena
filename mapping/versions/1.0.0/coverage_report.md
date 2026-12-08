# Coverage report

## BioSchemas BioSample (0.2-DRAFT) to ENA Tree of Life sample checklist (ERC000053)

File: `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` · version 1.0.0 · 89 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:closeMatch` 4, `skos:exactMatch` 3, `skos:relatedMatch` 22

No-match rows: 43 unmapped source properties, 16 target fields without a source.

Target status counts: conditional 24, direct 2, external 16

### Mandatory and recommended target fields

| Field (ENA tag) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalSystem (relatedMatch, conditional), anatomicalStructure (broadMatch, conditional), sampleType (relatedMatch, conditional) | Use only when anatomicalStructure is absent ; Text -> as is; DefinedTerm/AnatomicalStructure -> name (keep termCode/URL for traceability); … |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | Map the stage to one of the 23 ERC000053 lifestage values (e.g. adult, juvenile, larva, embryo, pupa) |
| project name | mandatory | **conditional** | project (closeMatch, conditional), studyTitle (relatedMatch, conditional) | ResearchProject.name -> project name (e.g. 'DToL'); several projects -> one value each (field is multiple); Use only when project is absent… |
| collected_by | mandatory | **conditional** | collector (closeMatch, conditional) | Person -> name (or givenName familyName); Organization -> name; several collectors -> join names with ', ' |
| collection date | mandatory | **direct** | dateCollected (exactMatch, direct) |  |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | GeoCoordinates.latitude, or Place.geo.latitude -> decimal degrees WGS84 (max 8 decimals) |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | GeoCoordinates.longitude, or Place.geo.longitude -> decimal degrees WGS84 (max 8 decimals) |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | Place.address.addressRegion and addressLocality, else Place.name, else Text value -> 'region:locality' style free text |
| habitat | mandatory | **conditional** | environmentalSystem (closeMatch, conditional) | Text -> as is; DefinedTerm/URL -> ENVO term label (keep the term id if the submission tool supports it) |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | Text -> as is; DefinedTerm -> name; URL -> label of the term (e.g. PATO female/male) |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | Place.address.addressCountry (Country.name or Text) -> one of the 294 INSDC country/sea values |
| collecting institution | mandatory | **conditional** | collector (relatedMatch, conditional) | Person -> affiliation.name plus affiliation.address (ENA format 'Institute Name, Institute Address'); Organization -> name plus address |
| specimen_voucher | recommended | **conditional** | alternateIdentifier (relatedMatch, conditional) | Only a PropertyValue whose propertyID names the identifier type (specimen voucher (institution:collection:catalogue number)); take its value |

### Source properties without an ERC000053 target

- **BioSample** (2): scientificName, associatedPhenotype
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (26): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, hasPart, citation, isControl
- **Thing** (10): additionalType, description, disambiguatingDescription, identifier, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 12, direct 1, external 16

## BioSchemas BioSample (0.2-DRAFT) to ENA sample object core fields (SRA.sample.xsd) - supplement to the ERC000053 set

File: `mapping/bioschemas-biosample-0.2-draft_to_ena-sample-core.sssom.tsv` · version 1.0.0 · 7 rows

Positive rows per predicate: `skos:closeMatch` 2, `skos:exactMatch` 1, `skos:relatedMatch` 3

No-match rows: 0 unmapped source properties, 1 target fields without a source.

Target status counts: conditional 2, direct 2, external 1, lookup 1

### Target fields

| Field (ENA tag) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| TAXON_ID | mandatory | **lookup** | scientificName (relatedMatch, lookup), taxonomicRange (relatedMatch, lookup) | DefinedTerm with an NCBITaxon termCode/URL -> take the numeric id directly ; Taxon/DefinedTerm with an NCBITaxon identifier -> numeric id; … |
| SCIENTIFIC_NAME | optional | **conditional** | scientificName (closeMatch, conditional) | Text -> the species-level name as registered in INSDC Taxonomy; DefinedTerm -> name |
| COMMON_NAME | optional | **external** | — | No BioSchemas property gives the organism's common name (schema:name names the sample, not the organism). ENA can fill it from TAXON_ID. |
| TITLE | optional | **direct** | name (closeMatch, direct) |  |
| DESCRIPTION | optional | **direct** | description (exactMatch, direct) |  |
| alias | optional | **conditional** | identifier (relatedMatch, conditional) | Use the submitter's local identifier (Text, or PropertyValue.value) only if it is unique within the Webin account; do not use accessions or… |

## Worked example

See `mapping/worked_example.md`.
