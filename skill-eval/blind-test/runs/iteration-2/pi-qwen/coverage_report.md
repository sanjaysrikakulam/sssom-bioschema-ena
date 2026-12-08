# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000053 (field-level crosswalk)

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 93 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:closeMatch` 1, `skos:exactMatch` 5, `skos:relatedMatch` 10

No-match rows: 51 unmapped source properties, 25 target fields without a source.

Target status counts: conditional 14, direct 1, external 25, lookup 2

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional) | anatomicalStructure: Applies when the value is an anatomical part (organ or tissue); a cell or a free substance is not a valid value for the target, which excludes cells ; write AnatomicalStructure/DefinedTerm/URL value as its name or label -> Text ; single value, no regex on target ; value that is a cell type or substance only -> submitter for review |
| lifestage | mandatory | **lookup** | developmentalStage (closeMatch, lookup) | developmentalStage: Condition: the stage refers to the source organism at the time of sample collection ; developmentalStage (Text \| QuantitativeValue \| DefinedTerm) -> Text (QuantitativeValue written as its value and unit) ; target is a controlled list of 23 allowed values (adult, egg, embryo, gametophyte, juvenile, larva, pupa, spore-bearing structure, sporophyte, vegetative cell, vegetative structure, zygote, plus not-applicable and missing codes); match by controlled-vocabulary lookup ; a free value that fits no allowed value goes to the submitter; never force-fit |
| project name | mandatory | **conditional** | project (relatedMatch, conditional) | project: Condition: the project is the one within which the sequencing was organised (the submitter confirms; the sample's own research project is not necessarily that project) ; project (ResearchProject) -> ResearchProject.name -> Text ; target multiplicity is 'multiple': one value per project name ; if the referent is ambiguous, the value goes to the submitter |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: Condition: the Person/Organization value denotes who collected the specimen (the property's declared meaning) ; collector (Person -> Person.name; Organization -> Organization.name) -> Text ; single value, no regex on target ; a value for another role (submitter, contributor) does not feed this field |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: Only when the date is that of the collection event itself, the default reading of dateCollected ('the date on which the sample was collected') ; dateCollected (Date \| DateTime) -> ISO-8601 truncated to what the target regex allows (YYYY-MM-DD with optional time to the second, optional Z, optional +hh:mm offset; no fractional seconds) ; must be a real calendar date and match the target regex, or be one of the target's not-applicable/missing codes ; a DateTime with non-zero fractional seconds -> the value goes to the submitter (the target cannot store it); an earlier ex-situ origin selects original_collection_date instead (see that row) |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | locationOfOrigin: Only when locationOfOrigin is a GeoCoordinates (not a Place or Text) ; locationOfOrigin.geo.latitude -> decimal degrees WGS84, -90..90, rounded to at most 8 decimal places ; must match the target regex ^[+-]?[0-9]+.?[0-9]{0,8}$, or one of the target's not-applicable/missing codes ; without a GeoCoordinates value, no value from this property; the field then goes to the submitter |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | locationOfOrigin: Only when locationOfOrigin is a GeoCoordinates (not a Place or Text) ; locationOfOrigin.geo.longitude -> decimal degrees WGS84, -180..180, rounded to at most 8 decimal places ; must match the target regex ^[+-]?[0-9]+.?[0-9]{0,8}$, or one of the target's not-applicable/missing codes ; without a GeoCoordinates value, no value from this property; the field then goes to the submitter |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Only when locationOfOrigin is a Place or Text that names a region/locality (not a bare country, not coordinates) ; Place.name (or the Text value) -> Text, arranged as 'region name followed by locality name' per the target's wording ; single value, no regex ; a value that is only a country, or only coordinates, is not used for this field |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: No condition: both describe the habitat/ecosystem of the collection site ; environmentalSystem (Text) -> Text as-is; use EnvO terms where possible, as the target requests ; single value ; a free-text habitat the submitter prefers to normalise to EnvO goes to the submitter |
| sex | mandatory | **direct** | sex (exactMatch, direct) | sex: No condition: same referent (the organism the sample was obtained from) and same event (collection) ; sex (Text \| DefinedTerm \| URL) -> Text: keep Text as-is, write DefinedTerm/URL as its label ; single value, no regex on target ; a value ENA cannot interpret as a sex goes to the submitter |
| geographic location (country and/or sea) | mandatory | **lookup** | locationOfOrigin (relatedMatch, lookup) | locationOfOrigin: Condition: the origin has a country or sea ; Place -> its country (a country-level place, or the country of the place's coordinates); Text -> the country named -> one of the 294 INSDC country/sea names ; controlled-vocabulary lookup against the target's TEXT_CHOICE list (INSDC country list) ; a country name not in the list goes to the submitter; never force-fit |
| collecting institution | mandatory | **conditional** | collector (relatedMatch, conditional) | collector: Only when the collector value is an Organization (or a Person whose affiliation is given) ; collector: Organization -> name and address; Person -> Person.affiliation (when present) -> Text in the target's format 'Institute Name, Institute Address' ; single value ; a Person without an affiliation, or an Organization without an address, leaves the field to the submitter |
| specimen_voucher | recommended | **external** | — | Recommended field: identifier of the voucher specimen retained after sequencing. No BioSchemas property corresponds; the submitter must supply it. |

### Source properties without a target in `ERC000053:CHECKLIST_SET`

- **BioSample** (4): scientificName, anatomicalSystem, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (31): additionalProperty, alternateIdentifier, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyTitle, studyID, sampleAvailability, isRelatedTo, hasPart, isPartOf, citation, isControl
- **Thing** (11): additionalType, description, disambiguatingDescription, identifier, image, mainEntityOfPage, name, potentialAction, sameAs, subjectOf, url

Optional fields (29): conditional 5, external 24

## BioSchemas BioSample 0.2-DRAFT to ENA sample object (SRA sample XML fields outside any checklist)

File: `bioschemas-biosample-0.2-draft_to_ena-sample-object.sssom.tsv` (next to its set config) · version 0.1.0 · 63 rows

Positive rows per predicate: `skos:exactMatch` 4, `skos:relatedMatch` 1

No-match rows: 57 unmapped source properties, 1 target fields without a source.

Target status counts: conditional 1, direct 3, external 1, lookup 1

### Target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| TAXON_ID | mandatory | **lookup** | scientificName (relatedMatch, lookup) | scientificName: No condition: the taxon of the sampled organism ; scientificName (Text \| DefinedTerm; DefinedTerm -> its label) -> NCBI Taxonomy ID by controlled-vocabulary lookup (INSDC/NCBI taxonomy) ; the target expects an NCBI Taxon ID ; a name not found in the taxonomy database goes to the submitter (an unregistered name has no NCBI ID) |
| SCIENTIFIC_NAME | optional | **conditional** | scientificName (exactMatch, conditional) | scientificName: No condition ; scientificName (Text) as-is; DefinedTerm written as its label ; single Text; the target asks for a name 'or synonym that is tracked in the INSDC Taxonomy database' ; a name not tracked in the INSDC taxonomy is flagged to the submitter |
| COMMON_NAME | optional | **external** | — | The GenBank common name of the organism (e.g. 'human', 'mouse'). The BioSchemas BioSample type has no common-name property (scientificName feeds SCIENTIFIC_NAME and, by lookup, TAXON_ID); the submitter must supply the common name. |
| TITLE | optional | **direct** | name (exactMatch, direct) | name: No condition: the sample's own name (not a page name) ; name (Text) as-is ; single Text, short enough for a display title ; an overly long name is shortened only by the submitter's choice - never silently |
| DESCRIPTION | optional | **direct** | description (exactMatch, direct) | description: No condition: both describe the sample record itself ; description (Text) as-is ; single Text ; a text that describes the page rather than the sample goes to the submitter |
| alias | optional | **direct** | name (exactMatch, direct) | name: No condition: the name must be unique within the submitter's submission account ; name (Text) as-is, or a project-prefixed variant chosen by the submitter ; single Text; the XSD requires uniqueness within the submission account ; if the name is not unique in the account, the submitter must disambiguate - never done silently |

## Worked example

See `worked_example.md` (next to this report).
