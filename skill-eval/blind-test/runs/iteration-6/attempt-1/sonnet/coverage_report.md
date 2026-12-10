# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000053

File: `biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 89 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 4, `skos:narrowMatch` 25

No-match rows: 46 unmapped source properties, 11 target fields without a source.

Target status counts: conditional 30, direct 1, external 11

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional) | anatomicalStructure: anatomicalStructure (AnatomicalStructure \| DefinedTerm \| URL) → its name/label as text ; precedence 1 (before anatomicalSystem) ; filter out cell-level values (target excludes cells) / anatomicalSystem: anatomicalSystem (AnatomicalSystem \| DefinedTerm \| URL) → name/label as text ; precedence 2: only when no anatomicalStructure value exists |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage (Text \| DefinedTerm \| QuantitativeValue) → text / label, then matched to one of the 23 lifestage values ; QuantitativeValue (an age) is not accepted without a stage label |
| project name | mandatory | **conditional** | project (narrowMatch, conditional) | project: project (ResearchProject) → ResearchProject.name ; only when the record or submitter confirms the project is the one within which the sequencing was organised |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector (Person \| Organization) → its name as text ; Person.name or Organization.name |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected (Date \| DateTime) → ISO 8601 text ; default route; the value goes to original_collection_date instead only under the rule of that row (never to both) |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin → Place.geo → GeoCoordinates.latitude (Number\|Text) → decimal degrees, WGS84 ; only when geo is a GeoCoordinates (a point) ; joint with the longitude row (one point) |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin → Place.geo → GeoCoordinates.longitude → decimal degrees, WGS84 ; only when geo is a GeoCoordinates ; joint with the latitude row |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin → Place.address (PostalAddress) → addressRegion + addressLocality as 'region, locality' ; else Place.name or Text value as is ; fallback order: PostalAddress parts, then Place.name/Text |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem (Text \| DefinedTerm \| URL) → text; DefinedTerm/URL → its label (EnvO term preferred) |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex (Text \| DefinedTerm \| URL) → text (DefinedTerm/URL → its name/label) |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin → Place.address → PostalAddress.addressCountry (Country name \| ISO 3166-1 code) → matched to the INSDC country list (294 values) ; a sea has no addressCountry: the submitter supplies it |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector.affiliation.name when collector is a Person; collector.name when it is an Organization; append Organization.address as text if present |
| specimen_voucher | recommended | **external** | — | Recommended field. Candidate: identifier or alternateIdentifier typed 'specimen_voucher' (not asserted; no written convention). Submitter supplies the institution_code:collection_code:voucher_id. |

### Source properties without a target in `ena:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (29): additionalProperty, alternateIdentifier, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyTitle, studyID, sampleAvailability, hasPart, isPartOf, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 18, direct 1, external 10

## Worked example

See `worked_example.md` (next to this report).
