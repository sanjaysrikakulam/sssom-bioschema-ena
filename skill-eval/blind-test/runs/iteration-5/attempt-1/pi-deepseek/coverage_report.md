# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA checklist ERC000053

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.1 · 89 rows

Positive rows per predicate: `skos:closeMatch` 2, `skos:exactMatch` 7, `skos:narrowMatch` 21

No-match rows: 46 unmapped source properties, 13 target fields without a source.

Target status counts: conditional 25, direct 4, external 13

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (closeMatch, conditional) | anatomicalStructure: Only when the anatomicalStructure value is an organ, tissue or other part that the target's 'part of organism's anatomy or substance' covers; value = the term name (DefinedTerm -> name, URL -> name if the record gives one, else the IRI as text) ; a cell or cell line (the target explicitly excludes cells) -> submitter; a bare URL with no resolvable name -> submitter |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: Only when the developmental stage matches one of the target's 12 life-stage values (adult, egg, embryo, gametophyte, juvenile, larva, pupa, spore-bearing structure, sporophyte, vegetative cell, vegetative structure, zygote) after matching the source term's name; value = the target list value (the other 11 target values are missing-data markers, used only by the submitter) ; a stage not in the list, an age without a stage, or a QuantitativeValue -> submitter; never the nearest list value |
| project name | mandatory | **direct** | project (exactMatch, conditional), studyTitle (exactMatch, direct) | project: Only when project.name is present; value = ResearchProject.name as text ; no name -> the next alternative (studyTitle); several projects -> one entry per project, duplicates removed; conflicting names -> submitter. Precedence: studyTitle is tried first; this row applies only when studyTitle yields no value. / studyTitle: Copy the study title as the project name ; empty -> the next alternative (project.name); several study titles -> one entry each, duplicates removed. Precedence: this row first; project.name only when this yields no value. |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: Each collector value as its name (Person/Organization -> name); several collectors -> one entry per collector, duplicates removed, joined as one text for the single-valued target ; an agent without a name -> submitter; contradicting names for one collector -> submitter |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: Date or DateTime -> ISO 8601 text in the target's form (YYYY, YYYY-MM, YYYY-MM-DD, or YYYY-MM-DDThh:mm[:ss][Z\|+hh]); validate against the target regex ; a value the regex rejects (fractional seconds, a +hh:mm offset, a non-ISO string, an interval form the target does not allow) -> submitter, never truncated; empty -> the mandatory field goes to the submitter |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: Only when locationOfOrigin is a GeoCoordinates (or a Place with geo = GeoCoordinates) that gives latitude; value = GeoCoordinates.latitude as decimal degrees, WGS 84, validated against the target regex (at most 8 decimals) ; a Place with only text/address, a GeoShape, or a line -> no value here (a line feeds the start/end rows only); an out-of-range or non-numeric latitude, or a value needing projection -> submitter ; a value the record documents as the original collection site of a zoo/botanic-garden/culture-collection specimen -> original_geographic_location_latitude only, not here |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: Only when locationOfOrigin is a GeoCoordinates (or a Place with geo = GeoCoordinates) that gives longitude; value = GeoCoordinates.longitude as decimal degrees, WGS 84, validated against the target regex (at most 8 decimals) ; a Place with only text/address, a GeoShape, or a line -> no value here (a line feeds the start/end rows only); an out-of-range or non-numeric longitude, or a value needing projection -> submitter ; a value the record documents as the original collection site of a zoo/botanic-garden/culture-collection specimen -> original_geographic_location_longitude only, not here |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: Only when the place has an address with addressRegion and addressLocality (Place.address or GeoCoordinates.address, a PostalAddress); value = addressRegion followed by addressLocality, joined in that order with ' \| ' ; a locality without a region, a bare Place.name, a text location, or a postal address with only a street -> submitter (never split invented parts) ; a value the record documents as the original collection site of a zoo/botanic-garden/culture-collection specimen -> original_geographic_location only, not here |
| habitat | mandatory | **direct** | environmentalSystem (exactMatch, direct) | environmentalSystem: Value as text: a DefinedTerm -> its name, a URL -> the IRI (or the term name if the record gives one); free text passes through ; free text that names no environment is still passed through (the target has no value list, but an EnvO term is preferred) |
| sex | mandatory | **direct** | sex (exactMatch, direct) | sex: Copy the value as text; a DefinedTerm -> its name, a URL -> the term name if the record gives one, else the IRI as text ; the target has no value list, so a value outside a vocabulary is still passed through |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: Only when the place's address (Place.address or GeoCoordinates.address) gives addressCountry, or a GeoShape gives addressCountry, or a Place.name is exactly a country/sea name; value = the addressCountry text or Country name converted to the exact INSDC country-or-sea list value (ISO 3166-1 alpha-2/alpha-3 codes and common names are matched to the list) ; a name not in the 294-value list, a historical or differently spelled name, or no address -> submitter (never the closest list value) ; a value the record documents as the original collection site of a zoo/botanic-garden/culture-collection specimen -> original_geographic_location only, not here |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional, joint) | collector: Only together with the collector -> collected_by row, using the same collected-by agent; value = the institution the collector belongs to: a Person -> Person.affiliation (Organization) name and PostalAddress; an Organization collector -> that organization's name and address; format 'Institute Name, Institute Address' ; no affiliation -> submitter (never another collector's institution) |
| specimen_voucher | recommended | **external** | — | The target identifies the physical specimen that remains after sequencing, a different object than the sample. Owner decision 9: alternateIdentifier does not feed it. Candidate: isRelatedTo with a confirmed specimen link and its collection identifier; not asserted. |

### Source properties without a target in `ERC000053:checklist`

- **BioSample** (4): scientificName, anatomicalSystem, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (27): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, hasPart, isPartOf, citation, isControl
- **Thing** (10): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, sameAs, subjectOf, url

Optional fields (29): conditional 16, direct 1, external 12

## BioSchemas BioSample 0.2-DRAFT to ENA sample-core XSD fields

File: `bioschemas-biosample-0.2-draft_to_ena-sample-core.sssom.tsv` (next to its set config) · version 0.1.1 · 7 rows

Positive rows per predicate: `skos:exactMatch` 3, `skos:narrowMatch` 1, `skos:relatedMatch` 2

No-match rows: 0 unmapped source properties, 1 target fields without a source.

Target status counts: conditional 4, direct 1, external 1

### Target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| TAXON_ID | mandatory | **conditional** | taxonomicRange (narrowMatch, conditional), scientificName (relatedMatch, lookup) | taxonomicRange: Only when taxonomicRange is a Taxon (or DefinedTerm) that carries an NCBI Taxonomy identifier, given as its identifier/URL or as a numeric taxon id; value = the NCBI taxon id (digits) ; a taxon name or a non-NCBI identifier -> the next alternative (scientificName lookup); several taxa -> submitter. Precedence: this row first; the lookup row only when no typed NCBI id is present. / scientificName: LOOKUP: NCBI Taxonomy (https://www.ncbi.nlm.nih.gov/taxonomy) with scientificName as input; value = the returned NCBI taxon id ; no unique match, several matches, or a name not in the database -> submitter. A lower row applies only when the higher taxonomicRange row gives no verified id. |
| SCIENTIFIC_NAME | optional | **conditional** | scientificName (exactMatch, conditional) | scientificName: Copy the full scientific name as text; a DefinedTerm -> its name ; a name that is not tracked in the INSDC Taxonomy database -> submitter (the target asks for a name or synonym tracked there); a name with an authority or qualifier the target cannot hold -> submitter |
| COMMON_NAME | optional | **external** | — | No source property records the vernacular (common) name of the organism; scientificName is the scientific name. The submitter must supply COMMON_NAME or leave the optional field empty. |
| TITLE | optional | **conditional** | name (exactMatch, conditional) | name: Copy the item name as the title text ; an absent name -> submitter; a name too long or unsuitable as a display title -> submitter (the value is never truncated) |
| DESCRIPTION | optional | **direct** | description (exactMatch, direct) | description: Copy the description text ; a TextObject -> its text; empty -> the optional field stays empty |
| alias | optional | **conditional** | identifier (relatedMatch, conditional) | identifier: Only when the submitter confirms that the identifier value is the submitter-designated name to use as the ENA alias (a confirmed alias), or the record gives a local name as an identifier; value = the identifier text, checked for uniqueness within the submission account ; a database accession, a DOI, or another object's identifier -> submitter; several candidates -> submitter |

## Worked example

See `worked_example.md` (next to this report).
