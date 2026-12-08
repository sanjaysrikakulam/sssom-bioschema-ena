# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000053

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 91 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:closeMatch` 1, `skos:exactMatch` 7, `skos:relatedMatch` 10

No-match rows: 45 unmapped source properties, 27 target fields without a source.

Target status counts: conditional 12, direct 1, external 27, lookup 2

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (exactMatch, conditional), anatomicalSystem (broadMatch, conditional) | anatomicalStructure: AnatomicalStructure -> .name, URL -> label by lookup else IRI text ; precedence: this row first; the anatomicalSystem row applies only when no structure value exists ; a cell type is not accepted (target excludes cells) -> submitter / anatomicalSystem: Only when no anatomicalStructure value exists: AnatomicalSystem.name / URL label -> text ; lower precedence than the anatomicalStructure row; if both exist the structure wins and the system is dropped |
| lifestage | mandatory | **lookup** | developmentalStage (closeMatch, lookup) | developmentalStage: Text or DefinedTerm.name -> map to one of the 23 allowed life-stage values (adult, egg, embryo, gametophyte, juvenile, larva, pupa, spore-bearing structure, sporophyte, vegetative cell, vegetative structure, zygote, plus the 'not ...'/'missing: ...' values) ; QuantitativeValue (an age) -> no automatic mapping, the submitter picks the stage ; a value fitting no allowed value -> submitter/review, never forced |
| project name | mandatory | **conditional** | project (exactMatch, conditional) | project: ResearchProject -> ResearchProject.name ; several projects -> one entry per project (target is multiple) ; a ResearchProject given only as a URL -> name by lookup or submitter ; a project that only funded the sample, not the sequencing project -> submitter confirms |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: Person -> Person.name; Organization -> Organization.name ; several collectors -> one text, names separated by '; ' (curator's convention, ENA gives none) ; collector given only as an identifier URL -> name resolved or entered by the submitter |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: Only when the date is that of this sample's own collection event (the record documents no earlier collection of the same specimen) ; Date/DateTime -> ISO 8601 text, right-truncated precision kept (YYYY, YYYY-MM, YYYY-MM-DD, YYYY-MM-DDThh:mm[:ss]) ; validate as a real calendar date and against the target regex; a time-zone offset is converted to the same instant in UTC with Z; fractional seconds or other forms the regex rejects -> submitter/review, never truncated ; no value -> submitter supplies one of the target's 'not collected'/'missing: ...' values |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | locationOfOrigin: Only when the value is a GeoCoordinates or a Place with geo (GeoCoordinates) -> latitude, decimal degrees WGS84 with at most 8 decimals ; joint with the geographic_location_longitude row: both or neither ; Text-only value -> no value ; more than 8 decimals or a non-WGS84 datum -> submitter/review, no rounding |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | locationOfOrigin: Only when the value is a GeoCoordinates or a Place with geo (GeoCoordinates) -> longitude, decimal degrees WGS84 with at most 8 decimals ; joint with the geographic_location_latitude row: both or neither ; Text-only value -> no value ; more than 8 decimals or a non-WGS84 datum -> submitter/review, no rounding |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Place.address.addressRegion then addressLocality (PostalAddress) -> 'region, locality' ; else Place.name ; Text value -> copied unchanged ; the country is not repeated here (goes to geographic_location_country_andor_sea) |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: Text -> copied ; DefinedTerm -> DefinedTerm.name (EnvO term id kept in brackets if given) ; URL (e.g. an ENVO IRI) -> label by lookup if available, otherwise the IRI as text ; prefer EnvO terms as the target asks |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: Text -> copied ; DefinedTerm -> DefinedTerm.name ; URL -> label by lookup, otherwise the URL as text |
| geographic location (country and/or sea) | mandatory | **lookup** | locationOfOrigin (relatedMatch, lookup) | locationOfOrigin: Place.address.addressCountry (Text or Country.name) -> exact entry of the INSDC country/sea list (294 values) ; a name not on the list (spelling, historic name, ISO code) -> normalised by lookup against the list, otherwise submitter ; Text-only or GeoCoordinates-only value -> country supplied by the submitter (reverse geocoding only with confirmation) |
| collecting institution | mandatory | **conditional** | collector (relatedMatch, conditional) | collector: Organization collector -> Organization.name ; Person collector -> Person.affiliation (Organization.name) ; target format 'Institute Name, Institute Address': append the address text when present; when only a name is known the address part is supplied by the submitter ; no affiliation in the record -> submitter |
| specimen_voucher | recommended | **external** | — | Voucher identifier of the physical specimen kept after sequencing (recommended field). Candidate carrier identifier/additionalProperty typed as a voucher; no published key convention and a different object than the record, so no row is asserted. The submitter supplies it. |

### Source properties without a target in `ena:ERC000053`

- **BioSample** (3): scientificName, cellType, associatedPhenotype
- **BioChemEntity** (5): taxonomicRange, associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation
- **Sample** (27): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyTitle, studyID, sampleAvailability, citation, isControl
- **Thing** (10): additionalType, description, disambiguatingDescription, identifier, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 2, direct 1, external 26

## Worked example

See `worked_example.md` (next to this report).
