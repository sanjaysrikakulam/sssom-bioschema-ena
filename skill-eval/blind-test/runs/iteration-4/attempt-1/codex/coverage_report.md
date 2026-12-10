# Coverage report

## BioSample 0.2-DRAFT to ENA ERC000053

File: `biosample-0.2-draft_to_ERC000053.sssom.tsv` (next to its set config) · version 0.1.0 · 95 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:closeMatch` 1, `skos:exactMatch` 4, `skos:narrowMatch` 1, `skos:relatedMatch` 40

No-match rows: 43 unmapped source properties, 5 target fields without a source.

Target status counts: conditional 34, external 5, lookup 3

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalStructure (broadMatch, conditional) | anatomicalStructure: Copy the explicit organ or tissue name from Text or the label of AnatomicalStructure or DefinedTerm. For a URL require a verified anatomical label. Confirm this names the material’s source anatomy and excludes cells. Ambiguous or conflicting terms → submitter. |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: Use the explicit stage text or DefinedTerm label only after confirming it describes the source organism at collection, including where creation and collection coincide. Use a QuantitativeValue age only with a documented taxon-specific age-class interpretation from the submitter. Require the exact allowed ERC000053 label. Unmatched, unresolved or conflicting values → submitter. Missing labels require independent evidence. |
| project name | mandatory | **conditional** | project (relatedMatch, conditional), studyTitle (relatedMatch, conditional) | project: Use project.name only when the project is documented as the one that organized sequencing for this sample. Pool distinct documented qualifying project names. Ask the submitter to resolve conflicting names for the same project or a missing name. ; Prefer project.name for the same project and use verified studyTitle only if no qualifying project name is available for that project. Retain one name per distinct project and send verified conflicts to the submitter. / studyTitle: Use studyTitle only when the submitter confirms the study is the project that organized this sample’s sequencing and the title is also its official project name. Use as fallback for that project when project.name is unavailable. Send verified same-project disagreement to the submitter; a study-only title supplies nothing. ; Prefer project.name for the same project and use verified studyTitle only if no qualifying project name is available for that project. Retain one name per distinct project and send verified conflicts to the submitter. |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: Read collector.name for each documented Person or Organization that collected the submitted specimen. If several verified co-collectors exist, join distinct names with semicolon-space in one text value. Missing names, conflicting identities or earlier-event-only collectors → submitter. |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: Use dateCollected for the collection event of the submitted sample, the default in a one-event record. Where multiple events are evidenced, only use the confirmed sequencing collection. Serialize Date or DateTime as ISO text. Use an interval only if both endpoints are independently documented for that event. Validate real calendar, time, known precision and any asserted interval ordering as described in protocol/conventions.md, then full-match the target XML regex. Preserve precision; UTC normalization is allowed only if lossless. Invalid, ambiguous or non-fitting values → submitter. |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Only for the verified sequencing collection site (default in a one-event record). Read latitude from locationOfOrigin GeoCoordinates or Place.geo, or from explicitly axis-labelled coordinate text. Require WGS84, decimal degrees, the physical axis bound and a full match to the field regex. Missing, ambiguous or non-fitting values → submitter. |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Only for the verified sequencing collection site (default in a one-event record). Read longitude from locationOfOrigin GeoCoordinates or Place.geo, or from explicitly axis-labelled coordinate text. Require WGS84, decimal degrees, the physical axis bound and a full match to the field regex. Missing, ambiguous or non-fitting values → submitter. |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Only for the verified sequencing collection site (default in a one-event record). Use Place.address.addressRegion and addressLocality, or verified equivalents explicitly labelled in location text. Join region then locality as one text value. A generic name, coordinate-only input, or a missing component → submitter. |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: Copy habitat Text for the submitted collection site. For the JSON-LD DefinedTerm or URL range, use its verified habitat label and retain the EnvO identifier when known, paired with the label in the same value. Other-event descriptions, ambiguous labels or conflicts → submitter. |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: Copy explicit sex Text or the verified biological-sex label of a DefinedTerm or URL for the individual that supplied the sample. Unlabelled or ambiguous terms and conflicting statements → submitter. |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Only for the verified sequencing collection site (default in a one-event record). Read the country from GeoCoordinates.addressCountry or Place.address.addressCountry, or an explicitly stated country or sea from the location text or verified marine Place. Require one exact checklist term. Normalize a documented alias only when it names the same listed entity. Ambiguous, conflicting, coordinate-only or unlisted values → submitter. |
| collecting institution | mandatory | **conditional** | collector (relatedMatch, conditional) | collector: For a Person collector, use the name and address of the collector.affiliation Organization that applied at collection. For an Organization collector, use its name and address only if it is confirmed as the responsible collecting institution. Render one Institute Name, Institute Address. Missing address, multiple competing institutions or unclear collection affiliation → submitter. |
| specimen_voucher | recommended | **conditional** | alternateIdentifier (relatedMatch, conditional), isRelatedTo (relatedMatch, conditional), identifier (relatedMatch, conditional) | alternateIdentifier: Use alternateIdentifier.value only on a PropertyValue with propertyID exactly specimen_voucher (protocol/conventions.md) and documented issuer and specimen or sample referent. Require a verified curated accession for the physical specimen retained after sequencing. Validate institution, optional collection, and voucher ID per protocol/conventions.md. Untyped, unverifiable or misassigned values → submitter. ; Pool distinct verified vouchers from identifier, alternateIdentifier and isRelatedTo as separate values; conflicting references to the same physical object → submitter. / isRelatedTo: Only when the link is independently documented as the retained physical specimen for this submission, take the curated accession of the physical specimen retained after sequencing. Validate institution code, optional collection code, and item identifier per protocol/conventions.md. Unverified links and misassigned identifiers → submitter. ; Pool distinct verified vouchers from identifier, alternateIdentifier and isRelatedTo as separate values; conflicting references to the same physical object → submitter. / identifier: Use identifier.value only on a PropertyValue with propertyID exactly specimen_voucher (protocol/conventions.md) and documented issuer and specimen or sample referent. Require a verified curated accession for the physical specimen retained after sequencing. Validate institution, optional collection, and voucher ID per protocol/conventions.md. Untyped, unverifiable or misassigned values → submitter. ; Pool distinct verified vouchers from identifier, alternateIdentifier and isRelatedTo as separate values; conflicting references to the same physical object → submitter. |

### Source properties without a target in `ena:ERC000053`

- **BioSample** (4): scientificName, anatomicalSystem, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (25): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, contributor, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 21, external 5, lookup 3

### Optional target fields

| Field | Status | Source properties or external evidence needed |
|---|---|---|
| Latitude Start (`latitude_start`) | conditional | `locationOfOrigin` (relatedMatch) |
| Longitude Start (`longitude_start`) | conditional | `locationOfOrigin` (relatedMatch) |
| Latitude End (`latitude_end`) | conditional | `locationOfOrigin` (relatedMatch) |
| Longitude End (`longitude_end`) | conditional | `locationOfOrigin` (relatedMatch) |
| relationship (`relationship`) | conditional | `isRelatedTo` (relatedMatch), `hasPart` (relatedMatch), `isPartOf` (relatedMatch) |
| sample symbiont of (`sample_symbiont_of`) | lookup | `isRelatedTo` (relatedMatch) |
| symbiont (`symbiont`) | conditional | `isRelatedTo` (relatedMatch) |
| sample collection method (`sample_collection_method`) | conditional | `collectionMethod` (narrowMatch) |
| sample coordinator affiliation (`sample_coordinator_affiliation`) | conditional | `maintainer` (relatedMatch) |
| sample same as (`sample_same_as`) | lookup | `isRelatedTo` (relatedMatch), `sameAs` (relatedMatch) |
| sample derived from (`sample_derived_from`) | lookup | `isRelatedTo` (relatedMatch), `isPartOf` (relatedMatch) |
| barcoding center (`barcoding_center`) | external | Submitter must name the barcoding center for this sample. contributor, project and sampleProcess do not document the responsible barcoding center. |
| tolid (`tolid`) | conditional | `alternateIdentifier` (relatedMatch), `identifier` (relatedMatch) |
| identified_by (`identified_by`) | external | Submitter must identify the expert who performed taxonomic identification. collector and contributor establish different or unspecified roles. |
| elevation (`elevation`) | conditional | `locationOfOrigin` (relatedMatch) |
| identifier_affiliation (`identifier_affiliation`) | external | Submitter must identify the institution responsible for the taxonomic identification. collector.affiliation concerns collection, and contributor carries no identification role. |
| original collection date (`original_collection_date`) | conditional | `dateCollected` (relatedMatch) |
| original geographic location (`original_geographic_location`) | conditional | `locationOfOrigin` (relatedMatch) |
| original geographic location (latitude) (`original_geographic_location_latitude`) | conditional | `locationOfOrigin` (relatedMatch) |
| original geographic location (longitude) (`original_geographic_location_longitude`) | conditional | `locationOfOrigin` (relatedMatch) |
| sample coordinator (`sample_coordinator`) | conditional | `maintainer` (relatedMatch) |
| GAL (`gal`) | external | Submitter must supply the responsible acquisition lab and confirm one exact value from the 55-value list. project, contributor and collector do not establish that responsibility. |
| specimen_id (`specimen_id`) | conditional | `alternateIdentifier` (relatedMatch), `identifier` (relatedMatch) |
| GAL_sample_id (`gal_sample_id`) | conditional | `alternateIdentifier` (relatedMatch), `identifier` (relatedMatch) |
| proxy voucher (`proxy_voucher`) | conditional | `isRelatedTo` (relatedMatch) |
| proxy biomaterial (`proxy_biomaterial`) | conditional | `isRelatedTo` (relatedMatch) |
| bio_material (`bio_material`) | conditional | `isRelatedTo` (relatedMatch) |
| culture_or_strain_id (`culture_or_strain_id`) | conditional | `isRelatedTo` (relatedMatch) |
| depth (`depth`) | external | Submitter must supply depth below the local surface in the XML’s millimetres. GeoCoordinates.elevation is not depth. The XML regex is scalar although the description mentions intervals; verify interval handling with ENA before submitting an interval. |

## Worked example

See `worked_example.md` (next to this report).
