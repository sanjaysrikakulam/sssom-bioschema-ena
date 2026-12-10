# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA Tree of Life checklist ERC000053

File: `bioschemas-biosample_to_ena-erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 106 rows

Positive rows per predicate: `skos:broadMatch` 3, `skos:exactMatch` 4, `skos:narrowMatch` 59

No-match rows: 39 unmapped source properties, 1 target field without a source.

Target status counts: conditional 41, external 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalSystem (narrowMatch, conditional), anatomicalStructure (broadMatch, conditional) | anatomicalSystem: anatomicalSystem → AnatomicalSystem.name, DefinedTerm.name or a confirmed label for the URI ; Record or submitter confirms the system itself is the actual sampled organism part ; After anatomicalStructure / anatomicalStructure: anatomicalStructure → AnatomicalStructure.name, DefinedTerm.name or a confirmed label for the URI ; Prefer over anatomicalSystem |
| lifestage | mandatory | **conditional** | developmentalStage (narrowMatch, conditional) | developmentalStage: developmentalStage → Text or DefinedTerm.name as checklist life-stage term ; Record or submitter confirms the stage belongs to the source organism at collection |
| project name | mandatory | **conditional** | project (narrowMatch, conditional), studyTitle (narrowMatch, conditional) | project: project.ResearchProject.name → project name ; Record or submitter confirms this project organized sequencing ; Prefer over studyTitle / studyTitle: studyTitle → project name ; Record or submitter confirms the study title is the name of the same project that organized sequencing ; After project.name |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector.Person.name or collector.Organization.name → collector name |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected → ISO text ; Ordinary collection unless the record or submitter documents the eligible earlier event |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.GeoCoordinates.latitude, Place.latitude or Place.geo.GeoCoordinates.latitude → decimal degrees ; Ordinary collection unless documented earlier provenance routes the value to its original-collection field |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.GeoCoordinates.longitude, Place.longitude or Place.geo.GeoCoordinates.longitude → decimal degrees ; Ordinary collection unless documented earlier provenance routes the value to its original-collection field |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin → explicit region and locality in Text or Place.name, or Place.address or GeoCoordinates.address or Place.geo.address → PostalAddress.addressRegion (Text or AdministrativeArea.name) and addressLocality ; Ordinary collection unless documented earlier provenance routes the value to its original-collection field |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem → Text, DefinedTerm.name or a confirmed label for the URI |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex → Text, DefinedTerm.name or a confirmed label for the URI |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin → explicit country/sea label in Text or Place.name, a confirmed containing Place.name, GeoCoordinates.addressCountry, Place.geo.addressCountry or Place.address or GeoCoordinates.address or Place.geo.address → PostalAddress.addressCountry (Text or Country.name) ; Ordinary collection only |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector.Person.affiliation, worksFor or memberOf → confirmed Organization.name and address, or collector.Organization.name and address ; Record or submitter confirms this institution acted for the same collector on this specimen |
| specimen_voucher | recommended | **conditional** | isRelatedTo (narrowMatch, conditional) | isRelatedTo: isRelatedTo → linked Sample.identifier or linked Sample.alternateIdentifier (PropertyValue.value when typed) or explicit linked reference → linked specimen/material collection identifier ; Record or submitter confirms it identifies the retained physical specimen after sequencing |

### Source properties without a target in `ENA:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (22): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 28, external 1

### Optional target fields

| Field | Status | Source properties or external evidence |
|---|---|---|
| Latitude Start | **conditional** | `locationOfOrigin` (joint with the other three Marine Event endpoints) |
| Longitude Start | **conditional** | `locationOfOrigin` (joint with the other three Marine Event endpoints) |
| Latitude End | **conditional** | `locationOfOrigin` (joint with the other three Marine Event endpoints) |
| Longitude End | **conditional** | `locationOfOrigin` (joint with the other three Marine Event endpoints) |
| relationship | **conditional** | `isRelatedTo`, `hasPart`, `isPartOf` |
| sample symbiont of | **conditional** | `isRelatedTo` |
| symbiont | **conditional** | `sampleType`, `isRelatedTo` |
| sample collection method | **conditional** | `collectionMethod` |
| sample coordinator affiliation | **conditional** | `maintainer`, `contributor`, `contactPoint` |
| sample same as | **conditional** | `sameAs` |
| sample derived from | **conditional** | `isRelatedTo`, `isPartOf` |
| barcoding center | **conditional** | `maintainer`, `contributor`, `contactPoint`, `project` |
| tolid | **conditional** | `alternateIdentifier`, `identifier` |
| identified_by | **conditional** | `maintainer`, `contributor`, `contactPoint` |
| elevation | **conditional** | `locationOfOrigin` |
| identifier_affiliation | **conditional** | `maintainer`, `contributor`, `contactPoint` |
| original collection date | **conditional** | `dateCollected` |
| original geographic location | **conditional** | `locationOfOrigin` |
| original geographic location (latitude) | **conditional** | `locationOfOrigin` |
| original geographic location (longitude) | **conditional** | `locationOfOrigin` |
| sample coordinator | **conditional** | `maintainer`, `contributor`, `contactPoint` |
| GAL | **conditional** | `maintainer`, `contributor`, `contactPoint`, `project` |
| specimen_id | **conditional** | `alternateIdentifier`, `identifier` |
| GAL_sample_id | **conditional** | `alternateIdentifier`, `identifier` |
| proxy voucher | **conditional** | `isRelatedTo` |
| proxy biomaterial | **conditional** | `isRelatedTo` |
| bio_material | **conditional** | `isRelatedTo`, `isPartOf` |
| culture_or_strain_id | **conditional** | `isRelatedTo`, `isPartOf` |
| depth | **external** | External source: specimen collection log or sampling instrumentation records the vertical distance below the local surface. GeoCoordinates/GeoShape.elevation uses a height datum and has no surface reference for depth. sampleQuantity measures the size of the sample, and additionalProperty is generic transport. No lookup can recover the measured local depth from an origin alone. |

## Worked example

[Worked BioSample record](worked_example.md)
