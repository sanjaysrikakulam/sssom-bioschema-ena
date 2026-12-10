# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000053

File: `biosample-0.2-draft_to_erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 91 rows

Positive rows per predicate: `skos:closeMatch` 2, `skos:exactMatch` 5, `skos:narrowMatch` 23, `skos:relatedMatch` 1

No-match rows: 44 unmapped source properties, 16 target fields without a source.

Target status counts: conditional 23, direct 2, external 16, lookup 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (exactMatch, conditional) | anatomicalStructure: Value = AnatomicalStructure.name \| DefinedTerm.name (Text as is) ; The target 'excludes cells': a value that names a cell / cell line is filtered (-> submitter, never silently transferred) ; organ/tissue text carries over unchanged |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: Value = DefinedTerm.name \| Text as is -> one of the 23 lifestage values ; QuantitativeValue (an age number) -> no value, submitter ; Text not in the 23-value list -> no value, submitter |
| project name | mandatory | **direct** | project (narrowMatch, conditional), studyTitle (exactMatch, direct) | project: Value = ResearchProject.name of each project (component of the project object) ; Multiple projects -> one entry per project (field is multi-valued) ; project without a name -> no value, submitter ; Alternative to the studyTitle row, which has NO precedence over this one (this row is first); a studyTitle value applies only when no project name exists / studyTitle: Value = studyTitle Text as is (one entry) ; Alternative to the project row, which has precedence; applies only when no verified project name exists; a study title different from a verified project name -> submitter |
| collected_by | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: Value = Person.name \| Organization.name of the collector ; Only the collector of THIS sample (C2); multiple collectors -> submitter picks one ; Alternative to the maintainer row, which has precedence; conflicting verified names -> submitter |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: Value = dateCollected (Date or DateTime) -> ISO 8601 text ; Real calendar date; a timezone offset is converted to UTC for the same instant; interval start <= end, else review ; Only the default event: the collection of this sample (C5); if C4 documentation shows an earlier collection of the material, this value goes to original_collection_date instead ; value belonging to a different event -> review |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: Value = GeoCoordinates.latitude of the origin point (Place with coordinates -> the coordinates; Text -> no value) ; Only a single origin point (an ordered line / area / several points -> none) ; WGS84 decimal degrees, signed (North +/South -), <= 8 decimal places (more -> round if meaning-keeping, else review) ; must match the target regex ; joint with longitude (partner row): same point; latitude without longitude -> no value, submitter |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: Value = GeoCoordinates.longitude of the origin point (Place with coordinates -> the coordinates; Text -> no value) ; Only a single origin point ; WGS84 decimal degrees, signed (East +/West -), <= 8 decimal places ; must match the target regex ; joint with latitude (partner row): same point |
| geographic location (region and locality) | mandatory | **external** | — | The region-and-locality text of the origin is established only partly by the source: a locationOfOrigin Place name or free text can name a region/locality, but no project rule states how to split it, and the same value feeds the country lookup. Submitter supplies 'specific region name followed by locality name'. |
| habitat | mandatory | **conditional** | environmentalSystem (closeMatch, conditional) | environmentalSystem: Value = environmentalSystem (Text \| DefinedTerm.name) -> one EnvO term label where possible (the target says 'use EnvO terms where possible') ; free text that is not an EnvO term -> the text itself ONLY if the submitter accepts it; otherwise submitter ; Multiple values -> review ; only candidate row (no C1 key for habitat exists) |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: Text as is ; DefinedTerm.name \| URL -> its label, only when the label is a sex value; a URL without a resolvable label -> no value, submitter ; the field is free text (no value list in the checklist), so a resolvable value always fits |
| geographic location (country and/or sea) | mandatory | **lookup** | locationOfOrigin (relatedMatch, lookup) | locationOfOrigin: Value = Country.name \| AdministrativeArea (country-level) name of the origin \| free text naming a country/sea ; LOOKUP:insdc-country-list:the name -> exact INSDC list label (294 values, http://insdc.org/country.html) ; a sea/ocean name must be an INSDC sea label; a non-country, non-sea text -> no value, submitter ; Place without a country -> no value, submitter |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional, joint) | collector: Value = Organization.name when the collector is an Organization ; collector is a Person -> the institution it belongs to, confirmed by the record or submitter; unstated -> no value, submitter ; joint with collected_by (partner row): both from the same collector, pairing from target definition (format 'Institute Name, Institute Address') |
| specimen_voucher | recommended | **external** | — | Names the physical specimen that REMAINS after sequencing - a different object than this sample; no source property (and no C1 key, by design) can supply it (owner decision 9 excludes alternateIdentifier). Submitter supplies 'institution_code:collection_code:voucher_id'. |

### Source properties without a target in `ERC000053:checklist`

- **BioSample** (4): scientificName, anatomicalSystem, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (26): alternateIdentifier, keywords, datePublished, dateModified, dateCreated, dateProcessed, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, isRelatedTo, hasPart, isPartOf, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, potentialAction, sameAs, subjectOf, url

Optional fields (29): conditional 14, direct 1, external 14

## Worked example

See `worked_example.md` (next to this report).
