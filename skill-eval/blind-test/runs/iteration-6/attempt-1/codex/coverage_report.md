# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA ERC000053

File: `bioschemas-biosample-0.2-draft_to_erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 97 rows

Positive rows per predicate: `skos:broadMatch` 3, `skos:exactMatch` 2, `skos:narrowMatch` 49, `skos:relatedMatch` 1

No-match rows: 40 unmapped source properties, 2 target fields without a source.

Target status counts: conditional 40, external 2

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional) | anatomicalStructure: anatomicalStructure (AnatomicalStructure.name or DefinedTerm.name) → organ or tissue label |
| lifestage | mandatory | **conditional** | developmentalStage (narrowMatch, conditional) | developmentalStage: developmentalStage (Text, DefinedTerm.name, or QuantitativeValue.value with unit) → ENA life-stage term ; when the record or submitter confirms the source organism’s stage at collection |
| project name | mandatory | **conditional** | project (narrowMatch, conditional), studyTitle (narrowMatch, conditional) | project: project.ResearchProject.name → project name ; when the record or submitter confirms that it organised sequencing ; precedence: project before studyTitle for the same sequencing project / studyTitle: studyTitle → project name ; when the record or submitter confirms that this study is the sequencing project ; precedence: project before studyTitle for the same sequencing project |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector (Person.name or Organization.name) → collector name ; when the record identifies the collector of the checklist specimen |
| collection date | mandatory | **conditional** | dateCollected (broadMatch, conditional) | dateCollected: dateCollected → collection instant as ISO text ; use the ordinary collection event, as evidenced by the record or confirmed by the submitter |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin (GeoCoordinates or Place.geo.GeoCoordinates).latitude → WGS84 decimal degrees ; use the ordinary collection point evidenced by the record or confirmed by the submitter |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin (GeoCoordinates or Place.geo.GeoCoordinates).longitude → WGS84 decimal degrees ; use the ordinary collection point evidenced by the record or confirmed by the submitter |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin (Place.address.PostalAddress.addressRegion and addressLocality, Place.name and containedInPlace.name for a designated locality and region, or Text explicitly designating both) → region and locality ; use the ordinary collection event evidenced by the record or confirmed by the submitter |
| habitat | mandatory | **conditional** | environmentalSystem (broadMatch, conditional) | environmentalSystem: environmentalSystem (Text or DefinedTerm.name) → habitat description |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex (Text or DefinedTerm.name) → sex label |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin (Place.address.PostalAddress.addressCountry as Country.name or text, or Place.name/Text explicitly identifying the country or sea) → INSDC geographic label ; use the ordinary collection event evidenced by the record or confirmed by the submitter |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector (Person.affiliation, Person.worksFor, or the collector Organization itself) → Organization.name and Organization.address ; when the record or submitter confirms the member institution of the collector at collection |
| specimen_voucher | recommended | **conditional** | isRelatedTo (narrowMatch, conditional) | isRelatedTo: isRelatedTo → linked specimen’s confirmed collection voucher identifier ; only an existing link whose target and physical specimen retained as the voucher after sequencing are confirmed by the record or submitter |

### Source properties without a target in `enachecklist:ERC000053`

- **BioSample** (4): scientificName, anatomicalSystem, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (23): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, citation, isControl
- **Thing** (8): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, potentialAction, subjectOf, url

Optional fields (29): conditional 27, external 2

## Worked example

See `worked_example.md` (next to this report).

## Optional target fields

| Field (XML label) | Status | Source or external evidence |
|---|---|---|
| Latitude Start | **conditional** | locationOfOrigin (narrowMatch) |
| Longitude Start | **conditional** | locationOfOrigin (narrowMatch) |
| Latitude End | **conditional** | locationOfOrigin (narrowMatch) |
| Longitude End | **conditional** | locationOfOrigin (narrowMatch) |
| relationship | **conditional** | isRelatedTo (narrowMatch) / hasPart (narrowMatch) / isPartOf (narrowMatch) |
| sample symbiont of | **conditional** | isRelatedTo (narrowMatch) |
| symbiont | **conditional** | isRelatedTo (relatedMatch) |
| sample collection method | **conditional** | collectionMethod (narrowMatch) |
| sample coordinator affiliation | **conditional** | maintainer (narrowMatch) / contributor (narrowMatch) |
| sample same as | **conditional** | isRelatedTo (narrowMatch) / sameAs (narrowMatch) |
| sample derived from | **conditional** | isRelatedTo (narrowMatch) / isPartOf (narrowMatch) |
| barcoding center | **conditional** | contributor (narrowMatch) |
| tolid | **conditional** | alternateIdentifier (narrowMatch) / identifier (narrowMatch) |
| identified_by | **conditional** | collector (narrowMatch) / contributor (narrowMatch) |
| elevation | **conditional** | locationOfOrigin (narrowMatch) |
| identifier_affiliation | **conditional** | collector (narrowMatch) / contributor (narrowMatch) |
| original collection date | **conditional** | dateCollected (narrowMatch) |
| original geographic location | **conditional** | locationOfOrigin (narrowMatch) |
| original geographic location (latitude) | **conditional** | locationOfOrigin (narrowMatch) |
| original geographic location (longitude) | **conditional** | locationOfOrigin (narrowMatch) |
| sample coordinator | **conditional** | maintainer (narrowMatch) / contributor (narrowMatch) |
| GAL | **conditional** | submitter (narrowMatch) / contributor (narrowMatch) |
| specimen_id | **conditional** | alternateIdentifier (narrowMatch) / identifier (narrowMatch) |
| GAL_sample_id | **conditional** | alternateIdentifier (narrowMatch) / identifier (narrowMatch) / name (narrowMatch) |
| proxy voucher | **conditional** | isRelatedTo (narrowMatch) |
| proxy biomaterial | **conditional** | isRelatedTo (narrowMatch) |
| bio_material | **conditional** | isRelatedTo (narrowMatch) / isPartOf (narrowMatch) |
| culture_or_strain_id | **external** | Obtain the named living, culturable strain from the culture or laboratory record. cellType can name a cell line and sampleType can name a category. isPartOf and isRelatedTo can link samples, but no pinned definition identifies a living strain or its relation as the source of the sequenced material. |
| depth | **external** | Obtain the measurement below the local surface from sampling records. locationOfOrigin can give site elevation relative to a different datum. sampleQuantity measures the sample and additionalProperty is generic transport. None establishes the requested depth. |
