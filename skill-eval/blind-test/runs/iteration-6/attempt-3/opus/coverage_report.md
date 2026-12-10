# Coverage report

## BioSchemas BioSample (0.2-DRAFT) to ENA sample checklist ERC000053 (Tree of Life Checklist)

File: `bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 89 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 4, `skos:narrowMatch` 40

No-match rows: 39 unmapped source properties, 3 target fields without a source.

Target status counts: conditional 38, direct 1, external 3

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional) | anatomicalStructure: anatomicalStructure (AnatomicalStructure or DefinedTerm → its name; URL → the term label, else the URL as text) ; precedence 1 of 2 (before anatomicalSystem) / anatomicalSystem: anatomicalSystem (AnatomicalSystem or DefinedTerm → its name; URL → the term label) ; precedence 2 of 2: only when anatomicalStructure is absent |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage (Text, DefinedTerm name, or QuantitativeValue) → one of the 23 lifestage values |
| project name | mandatory | **conditional** | project (narrowMatch, conditional), studyTitle (narrowMatch, conditional) | project: project (ResearchProject) → its name ; only when the submitter confirms it is the project within which the sequencing was organized ; precedence 1 of 2 (before studyTitle); several confirmed projects kept as separate values (the target is multiple) / studyTitle: studyTitle → as is ; only when project is absent and the submitter confirms the study is the project within which the sequencing was organized ; precedence 2 of 2 |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector (Person or Organization) → its name; several collectors joined into one text |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional), dateCreated (narrowMatch, conditional) | dateCollected: dateCollected (Date or DateTime) → ISO 8601 text ; ordinary collection event by default; a date shown to belong to an earlier collection elsewhere goes to original_collection_date instead (convention K5) ; precedence 1 of 2 (before dateCreated) / dateCreated: dateCreated → ISO 8601 text ; only when dateCollected is absent and the submitter confirms the sample was created at its collection (not 'added to a DataFeed') ; precedence 2 of 2 |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin → GeoCoordinates.latitude (directly, via Place.geo, or Place.latitude) → decimal degrees ; ordinary collection event by default; an earlier collection elsewhere goes to original_geographic_location_latitude instead (K5) ; joint with geographic_location_longitude (same point; pairing from the target) |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin → GeoCoordinates.longitude (directly, via Place.geo, or Place.longitude) → decimal degrees ; event routing as for the latitude (K5) ; joint with geographic_location_latitude |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin → Place.address PostalAddress → 'addressRegion, addressLocality' (Text form of locationOfOrigin as is when the submitter confirms it names the region and locality) ; ordinary event by default (K5) |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem (Text as is; DefinedTerm → its name, ENVO term preferred; URL → the term label) |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex (Text as is; DefinedTerm → its name; URL → the term label) |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin → Place.address.addressCountry or GeoCoordinates.addressCountry (Country name, ISO 3166 code or name) → the INSDC country name ; ordinary event by default (K5) |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector → if Person: affiliation (else worksFor) Organization → 'name, address'; if Organization: its own name and address ; same agent as the collected_by row |
| specimen_voucher | recommended | **conditional** | isPartOf (narrowMatch, conditional) | isPartOf: isPartOf → the linked specimen's voucher identifier (institution_code:collection_code:voucher_id) ; only when the submitter confirms the linked item is the vouchered specimen remaining in a curated collection (K3) |

### Source properties without a target in `enachecklist:ERC000053`

- **BioSample** (2): scientificName, associatedPhenotype
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (23): additionalProperty, keywords, datePublished, dateModified, dateProcessed, submitter, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 25, direct 1, external 3

## Worked example

See `worked_example.md` (next to this report).
