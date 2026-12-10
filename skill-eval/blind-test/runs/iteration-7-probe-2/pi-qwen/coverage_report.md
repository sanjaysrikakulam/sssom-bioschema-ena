# Coverage report

## BioSchemas BioSample (0.2-DRAFT) to ENA sample checklist ERC000053 (Tree of Life Checklist)

File: `biosample-0.2-draft_to_erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 91 rows

Positive rows per predicate: `skos:closeMatch` 2, `skos:exactMatch` 6, `skos:narrowMatch` 27

No-match rows: 42 unmapped source properties, 14 target fields without a source.

Target status counts: conditional 24, direct 3, external 14, lookup 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | scientificName (narrowMatch, conditional), anatomicalSystem (narrowMatch, conditional), anatomicalStructure (narrowMatch, conditional), cellType (narrowMatch, conditional) | scientificName: scientificName (Text; a DefinedTerm written as its name) -> the organism's scientific name as free text ; precedence: after the anatomicalStructure and anatomicalSystem rows / anatomicalSystem: anatomicalSystem (AnatomicalSystem or DefinedTerm written as its name) -> the system name as free text ; precedence: after the anatomicalStructure row / anatomicalStructure: anatomicalStructure (AnatomicalStructure or DefinedTerm written as its name) -> the structure name as free text ; precedence: before the anatomicalSystem and scientificName rows / cellType: cellType (Text; a DefinedTerm written as its name) -> the cell type / lineage name as free text ; precedence: after the anatomicalStructure, anatomicalSystem and scientificName rows |
| lifestage | mandatory | **conditional** | developmentalStage (exactMatch, conditional), isControl (narrowMatch, conditional) | developmentalStage: developmentalStage (Text; a QuantitativeValue or DefinedTerm written as its label) -> the age class / life stage as text ; precedence: this row first; the isControl row applies only when it is absent / isControl: isControl when it is true and the sample is the checklist's control sample: the literal value 'missing: control sample' (no other conversion) ; precedence: after the developmentalStage row, which feeds lifestage first |
| project name | mandatory | **external** | — | candidate considered: project.name (ResearchProject, 'name of the project' per the pinned schemaorg_ResearchProject.html) is the project's own name, but the field is 'name of the project within which the SEQUENCING was organized' - the sequencing project, which is not necessarily the sample's research project (a sample can be shared across sequencing projects; the record names its research project, not the sequencing organisation's project name). The referents coincide only for some records and no condition can confirm which; not asserted even under 'assert'. studyTitle is likewise the study's title, not the sequencing project name -> submitter input |
| collected_by | mandatory | **direct** | collector (exactMatch, direct) | collector: collector (Person or Organization) written as its name (several names joined if the field admits a list) |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected (Date/DateTime) -> ISO 8601 date/time text ; event routing: the value feeds collection_date unless the record or the submitter documents an earlier collection, in which case it feeds original_collection_date (convention C13, protocol/conventions.md) |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin when its value is a GeoCoordinates or a Place: GeoCoordinates.latitude (or Place.geo.latitude / Place.geoCoordinates.latitude) -> decimal degrees, WGS84 ; joint with the geographic_location_longitude row (the same coordinates object feeds both, or neither) |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin when its value is a GeoCoordinates or a Place: GeoCoordinates.longitude (or Place.geo.longitude / Place.geoCoordinates.longitude) -> decimal degrees, WGS84 ; joint with the geographic_location_latitude row (the same coordinates object feeds both, or neither) |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin when its value is a Text place description, or a Place written as its name (Place.name, or a PostalAddress region/street part) -> 'specific region name followed by the locality name' |
| habitat | mandatory | **lookup** | environmentalSystem (closeMatch, lookup) | environmentalSystem: environmentalSystem (Text; a URL or DefinedTerm written as its name or label) -> the EnvO habitat term (lookup: free text or a term from another vocabulary is resolved to the INSDC EnvO term the field asks for) |
| sex | mandatory | **direct** | sex (exactMatch, direct) | sex: sex (Text; a URL or DefinedTerm written as its name or label) -> biological sex as text |
| geographic location (country and/or sea) | mandatory | **external** | — | the country or sea of the collection location from the INSDC country list. Candidate considered: a named Place's country (Place.address.addressCountry / Place.geo, per the pinned Place definition) - but that is a component of a Place value, the target is a controlled INSDC country/sea name, and the source carries no guarantee the value is a country or a sea (a Place can be anywhere, including the sea, which the list also admits). The conversion (a place's country of origin -> the list's spelling) can lose meaning and needs the external list, and no source property names a country or sea directly; not asserted even under 'assert'. The submitter chooses the INSDC list value |
| collecting institution | mandatory | **conditional** | contactPoint (narrowMatch, conditional), collector (exactMatch, conditional) | contactPoint: contactPoint when it is an Organization, written as 'Institute Name, Institute Address' (Organization.name, Organization.address), only when the record or the submitter confirms it is the COLLECTING INSTITUTION of the sample (convention C15: role = collecting institution, referent = this sample) -> institution name, and address if present / collector: collector when it is an Organization, written as 'Institute Name, Institute Address' (Organization.name, Organization.address) ; precedence: before the contactPoint row for this field |
| specimen_voucher | recommended | **conditional** | identifier (narrowMatch, conditional) | identifier: only an identifier value whose type key is 'voucher_id' (convention C5: kind = curated-collection voucher id in institution:collection:voucher form, issuer = holding institution with INSDC biocollection codes, referent = the physical specimen kept from this sample) -> one or several values |

### Source properties without a target in `ena:ERC000053`

- **Sample** (26): additionalProperty, alternateIdentifier, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, contributor, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, ethics, studyID, sampleAvailability, citation, conditionsOfAccess, studyTitle, project
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Thing** (10): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, sameAs, subjectOf, url
- **BioSample** (1): associatedPhenotype

Optional fields (29): conditional 16, direct 1, external 12

## Worked example

See `worked_example.md` (next to this report).
