# Coverage report

## BioSample 0.2-DRAFT (BioSchemas) to ENA sample checklist ERC000053 (Tree of Life)

File: `biosample-0.2-DRAFT_to_ERC000053.sssom.tsv` (next to its set config) · version 0.1.0 · 91 rows

Positive rows per predicate: `skos:closeMatch` 1, `skos:exactMatch` 6, `skos:narrowMatch` 10

No-match rows: 49 unmapped source properties, 25 target fields without a source.

Target status counts: conditional 16, direct 1, external 25

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (narrowMatch, conditional) | anatomicalStructure: anatomicalStructure -> the part name (AnatomicalStructure/DefinedTerm written as its name) ; condition: only values that name the part (organ/tissue/substance) the biomaterial was derived from; a value naming a cell line does not feed this field (the target excludes cells) - submitter decides |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage -> text (a DefinedTerm value written as its name) ; condition: the value must be one of the 23 declared lifestage values (adult, egg, embryo, juvenile, larva, pupa, ...) or be mapped to one by the submitter |
| project name | mandatory | **conditional** | project (exactMatch, conditional) | project: project.name (ResearchProject) -> text ; Level 2: object -> its name ; condition (confirms): the project this sample belongs to; the target may hold multiple project names (multiplicity multiple) while the source property is single-valued |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector -> the agent's name (Person.name / Organization.name) ; Level 2: object -> its name ; condition (confirms): the agent is the collector of this sample; the agent's institution does not go here (it belongs to collecting_institution, see that row; one agent per role) |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected -> ISO 8601 date/datetime text ; Level 2: Date/DateTime -> ISO text (both sides are already ISO 8601) ; condition (confirms): the collection must be the one done with the intention of sequencing; a date from an earlier collection event (e.g. a zoo/culture-collection specimen) does not feed this field - it belongs to original_collection_date, which stays submitter-supplied |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.geo.latitude (GeoCoordinates) -> decimal degrees in WGS 84 ; Level 2: Number/Text -> decimal-degree text ; condition (confirms): locationOfOrigin is a GeoCoordinates (a bare Place name carries no coordinates) ; part of the locationOfOrigin group: the other locationOfOrigin rows feed the sibling fields from the same value |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.geo.longitude (GeoCoordinates) -> decimal degrees in WGS 84 ; Level 2: Number/Text -> decimal-degree text ; condition (confirms): locationOfOrigin is a GeoCoordinates (a bare Place name carries no coordinates) ; part of the locationOfOrigin group: the other locationOfOrigin rows feed the sibling fields from the same value |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin (Place) -> PostalAddress.addressRegion + " " + PostalAddress.addressLocality, or the Place name when no address parts are present ; Level 2: the two named components, composed in the target's format ; condition (confirms): locationOfOrigin is a Place carrying a region/locality (a GeoCoordinates value alone gives none) ; part of the locationOfOrigin group: the other locationOfOrigin rows feed the sibling fields from the same value |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem -> text (a DefinedTerm value, e.g. an EnvO term, written as its name) ; condition (confirms): the value describes the habitat/ecosystem of this sample's collection location |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex -> text (a DefinedTerm value written as its name) ; Level 2: Text\|URL\|DefinedTerm -> free text ; condition (confirms): the value is the sex of the organism this sample derives from, not of another individual |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin (Place) -> PostalAddress.addressCountry (a Country written as its name) ; Level 2: Country/Text -> the INSDC country or sea name ; condition (confirms): locationOfOrigin is a Place carrying an addressCountry, and the name is mapped onto the target's INSDC country/sea list (294 values; a sea name has no ISO counterpart) ; part of the locationOfOrigin group: the other locationOfOrigin rows feed the sibling fields from the same value |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector (Person) -> Person.affiliation.name; when the collector is an Organization, the collector object itself written as its name (+ address if the markup provides one, e.g. via PostalAddress) ; condition (confirms): the organization is the collector's institution; the target's "Institute Name, Institute Address" format - the address part is not declared by the source, so it is submitter-supplied ; one agent per role: the same agent that feeds collected_by |
| specimen_voucher | recommended | **external** | — | No source property can feed this field. It is the unique identifier of the physical specimen voucher that remains after sequencing (institution_code:collection_code:voucher_id, INSDC biocollections vocabulary). No BioSample property records a specimen voucher. The submitter / collection registry supplies the value. |

### Source properties without a target in `ERC000053:ERC000053`

- **BioSample** (4): scientificName, anatomicalSystem, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (30): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyTitle, studyID, sampleAvailability, isRelatedTo, hasPart, isPartOf, citation, isControl
- **Thing** (10): additionalType, description, disambiguatingDescription, identifier, image, mainEntityOfPage, potentialAction, sameAs, subjectOf, url

Optional fields (29): conditional 4, direct 1, external 24

## Worked example

See `worked_example.md` (next to this report).
