# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA checklist ERC000053 (Tree of Life Checklist)

File: `bioschemas-biosample_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 96 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 6, `skos:relatedMatch` 28

No-match rows: 43 unmapped source properties, 16 target fields without a source.

Target status counts: conditional 25, direct 1, external 16

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional) | anatomicalStructure: Value: AnatomicalStructure/DefinedTerm -> its name; Text as is; a bare URL -> the term's label only if the record carries it, else submitter ; Precedence: first choice for organism_part; organism_part is single, several structures -> one text joined with '; ' (project choice, checklist gives no separator) ; A value that names a cell type or cell line -> not this field (target excludes cells) -> submitter / anatomicalSystem: Only when anatomicalStructure yields no value (lower row applies only when the higher row is absent or unusable) ; Value: AnatomicalSystem/DefinedTerm -> its name; Text as is; bare URL -> label only if carried by the record, else submitter ; Conflict with a usable anatomicalStructure -> anatomicalStructure wins, submitter informed |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: Text or DefinedTerm.name -> match (case-insensitive, exact) against the 23 allowed lifestage values (adult, egg, embryo, gametophyte, juvenile, larva, pupa, spore-bearing structure, sporophyte, vegetative cell, vegetative structure, zygote, not applicable, not collected, not provided, missing: ...) ; QuantitativeValue (an age) or a text that fits no allowed value -> submitter chooses; never the nearest value |
| project name | mandatory | **conditional** | project (exactMatch, conditional) | project: ResearchProject -> its name (one entry per project; target is multiple) ; ResearchProject without a name -> submitter |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: Person/Organization -> its name; several collectors -> one text joined with '; ' (project choice, target is single) ; Object without a name -> submitter |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: Default: the record's own collection event -> this field ; Date/DateTime -> ISO 8601 text, right-truncated forms allowed; must be a real calendar date and match the target regex ; Time zone offset -> converted to UTC (same instant), written with Z; the regex does not accept offsets with minutes ; Fractional seconds -> not accepted by the regex -> submitter ; Signs that the date belongs to an earlier collection of the specimen (zoo, botanic garden, culture collection) -> original_collection_date row instead, one value never feeds both |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | locationOfOrigin: Default event: the location where the sample was collected -> this field ; GeoCoordinates.latitude, or Place.geo.latitude -> decimal degrees, WGS84; must match the target regex (<= 8 decimals; more decimals -> submitter, never truncated) ; Text -> parsed only if it is an unambiguous 'lat, long' decimal pair, else submitter ; Joint with the longitude row: both from the same coordinates or neither (project rule, not stated by the target) ; Earlier-origin evidence -> original_geographic_location_latitude row instead |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | locationOfOrigin: Same as the latitude row with GeoCoordinates.longitude ; Joint with the latitude row (neither or both) ; Earlier-origin evidence -> original_geographic_location_longitude instead |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Place.address (PostalAddress): addressRegion then addressLocality -> 'region, locality' text (', ' separator is a project choice) ; Place.name used only when the record says it names the locality ; Text -> whole text only after the submitter confirms it is region and locality ; Earlier-origin evidence -> original_geographic_location instead |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: Text as is; DefinedTerm -> its name; bare URL -> label only if the record carries it, else submitter ; ENVO terms preferred by the target ('where possible'): not enforced |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: Text as is; DefinedTerm -> its name; bare URL -> label only if carried by the record, else submitter ; Target is free text (no value list in the checklist XML) ; Value must describe the individual the sample came from (not, e.g., the sample's own state) |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Place.address.addressCountry (name or ISO code) -> matched against the 294 INSDC country/sea values; ISO code -> name through the INSDC list ; A value matching no allowed value -> submitter, never the nearest ; Sea or ocean named only in Place.name/Text -> submitter ; Earlier-origin evidence -> original_geographic_location instead |
| collecting institution | mandatory | **conditional** | collector (relatedMatch, conditional) | collector: Collector is a Person -> Person.affiliation (Organization) name; collector is an Organization -> that Organization's name ; Append the address if present (Organization.address as text), target format 'Institute Name, Institute Address' ; Person without affiliation -> no value, submitter |
| specimen_voucher | recommended | **conditional** | identifier (relatedMatch, conditional), alternateIdentifier (relatedMatch, conditional) | identifier: Only a PropertyValue whose propertyID equals 'specimen_voucher' (case-insensitive) -> PropertyValue.value as text; Text/URL values without that type label are never routed ; Issuer and referent: institution_code:collection_code:voucher_id of the physical specimen that remains after sequencing ; Precedence: identifier row first, alternateIdentifier row only when the identifier row yields no value; two different verified values -> submitter ; Value must have the structure institution_code:collection_code:voucher_id (collection_code optional) else submitter; the INSDC code lists are not checked here / alternateIdentifier: Only a PropertyValue whose propertyID equals 'specimen_voucher' (case-insensitive) -> PropertyValue.value as text; Text/URL values without that type label are never routed ; Issuer and referent: institution_code:collection_code:voucher_id of the physical specimen that remains after sequencing ; Precedence: identifier row first, alternateIdentifier row only when the identifier row yields no value; two different verified values -> submitter ; Value must have the structure institution_code:collection_code:voucher_id (collection_code optional) else submitter; the INSDC code lists are not checked here |

### Source properties without a target in `ERC000053:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (26): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contributor, contactPoint, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyTitle, studyID, sampleAvailability, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 12, direct 1, external 16

## BioSchemas BioSample 0.2-DRAFT to ENA sample object core fields (outside checklist ERC000053)

File: `bioschemas-biosample_to_ena-sample-core.sssom.tsv` (next to its set config) · version 0.1.0 · 8 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:exactMatch` 3, `skos:relatedMatch` 2

No-match rows: 0 unmapped source properties, 2 target fields without a source.

Target status counts: conditional 1, direct 2, external 2, lookup 1

### Target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| TAXON_ID | mandatory | **lookup** | scientificName (relatedMatch, lookup), taxonomicRange (relatedMatch, lookup) | scientificName: DefinedTerm whose termCode/identifier is an NCBI Taxonomy id (NCBITaxon_<id> or ncbi taxonomy URL) -> that integer directly ; Otherwise the name -> NCBI Taxonomy id by lookup in the INSDC/NCBI taxonomy; ambiguous or no hit -> submitter ; Precedence: first row for TAXON_ID; taxonomicRange only when this row yields nothing; two different ids -> submitter / taxonomicRange: Only a Taxon/DefinedTerm/URL whose identifier is in the NCBI Taxonomy namespace (https://www.ncbi.nlm.nih.gov/taxonomy/<id>, NCBITaxon_<id>) -> the integer id ; Only when scientificName yields no id ; The range is a taxonomic grouping that may be above species; TAXON_ID is for the sampled organism, so the submitter confirms the rank fits ; Text -> never routed |
| SCIENTIFIC_NAME | optional | **conditional** | scientificName (exactMatch, conditional) | scientificName: Text as is; DefinedTerm -> its name ; Must be a name or synonym tracked in INSDC Taxonomy; a name not tracked, or a lineage string (order, family, genus, epithet) instead of one name -> submitter ; Used with TAXON_ID: the two must name the same taxon, else submitter |
| COMMON_NAME | optional | **external** | — | GenBank common name of the organism. No BioSchemas BioSample property; submitter supplies. |
| TITLE | optional | **direct** | name (exactMatch, direct) | name: Text as is |
| DESCRIPTION | optional | **direct** | description (exactMatch, direct), disambiguatingDescription (broadMatch, conditional) | description: Text as is ; Precedence: first choice for DESCRIPTION / disambiguatingDescription: Only when description yields no value; Text as is |
| alias | optional | **external** | — | Submitter-designated unique name of the object. identifier typed 'alias' or name could supply it only if the submitter designates it as the alias; a display name is not an identifier unless designated. No invented convention; submitter supplies. |

## Worked example

See `worked_example.md` (next to this report).
