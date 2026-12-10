# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000053 (Tree of Life Checklist)

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 97 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 5, `skos:narrowMatch` 1, `skos:relatedMatch` 36

No-match rows: 42 unmapped source properties, 10 target fields without a source.

Target status counts: conditional 31, direct 1, external 10

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional) | anatomicalStructure: AnatomicalStructure/DefinedTerm -> name; URL -> label ; Text -> unchanged ; precedence: this row first; anatomicalSystem only when this row yields no value; conflicting values -> submitter ; the target excludes cells: a cell-type value (cellType) never goes here / anatomicalSystem: AnatomicalSystem/DefinedTerm -> name; URL -> label ; Text -> unchanged ; applies only when anatomicalStructure yields no value (precedence); a system name is a coarser organism part than the target usually wants -> submitter may refine |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: Text/DefinedTerm name -> match case-insensitively against the 23 allowed lifestage values (adult, egg, embryo, gametophyte, juvenile, larva, pupa, spore-bearing structure, sporophyte, vegetative cell, vegetative structure, zygote and the 'missing:'/'not ...' terms) ; no exact match -> submitter, never the nearest value ; QuantitativeValue (an age) -> submitter (an age is not a life-stage class) |
| project name | mandatory | **conditional** | project (exactMatch, conditional), studyTitle (relatedMatch, conditional) | project: ResearchProject -> name (several -> one entry each, duplicates removed; the target is multiple) ; a project without a name -> studyTitle row, then submitter ; precedence: this row first; studyTitle only when no project name exists ; the project must be the one within which the sequencing was organized: submitter confirms when the record lists several projects / studyTitle: Only when no project row yields a name (precedence) and the submitter confirms that the study is the sequencing project ; Text -> unchanged |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: Person/Organization -> its name (several -> joined with '; ' into one text, as the target is single) ; an object without a name -> submitter ; only the collector role: contributor/maintainer never feed this field |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: Only when the value is the collection of this sample (the default event; no sign of an earlier collection, see protocol/conventions.md C3) ; Date/DateTime -> ISO 8601 text matching the target regex (YYYY[-MM[-DD[Thh:mm[:ss][Z][+-h]]]] or an interval a/b) ; a time-zone offset is converted to UTC for the same instant ; fractional seconds or an offset the regex cannot store -> submitter ; a value shown to belong to an earlier collection -> original_collection_date row, not this field |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | locationOfOrigin: Only GeoCoordinates.latitude, or Place.geo.latitude -> decimal degrees, at most 8 decimals (more -> submitter, never rounded silently) ; datum must be WGS84 (target asks for it): schema.org carries no datum, the submitter confirms ; Place without geo, or Text -> no value ; joint with the longitude row: write both or neither (pairing is a project rule) ; default event only (convention C3) |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | locationOfOrigin: Only GeoCoordinates.longitude, or Place.geo.longitude -> decimal degrees, at most 8 decimals ; datum WGS84 confirmed by the submitter ; Place without geo, or Text -> no value ; joint with the latitude row: both or neither ; default event only (convention C3) |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Place -> address.addressRegion followed by address.addressLocality (written 'region, locality'), else Place.name ; Text -> only if already of the form 'region, locality', else submitter ; GeoCoordinates alone -> no value ; default event only (convention C3) |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: Text -> unchanged ; DefinedTerm -> name (prefer the ENVO term label) ; URL (e.g. an ENVO IRI) -> label of the term if known, else the URL text as given ; the target recommends ENVO terms but accepts a description |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: DefinedTerm -> its name; URL -> label of the referenced term (no value if the label is unknown) ; Text -> unchanged ; several values or values that disagree -> submitter (target is single) ; free text is accepted by the target (no value list) |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Place.address.addressCountry (name or ISO code) or a Text equal to a country -> the INSDC country/sea name from the 294 allowed values ; no match in the list -> submitter, never the nearest value ; GeoCoordinates alone -> no value (reverse geocoding is not done) ; default event only (convention C3) |
| collecting institution | mandatory | **conditional** | collector (relatedMatch, conditional) | collector: Organization collector -> name (+ address as 'Institute Name, Institute Address') ; Person collector -> affiliation.name (+ affiliation address) when present ; no institution in the record -> submitter ; the institution of the collecting person only, not of a later holder |
| specimen_voucher | recommended | **conditional** | identifier (relatedMatch, conditional), alternateIdentifier (relatedMatch, conditional) | identifier: Only a PropertyValue whose propertyID is 'specimen_voucher' (convention C1, protocol/conventions.md); its value -> text ; untyped Text/URL values are never routed ; precedence: identifier first; alternateIdentifier only when identifier yields no typed value ; two different values -> submitter ; value must have the form institution_code:collection_code:id (collection code optional), else submitter; the submitter confirms the value names the stated physical object, which differs from the record / alternateIdentifier: Only a PropertyValue whose propertyID is 'specimen_voucher' (convention C1, protocol/conventions.md); its value -> text ; untyped Text/URL values are never routed ; applies only when no identifier row yields a typed value (precedence) ; two different values -> submitter ; value must have the form institution_code:collection_code:id (collection code optional), else submitter; the submitter confirms the value names the stated physical object, which differs from the record |

### Source properties without a target in `ena:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (25): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 18, direct 1, external 10

## Worked example

See `worked_example.md` (next to this report).
