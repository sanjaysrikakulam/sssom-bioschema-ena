# Coverage report

## BioSample 0.2-DRAFT to ENA Tree of Life ERC000053

File: `biosample_to_erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 118 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 6, `skos:narrowMatch` 68, `skos:relatedMatch` 1

No-match rows: 39 unmapped source properties, 1 target field without a source.

Target status counts: conditional 40, direct 1, external 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional) | anatomicalStructure: anatomicalStructure → organ or tissue name from the structure or term label, for noncellular material. Eligible source precedence: anatomicalStructure, then anatomicalSystem. / anatomicalSystem: anatomicalSystem → system name when it identifies the noncellular part sampled. Eligible source precedence: anatomicalStructure, then anatomicalSystem. |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage → text, term name or labelled age class → listed life stage when creation reflects collection |
| project name | mandatory | **conditional** | project (exactMatch, conditional) | project: project → ResearchProject.name when it is the sequencing project |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector → Person.name or Organization.name |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected → collection date as an ENA date for the ordinary collection event |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin → GeoCoordinates.latitude, Place.latitude or Place.geo.latitude for ordinary collection |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin → GeoCoordinates.longitude, Place.longitude or Place.geo.longitude for ordinary collection |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin → Place.address → PostalAddress.addressRegion and addressLocality, or explicit region and locality in origin text, for ordinary collection |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem → habitat text or environmental term name |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex → text or the label of the biological sex term |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin → Place.address.addressCountry, GeoCoordinates.addressCountry, named containing Country or explicitly named sea → listed origin for ordinary collection |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector → Person.affiliation or worksFor → Organization.name and address for the collecting role; Organization.name and address if itself the collecting institution |
| specimen_voucher | recommended | **conditional** | identifier (narrowMatch, conditional), alternateIdentifier (narrowMatch, conditional), isRelatedTo (narrowMatch, conditional), hasPart (narrowMatch, conditional) | identifier: identifier → PropertyValue.value when propertyID is specimen_voucher, issuer is the curated collection and the described item is the retained physical voucher. Eligible source precedence: identifier, then alternateIdentifier, then isRelatedTo, then hasPart. / alternateIdentifier: alternateIdentifier → PropertyValue.value when propertyID is specimen_voucher, issuer is the curated collection and the described item is the retained physical voucher. Eligible source precedence: identifier, then alternateIdentifier, then isRelatedTo, then hasPart. / isRelatedTo: isRelatedTo → linked item’s role-appropriate identifier when the linked item is confirmed as the physical voucher remaining after sequencing. Eligible source precedence: identifier, then alternateIdentifier, then isRelatedTo, then hasPart. / hasPart: hasPart → linked item’s role-appropriate identifier when the linked item is confirmed as the retained physical voucher. Eligible source precedence: identifier, then alternateIdentifier, then isRelatedTo, then hasPart. |

### Source properties without a target in `ena:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (23): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyTitle, studyID, sampleAvailability, citation, isControl
- **Thing** (8): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, potentialAction, subjectOf, url

Optional fields (29): conditional 27, direct 1, external 1

## Worked example

See `worked_example.md` (next to this report).
