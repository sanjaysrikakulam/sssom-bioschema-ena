# Coverage report

## BioSchemas BioSample (0.2-DRAFT) to ENA Tree of Life sample checklist (ERC000053)

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 1.7.1 · 90 rows

Positive rows per predicate: `skos:broadMatch` 4, `skos:closeMatch` 2, `skos:exactMatch` 6, `skos:narrowMatch` 38, `skos:relatedMatch` 2

No-match rows: 37 unmapped source properties, 1 target field without a source.

Target status counts: conditional 41, external 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalSystem (broadMatch, conditional), anatomicalStructure (broadMatch, conditional), sampleType (closeMatch, conditional) | anatomicalSystem: Only when the record documents the anatomical system itself as the sampled part (a missing organ label is not enough) ; AnatomicalSystem/DefinedTerm -> name; URL -> UBERON label ; precedence anatomicalStructure > anatomicalSystem > sampleType (P7); value handling: docs/converter-notes.md (Precedence and pooling) / anatomicalStructure: Only a part above cell level (ENA organism part excludes cells) ; AnatomicalStructure/DefinedTerm -> name; URL -> UBERON label ; precedence anatomicalStructure > anatomicalSystem > sampleType (P7); value handling: docs/converter-notes.md (Units and formats; Precedence and pooling) / sampleType: Only when the value identifies the sampled anatomical part or the whole organism (ToL convention value 'WHOLE ORGANISM'), not e.g. 'DNA extract' or 'environmental sample' ; the value as given ; precedence anatomicalStructure > anatomicalSystem > sampleType (P7); value handling: docs/converter-notes.md (Precedence and pooling) |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: Only when the record or the submitter ties the stage to the source organism at the time of collection (no culture, cell line or derived sample) ; DefinedTerm/Text -> one of the 23 ERC000053 lifestage values; an age (QuantitativeValue) only through a documented species-specific rule ; value handling: docs/converter-notes.md (Units and formats) |
| project name | mandatory | **conditional** | project (exactMatch, conditional), studyTitle (relatedMatch, conditional), studyID (relatedMatch, lookup) | project: Only the project within which the sequencing is organised (e.g. 'DToL'), verified by the submitter ; ResearchProject.name -> text ; precedence project > studyID > studyTitle (P7); value handling: docs/converter-notes.md (Precedence and pooling) / studyTitle: Only when the submitter confirms the study title is the sequencing project's name ; studyTitle -> text ; precedence project > studyID > studyTitle (P7); value handling: docs/converter-notes.md (Precedence and pooling) / studyID: Only when the submitter verifies it is the sequencing project ; ENA/INSDC study or project accession (PRJEB..., ERP...) -> project name via the ENA portal ; precedence project > studyID > studyTitle (P7); value handling: docs/converter-notes.md (Precedence and pooling) |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: Person -> name (or givenName familyName); Organization -> name ; value handling: docs/converter-notes.md (Units and formats) |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: Only a value for the collection of this sample (protocol P5: not one documented as an earlier ex-situ collection, which feeds the original_* rows, or as another event) ; Date/DateTime -> ISO 8601 text matching the field regex ; value handling: docs/converter-notes.md (Events and several values; Units and formats) |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: Only a value for the collection of this sample (protocol P5: not one documented as an earlier ex-situ collection, which feeds the original_* rows, or as another event) ; GeoCoordinates.latitude or Place.geo.latitude -> decimal degrees WGS84 ; joint with the longitude row: both from one point ; value handling: docs/converter-notes.md (Events and several values; Units and formats) |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: Only a value for the collection of this sample (protocol P5: not one documented as an earlier ex-situ collection, which feeds the original_* rows, or as another event) ; GeoCoordinates.longitude or Place.geo.longitude -> decimal degrees WGS84 ; joint with the latitude row: both from one point ; value handling: docs/converter-notes.md (Events and several values; Units and formats) |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: Only a value for the collection of this sample (protocol P5: not one documented as an earlier ex-situ collection, which feeds the original_* rows, or as another event) ; Place.address or GeoCoordinates.address (PostalAddress) addressRegion + addressLocality -> 'region:locality'; a bare place name or coordinates only -> gazetteer lookup ; value handling: docs/converter-notes.md (Events and several values; Units and formats) |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: Only a value for the collection of this sample (protocol P5; ERC000053 has no original habitat field) ; DefinedTerm/URL -> ENVO label; Text -> as is ; value handling: docs/converter-notes.md (Events and several values; Units and formats) |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: Text -> as is when unambiguous; DefinedTerm -> name; URL -> term label (e.g. PATO) ; value handling: docs/converter-notes.md (Events and several values) |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: Only a value for the collection of this sample (protocol P5: not one documented as an earlier ex-situ collection, which feeds the original_* rows, or as another event) ; addressCountry of Place.address, Place.geo or GeoCoordinates (Country.name or Text) -> one of the INSDC country/sea values; coordinates only -> reverse geocoding ; value handling: docs/converter-notes.md (Events and several values; Units and formats) |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: Only an affiliation attributable to the collection (Person.affiliation, or an Organization stated to be the collecting institution) ; Organization.name + address -> 'Institute Name, Institute Address' ; value handling: docs/converter-notes.md (Units and formats) |
| specimen_voucher | recommended | **conditional** | isRelatedTo (narrowMatch, conditional) | isRelatedTo: Only when the record or the submitter confirms that the linked item is the voucher specimen kept after sequencing (protocol P10) ; isRelatedTo -> the linked item -> its collection identifier (a P6 collection-identifier label, or named by the submitter) -> 'institution_code:[collection_code:]id' ; value handling: docs/converter-notes.md (Identifiers) |

### Source properties without a target in `enabrowser:ERC000053`

- **BioSample** (2): scientificName, associatedPhenotype
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (21): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, sampleAvailability, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 28, external 1

## BioSchemas BioSample (0.2-DRAFT) to ENA sample object core fields (SRA.sample.xsd) - supplement to the ERC000053 set

File: `bioschemas-biosample-0.2-draft_to_ena-sample-core.sssom.tsv` (next to its set config) · version 1.7.1 · 10 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:exactMatch` 3, `skos:narrowMatch` 2, `skos:relatedMatch` 4

No-match rows: 0 unmapped source properties, 0 target fields without a source.

Target status counts: conditional 4, lookup 2

### Target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| TAXON_ID | mandatory | **lookup** | scientificName (relatedMatch, lookup), taxonomicRange (relatedMatch, lookup) | scientificName: Only the sample's source organism ; DefinedTerm/TaxonName identifier in the NCBITaxon namespace -> numeric id; Text, DefinedTerm.name or TaxonName.name -> NCBI Taxonomy lookup ; precedence scientificName > taxonomicRange (P7); value handling: docs/converter-notes.md (Identifiers) / taxonomicRange: Only the sample's source organism (taxonomicRange may name a broader taxon) ; Taxon.identifier, DefinedTerm.termCode or .url in the NCBITaxon namespace -> numeric id; Text -> lookup ; precedence scientificName > taxonomicRange (P7); value handling: docs/converter-notes.md (Identifiers; Precedence and pooling) |
| SCIENTIFIC_NAME | optional | **conditional** | scientificName (exactMatch, conditional) | scientificName: Only a name INSDC Taxonomy tracks for the resolved TAXON_ID ; Text, DefinedTerm.name or TaxonName.name -> as is ; value handling: docs/converter-notes.md (Units and formats) |
| COMMON_NAME | optional | **lookup** | scientificName (relatedMatch, lookup), taxonomicRange (relatedMatch, lookup) | scientificName: The verified TAXON_ID from scientificName -> its GenBank common name from NCBI Taxonomy; none -> omit (optional field) ; precedence scientificName > taxonomicRange (P7); value handling: docs/converter-notes.md (Precedence and pooling) / taxonomicRange: Only when TAXON_ID was resolved through the taxonomicRange row ; GenBank common name of that taxon from NCBI Taxonomy; none -> omit ; precedence scientificName > taxonomicRange (P7); value handling: docs/converter-notes.md (Precedence and pooling) |
| TITLE | optional | **conditional** | name (exactMatch, conditional) | name: Only a name descriptive enough to call out the record (not only an internal code) ; Text -> as is ; value handling: docs/converter-notes.md (Units and formats) |
| DESCRIPTION | optional | **conditional** | description (exactMatch, conditional), disambiguatingDescription (broadMatch, conditional) | description: Text -> as is, without adding provenance the source does not state ; precedence description > disambiguatingDescription (P7); value handling: docs/converter-notes.md (Precedence and pooling) / disambiguatingDescription: Only text that stands on its own as a description of the sample ; Text -> as is ; precedence description > disambiguatingDescription (P7); value handling: docs/converter-notes.md (Precedence and pooling) |
| alias | optional | **conditional** | identifier (narrowMatch, conditional), alternateIdentifier (narrowMatch, conditional) | identifier: Only the submitter's own local identifier, designated as the alias (propertyID 'alias' or the submitter's confirmation; protocol P6); not accessions or URLs of other databases ; Text or PropertyValue.value -> text ; precedence identifier > alternateIdentifier (P7); value handling: docs/converter-notes.md (Identifiers) / alternateIdentifier: Only the submitter's own local identifier, designated as the alias (propertyID 'alias' or the submitter's confirmation; protocol P6) ; Text or PropertyValue.value -> text ; precedence identifier > alternateIdentifier (P7); value handling: docs/converter-notes.md (Identifiers; Precedence and pooling) |

## Worked example

See `worked_example.md` (next to this report).
