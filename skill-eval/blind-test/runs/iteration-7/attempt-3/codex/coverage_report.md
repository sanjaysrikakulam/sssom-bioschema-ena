# Coverage report

## BioSchemas BioSample 0.2-DRAFT → ENA ERC000053

File: `biosample-0.2-draft_to_erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 97 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:closeMatch` 1, `skos:exactMatch` 4, `skos:narrowMatch` 51

No-match rows: 40 unmapped source properties, 0 target fields without a source.

Target status counts: conditional 42

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional), anatomicalSystem (narrowMatch, conditional) | anatomicalStructure: anatomicalStructure → AnatomicalStructure.name, DefinedTerm.name or the organ/tissue named by a URL ; first, ahead of anatomicalSystem for organism_part / anatomicalSystem: anatomicalSystem → AnatomicalSystem.name, DefinedTerm.name or the system named by a URL ; only if the named system itself was the source part (A1) ; after anatomicalStructure |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage (Text, DefinedTerm.name, or an age from QuantitativeValue.value or minValue/maxValue with its unit) → ENA life-stage label |
| project name | mandatory | **conditional** | project (narrowMatch, conditional) | project: project(ResearchProject).name → project name ; select the project under which sequencing for this specimen was organized (R2) |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector → Person.name or Organization.name |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected → collection date/time as ISO text ; use for the submission collection unless evidence identifies a different event (E1) |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin as GeoCoordinates, as Place with direct coordinates, or as Place.geo(GeoCoordinates) → latitude in decimal degrees ; use the submission collection point (E1, G1) ; joint with ERC000053:geographic_location_longitude |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: locationOfOrigin as GeoCoordinates, as Place with direct coordinates, or as Place.geo(GeoCoordinates) → longitude in decimal degrees ; use the submission collection point (E1, G1) ; joint with ERC000053:geographic_location_latitude |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin as Text explicitly naming both components, or (Place/GeoCoordinates).address(PostalAddress).addressRegion (Text/AdministrativeArea.name) + addressLocality, or Place.name and its containing AdministrativeArea.name → region and locality ; use the submission collection site (E1, G1) |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: environmentalSystem → Text or DefinedTerm.name, or the habitat term explicitly identified by the URL |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex → Text or DefinedTerm.name, or the sex label explicitly identified by the URL |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin as Text explicitly naming country/sea, or the addressCountry of its PostalAddress, GeoCoordinates or nested Place.geo(GeoCoordinates/GeoShape), or Place.containedInPlace with confirmed country/sea type → country/sea name (Country.name where structured) ; use the submission collection site (E1, G1) |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: collector(Person).affiliation/worksFor or collector(Organization) → Organization.name + address ; select the institution the collecting person belonged to for this collection (R1) |
| specimen_voucher | recommended | **conditional** | isRelatedTo (narrowMatch, conditional) | isRelatedTo: isRelatedTo → linked Sample.identifier/alternateIdentifier or explicitly identified linked Text/URL value ; only for the physical specimen remaining after sequencing with its collection-issued identifier (L2) |

### Source properties without a target in `enaxml:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (4): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation
- **Sample** (24): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyTitle, studyID, sampleAvailability, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 29

### Optional target fields

| Field | Status | Source properties (predicate) |
|---|---|---|
| Latitude Start | **conditional** | locationOfOrigin (narrowMatch) |
| Longitude Start | **conditional** | locationOfOrigin (narrowMatch) |
| Latitude End | **conditional** | locationOfOrigin (narrowMatch) |
| Longitude End | **conditional** | locationOfOrigin (narrowMatch) |
| relationship | **conditional** | isPartOf (narrowMatch), hasPart (narrowMatch), isRelatedTo (narrowMatch) |
| sample symbiont of | **conditional** | isRelatedTo (narrowMatch) |
| symbiont | **conditional** | isRelatedTo (narrowMatch) |
| sample collection method | **conditional** | collectionMethod (narrowMatch) |
| sample coordinator affiliation | **conditional** | maintainer (narrowMatch), contactPoint (narrowMatch), contributor (narrowMatch) |
| sample same as | **conditional** | sameAs (narrowMatch) |
| sample derived from | **conditional** | isPartOf (narrowMatch), isRelatedTo (narrowMatch) |
| barcoding center | **conditional** | contributor (narrowMatch), project (narrowMatch) |
| tolid | **conditional** | identifier (narrowMatch), alternateIdentifier (narrowMatch) |
| identified_by | **conditional** | contributor (narrowMatch) |
| elevation | **conditional** | locationOfOrigin (narrowMatch) |
| identifier_affiliation | **conditional** | contributor (narrowMatch) |
| original collection date | **conditional** | dateCollected (narrowMatch) |
| original geographic location | **conditional** | locationOfOrigin (narrowMatch) |
| original geographic location (latitude) | **conditional** | locationOfOrigin (narrowMatch) |
| original geographic location (longitude) | **conditional** | locationOfOrigin (narrowMatch) |
| sample coordinator | **conditional** | maintainer (narrowMatch), contactPoint (narrowMatch), contributor (narrowMatch) |
| GAL | **conditional** | contributor (narrowMatch), project (narrowMatch) |
| specimen_id | **conditional** | identifier (narrowMatch), alternateIdentifier (narrowMatch) |
| GAL_sample_id | **conditional** | identifier (narrowMatch), alternateIdentifier (narrowMatch) |
| proxy voucher | **conditional** | isRelatedTo (narrowMatch) |
| proxy biomaterial | **conditional** | isRelatedTo (narrowMatch) |
| bio_material | **conditional** | isRelatedTo (narrowMatch), isPartOf (narrowMatch) |
| culture_or_strain_id | **conditional** | taxonomicRange (narrowMatch), isRelatedTo (narrowMatch) |
| depth | **conditional** | collectionMethod (narrowMatch) |

## Worked example

See the [worked example](worked_example.md).
