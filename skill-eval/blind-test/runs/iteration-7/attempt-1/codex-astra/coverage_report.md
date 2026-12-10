# Coverage report

## BioSample 0.2-DRAFT to ENA Tree of Life ERC000053

File: `biosample_to_ERC000053.sssom.tsv` (next to its set config) · version 0.1.0 · 130 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 5, `skos:narrowMatch` 82, `skos:relatedMatch` 2

No-match rows: 37 unmapped source properties, 1 target field without a source.

Target status counts: conditional 41, external 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (broadMatch, conditional), sampleType (narrowMatch, conditional) | anatomicalStructure: anatomicalStructure.name or anatomical label → part of origin when the material came from that part ; precedence among qualified values: anatomicalStructure > anatomicalSystem > sampleType / anatomicalSystem: anatomicalSystem.name or anatomical label → part of origin when the material came from that part ; precedence among qualified values: anatomicalStructure > anatomicalSystem > sampleType / sampleType: sampleType → anatomical label only if the stated type identifies the non-cell part of origin ; precedence among qualified values: anatomicalStructure > anatomicalSystem > sampleType |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage → match stage text, DefinedTerm.name or a labelled QuantitativeValue to the checklist age class at collection |
| project name | mandatory | **conditional** | project (exactMatch, conditional), studyTitle (relatedMatch, conditional) | project: project.name → project name when this project organized sequencing ; precedence among qualified values: project > studyTitle / studyTitle: studyTitle → title only if confirmed as the sequencing project’s name ; precedence among qualified values: project > studyTitle |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector.name → collector name for this specimen |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected → ISO date/time for the collection for sequencing; use ordinary event unless documented as earlier |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.latitude or Place.geo.latitude → coordinate at collection for sequencing, unless explicitly earlier |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.longitude or Place.geo.longitude → coordinate at collection for sequencing, unless explicitly earlier |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.address.addressRegion and address.addressLocality → region and locality of the sequencing collection |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem → habitat text or DefinedTerm.name for the material at collection |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex → sex text or DefinedTerm.name for the source individual |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.address.addressCountry (Country.name or text), Place.geo.addressCountry, GeoCoordinates.addressCountry or explicit sea name → listed country or sea of the sequencing collection |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector.affiliation or worksFor → Organization.name and address for the collecting person |
| specimen_voucher | recommended | **conditional** | identifier (narrowMatch, conditional), alternateIdentifier (narrowMatch, conditional), isRelatedTo (narrowMatch, conditional), isPartOf (narrowMatch, conditional), hasPart (narrowMatch, conditional) | identifier: identifier.PropertyValue.value only for propertyID specimen_voucher issued by holding collection for this same retained voucher specimen (protocol/conventions.md) ; precedence among qualified values: identifier > isRelatedTo > isPartOf > hasPart > alternateIdentifier / alternateIdentifier: alternateIdentifier.PropertyValue.value only for propertyID specimen_voucher issued by holding collection for this same retained voucher specimen (protocol/conventions.md) ; precedence among qualified values: identifier > isRelatedTo > isPartOf > hasPart > alternateIdentifier / isRelatedTo: isRelatedTo → linked item’s target-specific identifier only when relation direction and linked role are confirmed as physical specimen retained after sequencing ; precedence among qualified values: identifier > isRelatedTo > isPartOf > hasPart > alternateIdentifier / isPartOf: isPartOf → linked item’s target-specific identifier only when relation direction and linked role are confirmed as physical specimen retained after sequencing ; precedence among qualified values: identifier > isRelatedTo > isPartOf > hasPart > alternateIdentifier / hasPart: hasPart → linked item’s target-specific identifier only when relation direction and linked role are confirmed as physical specimen retained after sequencing ; precedence among qualified values: identifier > isRelatedTo > isPartOf > hasPart > alternateIdentifier |

### Source properties without a target in `ena:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (21): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, citation, isControl
- **Thing** (8): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, potentialAction, subjectOf, url

Optional fields (29): conditional 28, external 1

## Worked example

See `worked_example.md` (next to this report).
