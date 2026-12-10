# Coverage report

## BioSchemas BioSample (0.2-DRAFT) to ENA Tree of Life checklist ERC000053

File: `biosample-0.2-draft_to_erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 90 rows

Positive rows per predicate: `skos:closeMatch` 4, `skos:exactMatch` 5, `skos:narrowMatch` 15

No-match rows: 46 unmapped source properties, 20 target fields without a source.

Target status counts: conditional 17, direct 5, external 20

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (narrowMatch, conditional) | anatomicalStructure: bioschemastypesdrafts:anatomicalStructure -> AnatomicalStructure.name (or the DefinedTerm.label / URL text of the value), written as its name ; condition: the value is the part/substance itself (an organ or tissue) and not a cell line (cellType values never feed this field) |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: bioschemastypesdrafts:developmentalStage -> Text value (or DefinedTerm.label) ; target is a controlled list (23 values: adult, egg, embryo, gametophyte, juvenile, larva, pupa, spore-bearing structure, sporophyte, vegetative cell, vegetative structure, zygote, + ENA missing/not-applicable terms); the source value must be one of them, or the submitter picks the list entry |
| project name | mandatory | **direct** | project (exactMatch, direct), studyTitle (closeMatch, conditional) | project: bioschemastypesdrafts:project -> schema.org ResearchProject.name, written as its name / studyTitle: bioschemastypesdrafts:studyTitle (Text) -> text as is ; condition: the record or the submitter confirms the study is the project within which the sequencing was organized (the record has no dedicated project, or the study and project coincide) ; precedence: the project -> project_name row (same concept) first, studyTitle second; if both are present and they are different things, only project feeds the field |
| collected_by | mandatory | **direct** | collector (exactMatch, direct) | collector: bioschemastypesdrafts:collector -> Person.name or Organization.name, written as its name |
| collection date | mandatory | **direct** | dateCollected (exactMatch, direct) | dateCollected: bioschemastypesdrafts:dateCollected (Date\|DateTime) -> ISO 8601 text (year/month/day, right-truncated as the target allows); event routing: the value goes to collection_date (the current collection, 'with the intention of sequencing'); a documented earlier collection has no eligible row and goes to the submitter (protocol/conventions.md, D) |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: bioschemastypesdrafts:locationOfOrigin (GeoCoordinates\|Place\|Text) -> schema.org GeoCoordinates.latitude (Number\|Text, WGS 84), written as decimal degrees (DD) ; only the single-point GeoCoordinates form (a GeoShape line is an ordered path, not a point); joint with the longitude row: both from the same GeoCoordinates value, or neither (pairing from the target: latitude+longitude of the origin) |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: bioschemastypesdrafts:locationOfOrigin -> schema.org GeoCoordinates.longitude (Number\|Text, WGS 84), decimal degrees (DD) ; same GeoCoordinates value as the latitude row (joint: both or neither) |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: bioschemastypesdrafts:locationOfOrigin -> schema.org Place.address (PostalAddress.addressRegion ' + ' + addressLocality) or Place.name/text, written as 'region name + locality name' ; the target wants region first, then locality, from the origin place's address |
| habitat | mandatory | **conditional** | environmentalSystem (closeMatch, conditional) | environmentalSystem: bioschemastypesdrafts:environmentalSystem (Text\|URL\|DefinedTerm) -> text (URL -> its text label, DefinedTerm -> its label) ; the target asks for EnvO terms where possible (https://www.ebi.ac.uk/ols/ontologies/envo): when the source value is an EnvO term or name it carries over as is, otherwise the submitter re-expresses it as an EnvO term |
| sex | mandatory | **direct** | sex (exactMatch, direct) | sex: bioschemastypesdrafts:sex value as text (Text \| DefinedTerm.label \| URL text of the DefinedTerm) |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (closeMatch, conditional) | locationOfOrigin: bioschemastypesdrafts:locationOfOrigin -> schema.org Place.address.addressCountry (Country\|Text) or GeoCoordinates.addressCountry (Country\|Text), written as the country/sea name ; the target list (294 entries) is the INSDC country list (countries + seas, e.g. 'United Kingdom', 'Mediterranean Sea'); the source value must be re-expressed as one of those names |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: bioschemastypesdrafts:collector -> schema.org Person.affiliation (Organization), written as its name (a postal-address component would be appended by the submitter) ; condition (protocol/conventions.md, C): the same collector that feeds collected_by; the target format 'Institute Name, Institute Address' is only partially met (no address on Person.affiliation) |
| specimen_voucher | recommended | **external** | — | Identifier(s) of the physical voucher specimen in a curated collection (institution_code:collection_code:voucher_id). No BioSample property carries a collection voucher id (image/related links are not ids of physical material) -> submitter / the collection. |

### Source properties without a target in `ERC000053:ERC000053`

- **BioSample** (4): scientificName, anatomicalSystem, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (27): additionalProperty, alternateIdentifier, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contributor, contactPoint, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, hasPart, citation, isControl
- **Thing** (10): additionalType, description, disambiguatingDescription, identifier, image, mainEntityOfPage, potentialAction, sameAs, subjectOf, url

Optional fields (29): conditional 9, direct 1, external 19

## Worked example

See `worked_example.md` (next to this report).
