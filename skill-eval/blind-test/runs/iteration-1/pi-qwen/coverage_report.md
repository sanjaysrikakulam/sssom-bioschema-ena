# Coverage report

## BioSchemas BioSample (0.2-DRAFT) to ENA Tree of Life sample checklist (ERC000053)

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 1.0.0 · 90 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:closeMatch` 4, `skos:exactMatch` 7, `skos:relatedMatch` 8

No-match rows: 46 unmapped source properties, 24 target fields without a source.

Target status counts: conditional 14, direct 3, external 24, lookup 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional) | anatomicalStructure: Only when the value is not a cell line (organism part excludes cells) ; AnatomicalStructure/DefinedTerm/URL -> its name or label as free text ; validate: no controlled list in the target; Text transfers |
| lifestage | mandatory | **lookup** | developmentalStage (closeMatch, lookup) | developmentalStage: Only when the value denotes the stage at collection, not at sampling of the material ; Text/DefinedTerm stage -> one of the 23 lifestage values (lookup: adult, egg, embryo, gametophyte, juvenile, larva, pupa, spore-bearing structure, sporophyte, vegetative cell, vegetative structure, zygote, ...) ; QuantitativeValue (e.g. age in days) -> no value unless it resolves to an allowed stage ; no allowed value -> submitter decides; conflict -> review |
| project name | mandatory | **direct** | project (exactMatch, direct), studyTitle (closeMatch, lookup) | project: Higher precedence than the studyTitle row: use this value when it exists; the studyTitle row applies only when no verified project name is yielded here ; ResearchProject.name -> Text (target multiplicity is multiple; one project name per value) ; ResearchProject without a name -> no value, submitter supplies the project name ; conflict -> review / studyTitle: Applies only when the project row yields no verified project name (lower row) ; studyTitle Text -> project_name (the study is the sequencing study of the record; lookup: the study title is matched against the project the submitter registers) ; if both rows yield different values -> review (one combined text or the submitter decides) |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: Only when the collector is identified for the sampling event ; Person.name / Organization.name -> Text ('name of persons or institute') ; multiple collectors -> one combined text or the primary collector, conflict -> review |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: Only when the date is of the sampling event; when the record points to a different event (documented earlier ex-situ collection) it fills only original collection date ; Date/DateTime -> ISO 8601 text, truncated right as needed (2008 / 2008-01 / 2008-01-23 / 2008-01-23T19:23:10 all valid) ; normalize offsets to Z or drop +hh:mm and fractional seconds (the target regex rejects them) ; validate against the target regex (calendar date check too); not a real calendar date -> submitter corrects; conflict -> review |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | locationOfOrigin: Only when locationOfOrigin is a GeoCoordinates or a Place carrying numeric coordinates, and the record identifies the sampling event (no documented earlier ex-situ origin) ; Place.geo.latitude / GeoCoordinates.latitude -> decimal degrees WGS84, -90..90, at most 8 decimals ; joint with the geographic location (longitude) row from the same location: a coordinate without its partner is not transferred ; validate against the target regex; Text without coordinates -> no value (submitter supplies or uses an allowed 'not provided'-type marker); conflict -> review |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional, joint) | locationOfOrigin: Only when locationOfOrigin is a GeoCoordinates or a Place carrying numeric coordinates, and the record identifies the sampling event (no documented earlier ex-situ origin) ; Place.geo.longitude / GeoCoordinates.longitude -> decimal degrees WGS84, -180..180, at most 8 decimals ; joint with the geographic location (latitude) row from the same location: a coordinate without its partner is not transferred ; validate against the target regex; Text without coordinates -> no value; conflict -> review |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Only when the location is a Place or Text naming the region/locality, and the record identifies the sampling event ; Place.name or Text -> 'region name followed by the locality name' (reformat as needed) ; the country must NOT be put here (it belongs in geographic location (country and/or sea)) ; text too vague to name a region -> no value, submitter supplies; conflict -> review |
| habitat | mandatory | **conditional** | environmentalSystem (closeMatch, conditional) | environmentalSystem: EnvO/DefinedTerm -> its name or label as Text (the target says 'please use EnvO terms where possible') ; Text -> transfers as description of the location of the sample material ; a value describing the ecosystem category only, with no locality, may be merged with the region text by the submitter; conflict -> review |
| sex | mandatory | **direct** | sex (exactMatch, direct) | sex: Text transfers directly ; DefinedTerm/URL -> its name or label ; validate: free text, no target list |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Only when the location is a Place or Text naming a country or sea, and the record identifies the sampling event ; Place.address.country / Text -> country or sea name ; validate against the 294-value INSDC country/sea list (target's controlled list); no allowed value -> submitter picks one (may use an allowed 'not provided'-type marker); conflict -> review |
| collecting institution | mandatory | **conditional** | collector (closeMatch, conditional) | collector: Only when the collector is an Organization (or a Person whose organization is provided in the record) ; Organization.name -> Text (the target format is 'Institute Name, Institute Address'; the address is not in the source, so the value may be incomplete for the target's format) ; Person without an organization -> no value (submitter supplies); conflict -> review |
| specimen_voucher | recommended | **external** | — | ID of the physical voucher specimen (institution_code:collection_code:voucher_id); no source property references a voucher. Candidate: isRelatedTo, but no typed-identifier contract was agreed. RECOMMENDED field - the submitter must supply it (or an allowed 'not provided'-type marker if the checklist permits). |

### Source properties without a target in `enabrowser:ERC000053`

- **BioSample** (4): scientificName, anatomicalSystem, cellType, associatedPhenotype
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (27): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, hasPart, citation, isControl
- **Thing** (10): additionalType, description, disambiguatingDescription, identifier, image, mainEntityOfPage, potentialAction, sameAs, subjectOf, url

Optional fields (29): conditional 5, direct 1, external 23

## Worked example

See `worked_example.md` (next to this report).
