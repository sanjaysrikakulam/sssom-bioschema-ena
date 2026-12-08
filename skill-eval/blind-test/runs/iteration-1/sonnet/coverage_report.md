# Coverage report

## BioSchemas BioSample (0.2-DRAFT) to ENA Tree of Life sample checklist (ERC000053)

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 90 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 5, `skos:narrowMatch` 4, `skos:relatedMatch` 13

No-match rows: 45 unmapped source properties, 20 target fields without a source.

Target status counts: conditional 16, direct 5, external 20, lookup 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **direct** | anatomicalSystem (broadMatch, conditional), anatomicalStructure (broadMatch, direct) | anatomicalSystem: Lower precedence than anatomicalStructure: apply only when anatomicalStructure yields no verified value ; AnatomicalSystem -> its name; DefinedTerm/URL -> label, no value if only an IRI without label ; conflict with a verified anatomicalStructure value -> structure wins / anatomicalStructure: Highest precedence for organism_part: use when it yields a label ; AnatomicalStructure -> its name; DefinedTerm/URL -> label (keep the term IRI outside ENA) ; several values -> most specific one, the rest to review (target is single-valued) ; cell types must not be moved here (target excludes cells) |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: Text -> match case-insensitively to the 23 allowed lifestage values; no match -> submitter chooses ; DefinedTerm -> its label, then as Text ; QuantitativeValue (age number + unit) -> no automatic conversion, submitter picks the age class |
| project name | mandatory | **conditional** | project (relatedMatch, conditional), studyTitle (relatedMatch, conditional) | project: Highest precedence for project_name: ResearchProject.name -> text; ResearchProject without a name -> no value ; the target is multi-valued: several projects -> several values ; if a studyTitle value exists and differs, keep both as separate values / studyTitle: Lower precedence: use only when no project.name is available; with a project value present add it only if the submitter confirms the study is the sequencing project ; Text -> copy as is |
| collected_by | mandatory | **direct** | collector (exactMatch, direct) | collector: Person -> name (givenName familyName, or name); Organization -> name ; several collectors -> one text, comma-separated, in source order ; object without a name -> no value |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: Default: the record's collection date is the sampling event -> apply; if the record identifies an earlier collection of the same specimen (zoo, garden, culture collection), route to original_collection_date instead ; Date -> ISO 8601 text; DateTime -> ISO text without fractional seconds and without '+hh:mm' offsets (the ENA regex allows only 'Z' and '[+-]h[h]'): convert to UTC with 'Z' or truncate; fractional seconds -> submitter decides ; validate as a real calendar date and against the target regex; the target also allows intervals, which Date/DateTime cannot carry ; value outside the regex -> no value, submitter review |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | locationOfOrigin: Only for GeoCoordinates (or Place.geo) -> latitude in decimal degrees WGS84, -90..90, validated against the target regex (at most 8 decimals; more -> round and flag) ; joint with geographic_location_longitude: both or neither ; Place without geo, or Text -> no value ; default: the collection event; if the record points to an earlier origin of an ex-situ specimen use the original_geographic_location_latitude row |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | locationOfOrigin: Only for GeoCoordinates (or Place.geo) -> longitude in decimal degrees WGS84, -180..180, validated against the target regex ; joint with geographic_location_latitude: both or neither ; Place without geo, or Text -> no value |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Place.name / Place.address (PostalAddress: addressRegion, addressLocality, streetAddress) -> 'region, locality' text, region first ; Text -> copy as is ; GeoCoordinates only -> no value (no reverse geocoding asserted) ; the country part goes to the country row |
| habitat | mandatory | **direct** | environmentalSystem (exactMatch, direct) | environmentalSystem: Text -> copy as is ; DefinedTerm/URL (e.g. ENVO) -> its label ; several -> one text, '; '-joined |
| sex | mandatory | **direct** | sex (exactMatch, direct) | sex: Text -> copy as is ; DefinedTerm/URL -> its label ; value that cannot be reduced to text -> submitter |
| geographic location (country and/or sea) | mandatory | **lookup** | locationOfOrigin (relatedMatch, lookup) | locationOfOrigin: Place.address.addressCountry (or the country part of a Text address) -> match to the 294 INSDC country/sea names (http://insdc.org/country.html); ISO 3166 code or other spelling -> look up the INSDC spelling ; no match -> submitter ; GeoCoordinates only -> no value |
| collecting institution | mandatory | **conditional** | collector (relatedMatch, conditional) | collector: Person.affiliation (Organization).name -> institution name; add the address as text, format 'Institute Name, Institute Address' ; Organization collector -> its own name and address ; no affiliation -> no value, submitter supplies |
| specimen_voucher | recommended | **external** | — | Identifier of the voucher specimen kept after sequencing (institution_code:collection_code:voucher_id); recommended in ERC000053. No BioSchemas property; a typed identifier via alternateIdentifier would need a defined propertyID and a confirmed referent. Submitter supplies. |

### Source properties without a target in `enabrowser:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (27): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, studyID, conditionsOfAccess, ethics, sampleAvailability, hasPart, citation, isControl
- **Thing** (10): additionalType, description, disambiguatingDescription, identifier, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 9, direct 1, external 19

## Worked example

See `worked_example.md` (next to this report).
