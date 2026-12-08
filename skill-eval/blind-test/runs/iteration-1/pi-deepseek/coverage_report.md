# Coverage report

## BioSchemas BioSample (0.2-DRAFT) to ENA Tree of Life sample checklist (ERC000053)

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 1.0.0 · 91 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:closeMatch` 4, `skos:exactMatch` 7, `skos:narrowMatch` 1, `skos:relatedMatch` 8

No-match rows: 47 unmapped source properties, 23 target fields without a source.

Target status counts: conditional 15, direct 4, external 23

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **direct** | anatomicalStructure (broadMatch, direct) | anatomicalStructure: anatomicalStructure as DefinedTerm or URL -> its name/label text ; validate against the ENA guidance: organ or tissue (substances are also accepted); a cell-level value does not belong here |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage Text -> match to one of the 23 allowed ENA lifestage values (case-insensitive, exact label preferred) ; DefinedTerm/URL -> name/label before matching ; QuantitativeValue (an age) or a stage that is not in the list -> no value, report it for review instead of inventing a class ; empty -> no value (mandatory field, submitter answers) |
| project name | mandatory | **conditional** | project (exactMatch, conditional), studyTitle (exactMatch, conditional) | project: project as ResearchProject -> its name (schema:name) or, if it has none, its identifier as text ; precedence: this row first; the studyTitle row applies only when this one yields no name ; empty -> no value (mandatory field, submitter answers) / studyTitle: studyTitle Text -> the title as is ; only when the project row yields no name ; several titles -> review: ENA project_name is multiple, but one sample belongs to one sequencing project |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector as Organization -> its name ; collector as Person -> given name + family name ; several collectors -> join with '; ' (ENA collected_by is single-valued free text) ; empty -> no value (mandatory field, submitter answers) |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected Date -> YYYY-MM-DD ; DateTime -> ISO 8601, dropping fractional seconds (ENA's regex allows seconds and a Z or hh offset, not fractions) and reporting the loss ; validate against ENA's collection date regex; an empty or unknown date uses one of its missing-value terms ('not collected', 'not provided', 'missing: ...') ; only when the date is the collection event of this sample; a documented earlier origin of an ex-situ specimen is a different event and goes to original_collection_date by submitter decision |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | locationOfOrigin: only when the value is GeoCoordinates with both latitude and longitude, or a Place whose geo has both, and the record identifies this as the sampling event -> latitude in decimal degrees WGS84, -90..90, plain decimal with '.' and no degree sign, matching ENA's regex ; Text-only or Place without geo -> no value for this row (the region row may still apply) ; ex-situ origin -> use the original_geographic_location_latitude row instead ; joint with the geographic_location_longitude row: emit both or neither |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | locationOfOrigin: only when the value is GeoCoordinates with both coordinates, or a Place whose geo has both, and the record identifies this as the sampling event -> longitude in decimal degrees WGS84, -180..180, plain decimal, matching ENA's regex ; after the sign convention: East positive, West negative ; joint with the geographic_location_latitude row: emit both or neither |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (closeMatch, conditional) | locationOfOrigin: Place -> 'region name \| locality name' built from name and address (addressLocality, addressRegion) ; Text -> the text as is when it names a region and a locality ; GeoCoordinates only -> no value (coordinates are not a place name) ; ex-situ origin -> original_geographic_location instead ; empty -> no value (mandatory field, submitter answers) |
| habitat | mandatory | **direct** | environmentalSystem (exactMatch, direct) | environmentalSystem: environmentalSystem Text -> the text as is ; DefinedTerm or URL -> its name/label; keep the ENVO IRI next to the label if the submitter wants traceability ; empty -> no value (mandatory field, submitter answers) |
| sex | mandatory | **direct** | sex (exactMatch, direct) | sex: sex as Text -> the text as is ; sex as DefinedTerm or URL -> its name/label ; empty or 'unknown' -> no value; the submitter answers, the field is mandatory |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (closeMatch, conditional) | locationOfOrigin: Address.country, or the country named in a Text value -> the matching name from the INSDC country list (294 allowed values, exact spelling) ; no address country, or a name that is not in the INSDC list (historical or non-standard names) -> no value, the submitter chooses from the list ; ex-situ origin -> original_geographic_location instead |
| collecting institution | mandatory | **conditional** | collector (closeMatch, conditional) | collector: only when collector is an Organization, or the markup states the collector's affiliation -> 'Institute Name, Institute Address' ; collector as a Person with no affiliation in the record -> no value, the submitter supplies the institution |
| specimen_voucher | recommended | **external** | — | No BioSchemas property is defined as the voucher identifier of the specimen that remains after sequencing. alternateIdentifier can carry an institution:collection:voucher id, but the link must be confirmed. The field is recommended, so the submitter should supply it. |

### Source properties without a target in `enabrowser:ERC000053`

- **BioSample** (4): scientificName, anatomicalSystem, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (28): additionalProperty, alternateIdentifier, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contributor, contactPoint, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, hasPart, isPartOf, citation, isControl
- **Thing** (10): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, sameAs, subjectOf, url

Optional fields (29): conditional 6, direct 1, external 22

## Worked example

See `worked_example.md` (next to this report).
