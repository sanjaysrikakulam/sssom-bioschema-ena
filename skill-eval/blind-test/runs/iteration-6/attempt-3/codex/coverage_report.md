# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA Tree of Life Checklist ERC000053

File: `bioschemas-biosample_to_erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 94 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:exactMatch` 3, `skos:narrowMatch` 43

No-match rows: 41 unmapped source properties, 5 target fields without a source.

Target status counts: conditional 37, external 5

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (narrowMatch, conditional) | anatomicalStructure: anatomicalStructure.AnatomicalStructure.name / DefinedTerm.name → text for the sampled organ or tissue ; prefer anatomicalStructure, then anatomicalSystem / anatomicalSystem: anatomicalSystem.AnatomicalSystem.name / DefinedTerm.name → text only if the record or submitter identifies the named system itself as the source part ; prefer anatomicalStructure, then anatomicalSystem |
| lifestage | mandatory | **conditional** | developmentalStage (narrowMatch, conditional) | developmentalStage: developmentalStage Text / DefinedTerm.name → checklist life-stage label only when the record or submitter confirms it denotes the source organism’s life stage at collection |
| project name | mandatory | **conditional** | project (narrowMatch, conditional), studyTitle (narrowMatch, conditional) | project: project.ResearchProject.name → project name only when the record or submitter confirms the project organized sequencing ; prefer project, then studyTitle / studyTitle: studyTitle → text only when the record or submitter confirms the title also names the same project that organized sequencing ; prefer project, then studyTitle |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector.Person.name or collector.Organization.name → collector name for the specimen’s collection event |
| collection date | mandatory | **conditional** | dateCollected (broadMatch, conditional) | dateCollected: dateCollected Date or DateTime → ISO date/time text for the ordinary collection event, as established by the record or submitter |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.GeoCoordinates.latitude / Place.latitude / Place.geo.GeoCoordinates.latitude → WGS84 decimal degrees only for the ordinary collection event established by the record or submitter |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.GeoCoordinates.longitude / Place.longitude / Place.geo.GeoCoordinates.longitude → WGS84 decimal degrees only for the ordinary collection event established by the record or submitter |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin.Place.address.PostalAddress.addressRegion and addressLocality, or region and locality explicitly stated in Text → region plus locality for the ordinary collection |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem Text / DefinedTerm.name → habitat text for the collection site of the submitted material |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex Text / DefinedTerm.name → sex label of the source organism |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin → GeoCoordinates.addressCountry, Place.address.PostalAddress.addressCountry, a confirmed country or sea in Place.containedInPlace, or explicit country or sea in Text → checklist country/sea label for the ordinary collection |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector.Person.affiliation or collector.Person.worksFor → Organization name and address ; use the institution that the record or submitter confirms the same collecting person belonged to for the collection |
| specimen_voucher | recommended | **external** | — | Candidates are identifier, isRelatedTo and hasPart. They do not establish which physically retained specimen remains after sequencing or that its collection identifier names that retained voucher. The specimen custodian or voucher registry supplies the link and identifier. |

### Source properties without a target in `ena:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (24): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 25, external 4

### Optional target fields

| Field | Status | Source properties or outside evidence |
| --- | --- | --- |
| Latitude Start | **conditional** | `locationOfOrigin` (narrowMatch) |
| Longitude Start | **conditional** | `locationOfOrigin` (narrowMatch) |
| Latitude End | **conditional** | `locationOfOrigin` (narrowMatch) |
| Longitude End | **conditional** | `locationOfOrigin` (narrowMatch) |
| relationship | **conditional** | `isRelatedTo` (narrowMatch), `hasPart` (narrowMatch), `isPartOf` (narrowMatch) |
| sample symbiont of | **conditional** | `isRelatedTo` (narrowMatch) |
| symbiont | **conditional** | `isRelatedTo` (narrowMatch) |
| sample collection method | **conditional** | `collectionMethod` (narrowMatch) |
| sample coordinator affiliation | **conditional** | `maintainer` (narrowMatch), `contributor` (narrowMatch) |
| sample same as | **conditional** | `sameAs` (narrowMatch), `isRelatedTo` (narrowMatch) |
| sample derived from | **conditional** | `isPartOf` (narrowMatch), `isRelatedTo` (narrowMatch) |
| barcoding center | **conditional** | `contributor` (narrowMatch) |
| tolid | **conditional** | `identifier` (narrowMatch), `alternateIdentifier` (narrowMatch) |
| identified_by | **conditional** | `contributor` (narrowMatch) |
| elevation | **conditional** | `locationOfOrigin` (narrowMatch) |
| identifier_affiliation | **conditional** | `contributor` (narrowMatch) |
| original collection date | **conditional** | `dateCollected` (narrowMatch) |
| original geographic location | **conditional** | `locationOfOrigin` (narrowMatch) |
| original geographic location (latitude) | **conditional** | `locationOfOrigin` (narrowMatch) |
| original geographic location (longitude) | **conditional** | `locationOfOrigin` (narrowMatch) |
| sample coordinator | **conditional** | `maintainer` (narrowMatch), `contributor` (narrowMatch) |
| GAL | **conditional** | `contributor` (narrowMatch) |
| specimen_id | **conditional** | `identifier` (narrowMatch), `alternateIdentifier` (narrowMatch) |
| GAL_sample_id | **conditional** | `identifier` (narrowMatch), `alternateIdentifier` (narrowMatch) |
| proxy voucher | **external** | Candidate links are isRelatedTo or hasPart. Their definitions establish no voucher made from a different proxy specimen. The submitter must obtain that explicit provenance and the institution or collection identifier from the voucher record. |
| proxy biomaterial | **external** | Candidates are isRelatedTo and isPartOf. A generic related item or supersample is not evidence that separate material served as the proxy. Use the submitter’s proxy record and collection-issued identifier. |
| bio_material | **conditional** | `isPartOf` (narrowMatch) |
| culture_or_strain_id | **external** | Candidates are cellType, taxonomicRange, sampleType and isPartOf. Neither an organism class nor a supersample link identifies the living culturable named laboratory strain that supplied the sequenced material. Obtain the exact strain designation from the culture or lab record. |
| depth | **external** | Candidates are locationOfOrigin, collectionMethod and sampleQuantity. Geospatial elevation is relative to a different datum. A method description or sample-size value does not establish a measurement below the particular local surface. Obtain depth from sampling logs or the submitter. |

## Worked example

[Worked BioSample record and target values](worked_example.md).
