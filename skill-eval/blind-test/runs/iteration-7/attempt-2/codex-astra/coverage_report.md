# Coverage report

## BioSample 0.2-DRAFT to ENA ERC000053

File: `biosample_to_erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 94 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 5, `skos:narrowMatch` 44, `skos:relatedMatch` 2

No-match rows: 39 unmapped source properties, 1 target field without a source.

Target status counts: conditional 41, external 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional) | anatomicalStructure: anatomicalStructure.name or DefinedTerm.name → non-cell anatomical source label ; Precedence: anatomicalStructure then anatomicalSystem / anatomicalSystem: anatomicalSystem.name or DefinedTerm.name → non-cell anatomical source label ; Precedence: anatomicalStructure then anatomicalSystem |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage → ENA age class from stage label or documented age classification at collection |
| project name | mandatory | **conditional** | project (exactMatch, conditional), studyID (relatedMatch, lookup), studyTitle (relatedMatch, conditional) | project: project.name → project name for this sequencing effort ; Precedence: project then studyTitle then studyID / studyID: studyID → resolve study ID in its issuing registry to the project name when the same sequencing project is confirmed ; Precedence: project then studyTitle then studyID / studyTitle: studyTitle → title when confirmed as the sequencing project name ; Precedence: project then studyTitle then studyID |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector.name → collecting person or institute name |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected → ISO collection date for the submission collection event unless an earlier collection is documented |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin[GeoCoordinates, Place or Place.geo].latitude → WGS84 decimal degrees for submission collection event unless earlier origin is documented ; Project convention: pair with geographic_location_longitude from the same point. |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin[GeoCoordinates, Place or Place.geo].longitude → WGS84 decimal degrees for submission collection event unless earlier origin is documented ; Project convention: pair with geographic_location_latitude from the same point. |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin → Place.address.addressRegion and addressLocality, or explicit region and locality text → region then locality at the submission collection event |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem → habitat description or named ENVO term |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex → text or term label for the donor organism |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin → Place.address.addressCountry(.name), GeoCoordinates.addressCountry or explicit country/sea text → ENA list entry at the submission collection event |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector[Person].affiliation or worksFor → organization name and address at collection, or collector organization if confirmed as the collector’s institution |
| specimen_voucher | recommended | **conditional** | isRelatedTo (narrowMatch, conditional), hasPart (narrowMatch, conditional) | isRelatedTo: isRelatedTo[linked item] → linked voucher collection identifier only when the record or submitter confirms retained physical voucher for this sequenced specimen ; Precedence: isRelatedTo then hasPart / hasPart: hasPart[linked part].identifier → collection identifier when the part is confirmed as the retained voucher ; Precedence: isRelatedTo then hasPart |

### Source properties without a target in `ena:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (22): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, sampleAvailability, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 28, external 1

## Worked example

See `worked_example.md` (next to this report).
