# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA Tree of Life ERC000053

File: `biosample-0.2-draft_to_erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 104 rows

Positive rows per predicate: `skos:broadMatch` 3, `skos:closeMatch` 1, `skos:exactMatch` 4, `skos:narrowMatch` 53, `skos:relatedMatch` 1

No-match rows: 41 unmapped source properties, 1 target fields without a source.

Target status counts: conditional 41, external 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional) | anatomicalStructure: Transfer the source organ or tissue as its AnatomicalStructure.name, DefinedTerm.name or verified URL label. Require it to identify the sampled part and agree with any other verified value. Cells, labels only naming a wider system, unverified codes and conflicts go to the submitter. |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: Take Text, DefinedTerm.name or the unambiguous labeled stage represented by the source value only when it describes the source organism at collection. Select one exact pinned lifestage token. Numerical age alone and non-enumerated stages go to the submitter. A stage of a later-created or processed aliquot is excluded. |
| project name | mandatory | **conditional** | project (narrowMatch, conditional), studyTitle (relatedMatch, conditional) | project: Only when this ResearchProject organized sequencing for this sample, use project.name. Deduplicate names. Prefer over studyTitle per protocol/conventions.md for the same project. A verified conflict goes to the submitter. Missing or unconfirmed names leave the field pending. / studyTitle: Only use the existing studyTitle literal if confirmed as an accepted name for the project that organized this sample’s sequencing. Prefer verified project.name for the same project if consistent. Conflicting verified names go to the submitter. |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: Transfer Person.name or Organization.name for the actual collection event. Combine verified names in one semicolon-separated text value in source order. Keep givenName plus familyName only if that yields the verified full display name. Missing names or uncertain roles go to the submitter. |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: Take dateCollected of the collection of this sample for sequencing (default with no contrary event evidence). Earlier ex-situ dates route only to original_collection_date if eligible. Conflicting events or distinct values require submitter resolution. Validate real calendar/time values and full-match the target XML regex. Convert explicit offsets to UTC with Z if needed without changing the instant. Keep precision. Invalid values, unsupported fractions, nonmatching syntax or unclear events go to the submitter. |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: Use only for this sample’s sequencing collection (default if no contrary event evidence). Route eligible documented earlier material only to original fields. Other event ambiguity goes to review. Take one GeoCoordinates directly or through Place.geo. Require one verified WGS84 point. Parse both coordinates as decimal degrees, apply latitude [-90,90] and longitude [-180,180], preserve precision and full-match both XML regexes. Missing parts, unsafe precision or conflict go to the submitter. Emit latitude only together with geographic_location_longitude from this same point under the project pairing rule. |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional, joint) | locationOfOrigin: Use only for this sample’s sequencing collection (default if no contrary event evidence). Route eligible documented earlier material only to original fields. Other event ambiguity goes to review. Take one GeoCoordinates directly or through Place.geo. Require one verified WGS84 point. Parse both coordinates as decimal degrees, apply latitude [-90,90] and longitude [-180,180], preserve precision and full-match both XML regexes. Missing parts, unsafe precision or conflict go to the submitter. Emit longitude only together with geographic_location_latitude from this same point under the project pairing rule. |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: Use only for this sample’s sequencing collection (default if no contrary event evidence). Route eligible documented earlier material only to original fields. Other event ambiguity goes to review. Take verified Place.address.addressRegion and addressLocality, or those two explicitly labeled components of source Text. Serialize region, locality. When either is missing or describes a mailing/processing site, ask the submitter. |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: Transfer Text describing the material’s sampling habitat, or the verified name of a DefinedTerm or supplied label of a habitat URL in the JSON-LD range. Prefer ENVO-backed terms where present. Send unlabeled URLs, unrelated locations or distinct conflicting values to the submitter. |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: Transfer unambiguous Text or DefinedTerm.name for the biological source organism. A URL may transfer only via its verified label from the record or submitter. Unlabeled, conflicting or wrong-organism values go to the submitter. |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: Use only for this sample’s sequencing collection (default if no contrary event evidence). Route eligible documented earlier material only to original fields. Other event ambiguity goes to review. Take Place.address.addressCountry or GeoCoordinates.addressCountry (Country.name or text), or a country/sea explicitly identified in source text. Require exactly one token in the pinned enumeration. Confirm code/name aliases without dropping qualifiers. Where only a validated point exists, use a verified geographic-boundary lookup as fallback. Ambiguity or no list match goes to the submitter. |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: Select one collecting Person’s affiliation via collector.affiliation (Organization) confirmed for that person’s collection role. Render Organization.name and Organization.address as Institute Name, Institute Address. The address must be verified text or explicit PostalAddress components. Use the same collector as in collected_by. A bare laboratory name or an Organization collector alone cannot document a person’s affiliation. Missing or conflicting values go to the submitter. |
| specimen_voucher | recommended | **conditional** | isRelatedTo (narrowMatch, conditional) | isRelatedTo: Only when the record or submitter confirms the linked item is the physical voucher specimen that remains after sequencing. Use only a linked entity’s identifier or a confirmed identifier from its authoritative URL. Check kind and referent as well as value. Reject self-links. Missing evidence, competing claims or invalid formats go to the submitter. Use the linked item’s verified INSDC-collection identifier with a controlled institution code, optional controlled collection code and item ID, in that order. Check the applicable institution/collection codes from submitter evidence and preserve a documented two- or three-component representation. Deduplicate verified values. Unknown codes or ambiguous roles go to the submitter. |

### Source properties without a target in `ERC000053:checklist`

- **BioSample** (4): scientificName, anatomicalSystem, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (23): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 28, external 1

### Optional target fields

| Field (ERC000053 FIELD/NAME) | Status | Source properties or submitter input |
|---|---|---|
| `latitude_start` | **conditional** | locationOfOrigin |
| `longitude_start` | **conditional** | locationOfOrigin |
| `latitude_end` | **conditional** | locationOfOrigin |
| `longitude_end` | **conditional** | locationOfOrigin |
| `relationship` | **conditional** | isRelatedTo, hasPart, isPartOf |
| `sample_symbiont_of` | **conditional** | isRelatedTo |
| `symbiont` | **conditional** | isRelatedTo |
| `sample_collection_method` | **conditional** | collectionMethod |
| `sample_coordinator_affiliation` | **conditional** | contributor, maintainer, contactPoint |
| `sample_same_as` | **conditional** | sameAs, isRelatedTo |
| `sample_derived_from` | **conditional** | isPartOf, isRelatedTo |
| `barcoding_center` | **conditional** | contributor, maintainer, contactPoint |
| `tolid` | **conditional** | identifier, alternateIdentifier |
| `identified_by` | **conditional** | contributor, maintainer, contactPoint |
| `elevation` | **conditional** | locationOfOrigin |
| `identifier_affiliation` | **conditional** | contributor, maintainer, contactPoint |
| `original_collection_date` | **conditional** | dateCollected |
| `original_geographic_location` | **conditional** | locationOfOrigin |
| `original_geographic_location_latitude` | **conditional** | locationOfOrigin |
| `original_geographic_location_longitude` | **conditional** | locationOfOrigin |
| `sample_coordinator` | **conditional** | contributor, maintainer, contactPoint |
| `gal` | **conditional** | contributor, maintainer, contactPoint |
| `specimen_id` | **conditional** | identifier, alternateIdentifier |
| `gal_sample_id` | **conditional** | identifier, alternateIdentifier |
| `proxy_voucher` | **conditional** | isRelatedTo |
| `proxy_biomaterial` | **conditional** | isRelatedTo |
| `bio_material` | **conditional** | isPartOf, isRelatedTo |
| `culture_or_strain_id` | **conditional** | isRelatedTo |
| `depth` | **external** | Supply measured subsurface distance and unit from sampling records. locationOfOrigin is excluded by the brief; GeoCoordinates.elevation uses a different vertical referent, sampleQuantity measures the sample and additionalProperty is transport only. |

## Worked example

See `worked_example.md` (next to this report).
