# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000053

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 92 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:closeMatch` 1, `skos:exactMatch` 5, `skos:relatedMatch` 12

No-match rows: 49 unmapped source properties, 24 target fields without a source.

Target status counts: conditional 14, direct 4, external 24

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **direct** | anatomicalStructure (broadMatch, direct) | anatomicalStructure: Copy the label of the organ or tissue value; a DefinedTerm or URL is written as its label. ; The target also accepts substances arising from the organism, which anatomicalStructure cannot express; an organ or tissue value is a valid organism_part value. ; A value that is not an organ or tissue (e.g. a cell type) -> submitter. |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: Only when the value names a life stage: match the Text or DefinedTerm label to the target 23-value list (adult, egg, embryo, gametophyte, juvenile, larva, pupa, spore-bearing structure, sporophyte, vegetative cell, vegetative structure, zygote, plus the missing/not-provided values); else -> submitter. ; DefinedTerm or URL -> its label. ; A QuantitativeValue (an age) does not by itself select a lifestage -> submitter, never converted. |
| project name | mandatory | **conditional** | project (relatedMatch, conditional), studyTitle (relatedMatch, conditional) | project: Only when project is the sequencing project within which the sample was collected and sequenced: take the ResearchProject name (or its URL/label) as project_name. ; If the record names several projects, the sequencing project is the one named; if none of them is the sequencing project -> submitter. ; Precedence with the studyTitle row: this row applies first when project is the sequencing project. / studyTitle: Only when the study is the sequencing project and no project name is available: copy the studyTitle text as project_name. ; If the study title or studyID refers to another study -> no value. ; Precedence: the project row applies first, then this row. |
| collected_by | mandatory | **direct** | collector (exactMatch, direct) | collector: Write the Person or Organization as its name/label and copy that text to collected_by. ; If the record gives both a person and an institution, collected_by takes the person name and collecting_institution takes the institution (see that row). |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: Date or DateTime -> ISO 8601 text accepted by the target regex; precision may be right-truncated (YYYY, YYYY-MM, YYYY-MM-DD, with optional Thh:mm[:ss]Z). ; A timezone offset is converted to UTC for the same instant (the target regex does not accept +hh:mm); a fractional second cannot be stored -> submitter. ; Only the sample own collection date: an earlier ex-situ origin date is a different event and goes to original_collection_date, which this source does not carry -> submitter. |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | locationOfOrigin: Default event: only when locationOfOrigin is a GeoCoordinates with latitude: convert to decimal degrees WGS84, range -90..90, and validate against the target regex. ; A Place or Text without coordinates -> no value (submitter). ; Joint with the geographic_location_longitude row: emit both or neither. |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | locationOfOrigin: Default event: only when locationOfOrigin is a GeoCoordinates with longitude: convert to decimal degrees WGS84, range -180..180, and validate against the target regex. ; A Place or Text without coordinates -> no value (submitter). ; Joint with the geographic_location_latitude row: emit both or neither. |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Default event: build region followed by locality from Place.address (addressRegion and addressLocality) or from a Text value that names both; copy as text. ; Only a country name, or no region/locality -> submitter. |
| habitat | mandatory | **direct** | environmentalSystem (exactMatch, direct) | environmentalSystem: Copy the habitat description text; a DefinedTerm or URL is written as its term label or name. ; A URL that cannot be resolved to a term name -> submitter. |
| sex | mandatory | **direct** | sex (exactMatch, direct) | sex: Copy a Text value; a DefinedTerm or URL is written as its label or term name (e.g. female). ; A value that is not a sex (e.g. a URL to a page without a term) -> submitter. |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Default event (the record is not an ex-situ specimen with an earlier origin): take the country from Place.address (addressCountry) or from a Place/Text value that names the country, and match it to the target 294-value INSDC country/sea list. ; No match, only a locality, or only coordinates -> submitter (do not guess). ; If the record documents an earlier zoo, botanic-garden or culture-collection origin, the value selects original_geographic_location instead (see that row). |
| collecting institution | mandatory | **conditional** | collector (relatedMatch, conditional) | collector: Only when the collector value is an Organization: write its name (and address if present) as collecting_institution. ; A Person value does not itself name the institution the person belongs to; an affiliation, if given, is a different part of the Person and is not asserted -> submitter. |
| specimen_voucher | recommended | **external** | — | Voucher identifier of the physical specimen: no source property carries a voucher with that role. The submitter supplies it. |

### Source properties without a target in `ena-checklist:ERC000053`

- **BioSample** (4): scientificName, anatomicalSystem, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (30): additionalProperty, alternateIdentifier, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, isRelatedTo, hasPart, isPartOf, citation, isControl
- **Thing** (10): additionalType, description, disambiguatingDescription, identifier, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 6, external 23

## Worked example

See `worked_example.md` (next to this report).
