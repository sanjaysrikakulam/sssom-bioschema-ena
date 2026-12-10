# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA ERC000053

File: `biosample_to_erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 93 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:closeMatch` 1, `skos:exactMatch` 4, `skos:narrowMatch` 1, `skos:relatedMatch` 45

No-match rows: 40 unmapped source properties, 1 target fields without a source.

Target status counts: conditional 34, external 1, lookup 7

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional) | anatomicalStructure: Use the same organ or tissue identified by AnatomicalStructure.name, DefinedTerm.name or a confirmed label for a controlled URL. Exclude cells and verify actual anatomical origin. Bare or ambiguous URLs require submitter confirmation. Missing, invalid or conflicting evidence → submitter. |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: Use Text or DefinedTerm.name only when it represents the source organism’s stage at collection. Map exact or unambiguously confirmed labels to one of the pinned choices. QuantitativeValue requires a submitter-confirmed conversion to a life stage for that organism. Missing, invalid or conflicting evidence → submitter. |
| project name | mandatory | **conditional** | project (relatedMatch, conditional), studyTitle (relatedMatch, conditional) | project: Use ResearchProject.name for the confirmed project that organized this sample’s sequencing. Emit separately where multiple such projects are documented. Prefer this path to studyTitle. Deduplicate. Conflicting project attributions → submitter. Missing, invalid or conflicting evidence → submitter. / studyTitle: Only when the documented study is itself the project that organized sequencing and studyTitle is that project’s name. Use only if project yields no verified name. Deduplicate verified names and refer conflicts to the submitter. Missing, invalid or conflicting evidence → submitter. |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: Use the collector’s Person.name or Organization.name when the agent collected the submitted specimen. If several are documented, deduplicate and join into one semicolon-separated text value in reported order. Refer ambiguous identities or missing labels to the submitter. |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: Use the sequencing collection event. Default to the event described for this sample unless record evidence indicates a different event. When ambiguous, ask the submitter. Serialize a valid Date or DateTime as ISO text at its known precision and full-match the pinned XML regex. For offsets, use an exact UTC conversion ending in Z if needed and accepted. Reject invalid calendar or time values, unsupported fractional seconds, and intervals outside the declared source range. Missing, invalid or conflicting evidence → submitter. |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Use the sequencing collection event. Default to the event described for this sample unless record evidence indicates a different event. When ambiguous, ask the submitter. Extract latitude, within ±90 degrees. Read GeoCoordinates directly or Place.geo, or an explicitly labelled observation in Text. Require WGS84 decimal degrees, numeric bounds and the exact target regex. Preserve precision. Missing, invalid or conflicting evidence → submitter. |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Use the sequencing collection event. Default to the event described for this sample unless record evidence indicates a different event. When ambiguous, ask the submitter. Extract longitude, within ±180 degrees. Read GeoCoordinates directly or Place.geo, or an explicitly labelled observation in Text. Require WGS84 decimal degrees, numeric bounds and the exact target regex. Preserve precision. Missing, invalid or conflicting evidence → submitter. |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Use the sequencing collection event. Default to the event described for this sample unless record evidence indicates a different event. When ambiguous, ask the submitter. Extract region and locality from Place.address.addressRegion and addressLocality or explicitly labelled text. Emit region followed by locality. Unlabelled or incomplete names and a bare point → submitter. |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: Use the sequencing collection event. Default to the event described for this sample unless record evidence indicates a different event. When ambiguous, ask the submitter. Use the habitat Text or an unambiguous label for the habitat DefinedTerm or URL. Prefer an EnvO term when already available. If more than one habitat could describe the material, ask the submitter to confirm a single description. Missing, invalid or conflicting evidence → submitter. |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: Use the explicit Text or DefinedTerm.name denoting the source organism’s biological sex. For a controlled URL require an unambiguous submitter-confirmed label. Missing, invalid or conflicting evidence → submitter. |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Use the sequencing collection event. Default to the event described for this sample unless record evidence indicates a different event. When ambiguous, ask the submitter. Read Place.address.addressCountry or the explicitly identified country or sea from the location value. Use exactly one literal allowed by the pinned XML. Ambiguous names, unsupplied aliases and coordinates alone → submitter. Do not synthesize missing-data codes. |
| collecting institution | mandatory | **conditional** | collector (relatedMatch, conditional) | collector: Only for an institution documented as the affiliation of a person who collected the specimen. Read that Person.affiliation and its Organization.name and address, or a collector Organization explicitly confirmed as the collector’s institution. Format as Institute Name, Institute Address. If several plausible affiliations remain, ask for the single institution. Missing, invalid or conflicting evidence → submitter. |
| specimen_voucher | recommended | **lookup** | isRelatedTo (relatedMatch, lookup) | isRelatedTo: Only for a related object independently documented as the physical specimen retained after sequencing, with a confirmed voucher designation. Use the verified curated collection identifier for that retained specimen. Emit institution_code:collection_code:identifier, omitting the collection segment only when unavailable and the two-segment form is confirmed. Verify INSDC institution and applicable collection codes with the controlled vocabulary or submitter-supplied registry evidence. Deduplicate. Missing, invalid or conflicting evidence → submitter. |

### Source properties without a target in `ena:ERC000053`

- **BioSample** (4): scientificName, anatomicalSystem, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (23): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, citation, isControl
- **Thing** (8): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, potentialAction, subjectOf, url

Optional fields (29): conditional 22, external 1, lookup 6

### Optional target fields

| Field | Status | Source properties or reason |
|---|---|---|
| Latitude Start | **conditional** | locationOfOrigin (relatedMatch) |
| Longitude Start | **conditional** | locationOfOrigin (relatedMatch) |
| Latitude End | **conditional** | locationOfOrigin (relatedMatch) |
| Longitude End | **conditional** | locationOfOrigin (relatedMatch) |
| relationship | **conditional** | isRelatedTo (relatedMatch), isPartOf (relatedMatch), hasPart (relatedMatch) |
| sample symbiont of | **lookup** | isRelatedTo (relatedMatch) |
| symbiont | **conditional** | isRelatedTo (relatedMatch), sampleType (relatedMatch) |
| sample collection method | **conditional** | collectionMethod (narrowMatch) |
| sample coordinator affiliation | **conditional** | maintainer (relatedMatch) |
| sample same as | **lookup** | sameAs (relatedMatch), isRelatedTo (relatedMatch) |
| sample derived from | **lookup** | isRelatedTo (relatedMatch), isPartOf (relatedMatch) |
| barcoding center | **conditional** | contributor (relatedMatch) |
| tolid | **conditional** | identifier (relatedMatch), alternateIdentifier (relatedMatch) |
| identified_by | **conditional** | contributor (relatedMatch) |
| elevation | **conditional** | locationOfOrigin (relatedMatch) |
| identifier_affiliation | **conditional** | contributor (relatedMatch) |
| original collection date | **conditional** | dateCollected (relatedMatch) |
| original geographic location | **conditional** | locationOfOrigin (relatedMatch) |
| original geographic location (latitude) | **conditional** | locationOfOrigin (relatedMatch) |
| original geographic location (longitude) | **conditional** | locationOfOrigin (relatedMatch) |
| sample coordinator | **conditional** | maintainer (relatedMatch) |
| GAL | **conditional** | maintainer (relatedMatch) |
| specimen_id | **conditional** | identifier (relatedMatch), alternateIdentifier (relatedMatch), name (relatedMatch) |
| GAL_sample_id | **conditional** | identifier (relatedMatch), alternateIdentifier (relatedMatch), name (relatedMatch) |
| proxy voucher | **lookup** | isRelatedTo (relatedMatch) |
| proxy biomaterial | **lookup** | isRelatedTo (relatedMatch) |
| bio_material | **lookup** | isRelatedTo (relatedMatch) |
| culture_or_strain_id | **conditional** | isRelatedTo (relatedMatch) |
| depth | **external** | Supply measured vertical distance below the local surface, with unit and any interval, from the sampling record. locationOfOrigin can supply absolute elevation but does not define the distance below the local surface. sampleQuantity records sample size. |

## Worked example

See `worked_example.md` (next to this report).
