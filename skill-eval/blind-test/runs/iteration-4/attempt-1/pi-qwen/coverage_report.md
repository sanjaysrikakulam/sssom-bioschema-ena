# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA checklist ERC000053 (environmental samples)

File: `bioschemas-biosample-0.2-DRAFT_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 88 rows

Positive rows per predicate: `skos:closeMatch` 1, `skos:exactMatch` 9, `skos:relatedMatch` 11

No-match rows: 46 unmapped source properties, 21 target fields without a source.

Target status counts: conditional 20, direct 1, external 21

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (exactMatch, conditional) | anatomicalStructure: path: anatomicalStructure; conversion: Text or DefinedTerm name -> single text (target is single-valued; a structured term -> its name); validation: plain text; caveat: the target "excludes cells", while anatomicalStructure may name a cell or tissue type - a value that denotes a cell line/type -> the submitter decides (no silent transfer); fallback: no value -> the submitter supplies one (mandatory) |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: path: developmentalStage; conversion: Text or DefinedTerm name -> the stage text (a QuantitativeValue -> its value+unit text); validation: the value must be one of the 23 allowed lifestage values (adult, egg, embryo, gametophyte, juvenile, larva, pupa, spore-bearing structure, sporophyte, vegetative cell, vegetative structure, zygote, or the missing:/not provided/not collected/not applicable tokens); a stage that fits no allowed value -> the submitter picks or supplies it, never the closest guess; fallback: no value -> the submitter supplies one (mandatory) |
| project name | mandatory | **conditional** | project (relatedMatch, conditional) | project: path: project.name (ResearchProject); conversion: object -> its name (level-2 representation-only); validation: plain text, one entry per project (multiplicity multiple); a project without a name -> no value |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: path: collector.name (Person) or collector.name (Organization); conversion: object -> its name (level-2 representation-only), one value (single-valued target; if several collectors are given, the record's primary collector or the submitter's choice; conflicting values -> submitter); validation: plain text; fallback: a collector without a name -> the submitter supplies the value |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: condition: the value is the collection event of this sample (K6 in protocol/conventions.md); a value shown to belong to an earlier event of held material (K3) goes to original_collection_date instead, and with no K3 evidence it stays here; path: dateCollected; conversion: Date/DateTime -> ISO 8601, right-truncated if no exact time (target allows 2008, 2008-01, 2008-01-23, 2008-01-23T19:23:10, with Z or offset); validation: real calendar date AND target regex (fractional seconds are not accepted; if the source has them, the affected value goes to the submitter); fallback: no value -> field remains to the submitter (mandatory) |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Only for locationOfOrigin values that are GeoCoordinates with a latitude component (or a Text/Place that states one as decimal degrees WGS84); path: locationOfOrigin.latitude (GeoCoordinates.latitude); conversion: -> signed decimal degrees, up to 8 decimals, WGS84; validation: target regex ^[+-]?[0-9]+.?[0-9]{0,8}$ (tokens such as "not provided" do not come from this property - they are the submitter's words); a coordinate missing or stated in another datum -> submitter; no coordinate in the source value -> no value |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Only for locationOfOrigin values that are GeoCoordinates with a longitude component (or a Text/Place that states one as decimal degrees WGS84); path: locationOfOrigin.longitude (GeoCoordinates.longitude); conversion: -> signed decimal degrees, up to 8 decimals, WGS84 (East positive, West negative); validation: target regex ^[+-]?[0-9]+.?[0-9]{0,8}$; a coordinate missing or stated in another datum -> submitter; no coordinate in the source value -> no value |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (exactMatch, conditional) | locationOfOrigin: Only for locationOfOrigin values that are Text (or a Place's name) and describe the region/locality of the collection site; path: locationOfOrigin; conversion: free text, trimmed to a single region/locality string; validation: plain text; a GeoCoordinates value feeds the latitude/longitude rows instead, not this one; values the submitter has not confirmed as the collection site -> submitter first |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: Only when environmentalSystem holds a Text value or the name/label of a DefinedTerm (ENVO preferred, as the field asks); path: environmentalSystem; conversion: Text or term name -> single text value (target is single-valued: if several values are given, the record's primary habitat or the submitter's choice; conflicting values -> submitter); validation: plain text (the field asks for EnvO where possible; a free-text value that cannot be reconciled with an EnvO term stays as text - the submitter may upgrade it); fallback: only a URL without a name -> no value |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: path: sex; conversion: Text or DefinedTerm name -> single text (a URL/DefinedTerm without a name -> the submitter supplies the text); validation: plain text (ERC000053 accepts e.g. "not applicable" tokens that the source may not use; the source value goes in as is); fallback: no value -> the submitter supplies one (mandatory) |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (exactMatch, conditional) | locationOfOrigin: Only when the locationOfOrigin value (Text, Place or its name) names a country or sea; path: locationOfOrigin; conversion: -> the country or sea name as text; validation: the name must be one of the 294 INSDC country/sea list values (a name not on the list -> the submitter picks the right list value or supplies one; never the closest guess); fallback: value without a country name -> no value |
| collecting institution | mandatory | **external** | — | external: no BioSample property records the collecting institution as a component (collector is a Person/Organization with no affiliation component in scope, and no project convention was written to derive one); the field format "Institute Name, Institute Address" must be supplied by the submitter. |
| specimen_voucher | recommended | **external** | — | external: no BioSample property carries the INSDC-biocollections voucher ID (institution_code:collection_code:voucher_id, K5); candidate: none asserted (additionalProperty is transport-only, K4). The submitter supplies it. |

### Source properties without a target in `ERC000053:checklist`

- **Sample** (28): additionalProperty, alternateIdentifier, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyTitle, studyID, sampleAvailability, citation, isControl, keywords
- **BioSample** (3): associatedPhenotype, anatomicalSystem, scientificName
- **BioChemEntity** (5): biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange, associatedDisease
- **Thing** (10): additionalType, disambiguatingDescription, identifier, image, mainEntityOfPage, name, potentialAction, subjectOf, url, description

Optional fields (29): conditional 9, direct 1, external 19

## Worked example

See `worked_example.md` (next to this report).
