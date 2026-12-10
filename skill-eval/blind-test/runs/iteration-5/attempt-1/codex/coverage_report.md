# Coverage report

## BioSample 0.2-DRAFT to ENA ERC000053 Tree of Life Checklist

File: `biosample-0.2-draft_to_erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 92 rows

Positive rows per predicate: `skos:broadMatch` 2, `skos:closeMatch` 1, `skos:exactMatch` 4, `skos:narrowMatch` 41, `skos:relatedMatch` 1

No-match rows: 42 unmapped source properties, 1 target fields without a source.

Target status counts: conditional 41, external 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalSystem (broadMatch, conditional), anatomicalStructure (broadMatch, conditional) | anatomicalSystem: Only use the actual sampled non-cell anatomical source. Take existing AnatomicalStructure.name, AnatomicalSystem.name or DefinedTerm.name as appropriate to the property. A URI needs an already documented label. Prefer the verified anatomicalStructure. Fall back to anatomicalSystem if there is no usable structure, the system is confirmed as the actual sampled part and its granularity is acceptable to the submitter. A consistent enclosing system does not conflict with a more specific structure. Incompatible values, a cell, an unresolved URL or missing label go to the submitter. / anatomicalStructure: Only use the actual sampled non-cell anatomical source. Take existing AnatomicalStructure.name, AnatomicalSystem.name or DefinedTerm.name as appropriate to the property. A URI needs an already documented label. Prefer the verified anatomicalStructure. Fall back to anatomicalSystem if there is no usable structure, the system is confirmed as the actual sampled part and its granularity is acceptable to the submitter. A consistent enclosing system does not conflict with a more specific structure. Incompatible values, a cell, an unresolved URL or missing label go to the submitter. |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: Only transfer the life-stage label if it pertains to the source organism at collection, by default when creation and collection coincide or are confirmed to coincide for the value. Use existing text or DefinedTerm.name. An unlabeled URI, missing component or disputed value goes to the submitter. Full-match a named biological stage in the pinned 23-value choice list. A QuantitativeValue age alone, unsupported stage, unknown timing or a conflicting label goes to the submitter. Do not generate absence tokens. |
| project name | mandatory | **conditional** | project (narrowMatch, conditional), studyTitle (relatedMatch, conditional) | project: For each ResearchProject, emit project.name only when the record or submitter identifies that project as the one that organized sequencing of this sample. Preserve multiple verified names. Do not use a project with an unconfirmed role or no name. For the same project prefer its verified project.name. Consider a studyTitle alias only when no usable name for that project is present. Contradictory claims go to the submitter. / studyTitle: Only when the submitter confirms the existing studyTitle is an accepted alternate label of the sequencing project for this sample and project.name for that project is missing or unusable, emit that label. A distinct study title or a contradiction with verified project evidence goes to the submitter. Deduplicate names. |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: Choose the collector for the specimen collection. Emit collector.name of the Person or Organization, or the already recorded group name if applicable. If multiple collectors need to be recorded, use one submitter-confirmed display string composed of their source names. Missing name or collector/event conflict goes to the submitter. |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: Use one confirmed collection event under protocol/conventions.md. In the absence of competing event evidence use the default collection event. Only confirmed eligible earlier values go to original_* fields. Ambiguous or conflicting event evidence goes to the submitter. Serialize Date or DateTime as ISO text at existing precision. For a documented interval validate both ordered ends. Check real dates and times and full-match the target DATE pattern, using UTC conversion of explicit offsets when lossless. Unrepresentable precision, invalid values and unresolved conflicts go to the submitter. |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: Use one confirmed collection event under protocol/conventions.md. In the absence of competing event evidence use the default collection event. Only confirmed eligible earlier values go to original_* fields. Ambiguous or conflicting event evidence goes to the submitter. Select locationOfOrigin if GeoCoordinates or locationOfOrigin.geo if Place with GeoCoordinates. Use one verified point for this event. A line or area supplies no point. Missing component, multiple differing points or unknown datum goes to the submitter. Extract latitude, require finite WGS84 decimal degrees in [-90,90], and full-match the pinned field regex at the supplied precision. Unrepresentable values go to the submitter. |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: Use one confirmed collection event under protocol/conventions.md. In the absence of competing event evidence use the default collection event. Only confirmed eligible earlier values go to original_* fields. Ambiguous or conflicting event evidence goes to the submitter. Select locationOfOrigin if GeoCoordinates or locationOfOrigin.geo if Place with GeoCoordinates. Use one verified point for this event. A line or area supplies no point. Missing component, multiple differing points or unknown datum goes to the submitter. Extract longitude, require finite WGS84 decimal degrees in [-180,180], and full-match the pinned field regex at the supplied precision. Unrepresentable values go to the submitter. |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: Use one confirmed collection event under protocol/conventions.md. In the absence of competing event evidence use the default collection event. Only confirmed eligible earlier values go to original_* fields. Ambiguous or conflicting event evidence goes to the submitter. Take Place.address.addressRegion and addressLocality from a typed PostalAddress, or an already recorded pair in Place.name or Text whose region and locality roles are confirmed. Join as region, locality. A partial place, unlabeled text component, coordinates alone or a conflict goes to the submitter. |
| habitat | mandatory | **conditional** | environmentalSystem (exactMatch, conditional) | environmentalSystem: Use a habitat description of the collection environment. Use existing text or DefinedTerm.name. An unlabeled URI, missing component or disputed value goes to the submitter. Prefer a supplied EnvO label or documented equivalent label. Ensure the value describes the sample material habitat and route a divergent event or context to the submitter. |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: Use the sex of the organism from which this sample was obtained. Use existing text or DefinedTerm.name. An unlabeled URI, missing component or disputed value goes to the submitter. |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: Use one confirmed collection event under protocol/conventions.md. In the absence of competing event evidence use the default collection event. Only confirmed eligible earlier values go to original_* fields. Ambiguous or conflicting event evidence goes to the submitter. Select a documented country or sea component. Use Place.address.addressCountry as Text or Country.name, or GeoCoordinates.addressCountry or Place.geo.addressCountry (GeoCoordinates or GeoShape), or approved structured country/sea information already carried in locationOfOrigin text/Place.name. A Place that denotes a sea may supply its verified name. Confirm the component and exact-match it against the named geographic entries of the pinned ENA choice list. If no exact entry or conflicting candidates, ask the submitter for the applicable list name. Never infer a name from a code or coordinates. |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional) | collector: Use the same collection and collector as collected_by. For Person choose the confirmed institution from collector.affiliation (Organization). For Organization use the collector itself only if confirmed as the collecting institution. Read the selected Organization.name and Organization.address. Format Institute Name, Institute Address using the supplied address text or postal address components. Missing or divergent affiliation, name, or address goes to the submitter. |
| specimen_voucher | recommended | **conditional** | isRelatedTo (narrowMatch, conditional) | isRelatedTo: Only when the record or submitter confirms an explicitly linked source record for the physical specimen that remains after the sequence was obtained, with no more specific source property carrying the claim. Read the existing curated-collection identifier from that related record’s identifier (Text or PropertyValue.value with catalog identifier kind confirmed). Require its verified institution code, collection code when supplied, and specimen or material ID. Preserve an institution:collection:id or institution:id as supported by the known collection. Deduplicate. A current-sample identifier, self-link, missing proof of catalog codes, or ambiguous related objects go to the submitter. |

### Source properties without a target in `ena:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (25): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, hasPart, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 28, external 1

## Worked example

See `worked_example.md` (next to this report).


## All target fields

| Checklist field | Requirement | Status | Source or missing evidence |
|---|---|---|---|
| `latitude_start` | optional | conditional | locationOfOrigin (narrowMatch) |
| `longitude_start` | optional | conditional | locationOfOrigin (narrowMatch) |
| `latitude_end` | optional | conditional | locationOfOrigin (narrowMatch) |
| `longitude_end` | optional | conditional | locationOfOrigin (narrowMatch) |
| `organism_part` | mandatory | conditional | anatomicalSystem (broadMatch), anatomicalStructure (broadMatch) |
| `lifestage` | mandatory | conditional | developmentalStage (closeMatch) |
| `relationship` | optional | conditional | isRelatedTo (narrowMatch) |
| `sample_symbiont_of` | optional | conditional | isRelatedTo (narrowMatch) |
| `symbiont` | optional | conditional | isRelatedTo (narrowMatch) |
| `sample_collection_method` | optional | conditional | collectionMethod (narrowMatch) |
| `sample_coordinator_affiliation` | optional | conditional | maintainer (narrowMatch), contributor (narrowMatch) |
| `sample_same_as` | optional | conditional | sameAs (narrowMatch) |
| `sample_derived_from` | optional | conditional | isRelatedTo (narrowMatch), isPartOf (narrowMatch) |
| `project_name` | mandatory | conditional | project (narrowMatch), studyTitle (relatedMatch) |
| `barcoding_center` | optional | conditional | contributor (narrowMatch) |
| `tolid` | optional | conditional | alternateIdentifier (narrowMatch), identifier (narrowMatch) |
| `collected_by` | mandatory | conditional | collector (exactMatch) |
| `collection_date` | mandatory | conditional | dateCollected (exactMatch) |
| `geographic_location_latitude` | recommended | conditional | locationOfOrigin (narrowMatch) |
| `geographic_location_longitude` | recommended | conditional | locationOfOrigin (narrowMatch) |
| `geographic_location_region_and_locality` | mandatory | conditional | locationOfOrigin (narrowMatch) |
| `identified_by` | optional | conditional | contributor (narrowMatch) |
| `elevation` | optional | conditional | locationOfOrigin (narrowMatch) |
| `habitat` | mandatory | conditional | environmentalSystem (exactMatch) |
| `identifier_affiliation` | optional | conditional | contributor (narrowMatch) |
| `original_collection_date` | optional | conditional | dateCollected (narrowMatch) |
| `original_geographic_location` | optional | conditional | locationOfOrigin (narrowMatch) |
| `original_geographic_location_latitude` | optional | conditional | locationOfOrigin (narrowMatch) |
| `original_geographic_location_longitude` | optional | conditional | locationOfOrigin (narrowMatch) |
| `sample_coordinator` | optional | conditional | maintainer (narrowMatch), contributor (narrowMatch) |
| `sex` | mandatory | conditional | sex (exactMatch) |
| `geographic_location_country_andor_sea` | mandatory | conditional | locationOfOrigin (narrowMatch) |
| `collecting_institution` | mandatory | conditional | collector (narrowMatch) |
| `gal` | optional | conditional | contributor (narrowMatch) |
| `specimen_id` | optional | conditional | alternateIdentifier (narrowMatch), identifier (narrowMatch) |
| `gal_sample_id` | optional | conditional | alternateIdentifier (narrowMatch), identifier (narrowMatch) |
| `proxy_voucher` | optional | conditional | isRelatedTo (narrowMatch) |
| `proxy_biomaterial` | optional | conditional | isRelatedTo (narrowMatch) |
| `bio_material` | optional | conditional | isRelatedTo (narrowMatch) |
| `specimen_voucher` | recommended | conditional | isRelatedTo (narrowMatch) |
| `culture_or_strain_id` | optional | conditional | isRelatedTo (narrowMatch) |
| `depth` | optional | external | Submitter supplies measured vertical distance below the local surface and an accepted unit or documented interval. locationOfOrigin gives geographic origin and possibly elevation above datum. A generic additionalProperty and sampleQuantity do not establish this measurement. |

## Reasons for source exclusions

| BioSchemas property | Reason |
|---|---|
| scientificName | Scientific taxonomy belongs in ENA SAMPLE/SAMPLE_NAME/SCIENTIFIC_NAME and TAXON_ID in the sample object. No ERC000053 attribute records scientific name. identified_by expects the expert. |
| associatedPhenotype | Phenotype characteristics of the source do not specify the checklist sex or organism part. No phenotype field exists. |
| cellType | Cell taxonomy or lineage is outside organism part, which explicitly excludes cells. |
| associatedDisease | The checklist has no field for a disease associated with a BioChemEntity. |
| biologicalRole | The role of a molecular entity is distinct from documented specimen relationships, symbiosis and participant roles. |
| isInvolvedInBiologicalProcess | A process in which a BioChemEntity participates does not describe sample collection or derivation in this checklist. |
| isLocatedInSubcellularLocation | A molecular entity’s subcellular location cannot stand for the collected anatomical part or geographic origin. |
| taxonomicRange | An associated BioChemEntity taxonomic grouping need not be the sample taxon. Taxonomy belongs to the out-of-scope ENA SAMPLE_NAME object. |
| additionalProperty | A generic PropertyValue does not establish a checklist attribute by definition. Project or provider transport keys alone do not supply scope, units, role or provenance. |
| keywords | General topics do not establish specimen provenance, habitat or another checklist attribute. |
| datePublished | The sample record release event is distinct from collection. |
| dateModified | A sample record update is distinct from collection. |
| dateCreated | Creation or addition to a data feed does not establish actual sample collection. |
| dateProcessed | Processing time is a different event from sample collection. |
| submitter | Registration of the record does not establish any collection activity. Collector names the collection role and has precedence. |
| contactPoint | A contact for information or support is not evidence of coordination, identification, or sample collection. Use the role-specific selection from an eligible contributor or maintainer when confirmed. |
| instrument | Collection or processing equipment is not the collection method or barcoding institution. |
| locationCreated | Processing or creation location is defined as distinct from origin and does not establish the collection site. |
| itemLocation | Current storage location cannot supply ordinary or earlier collection geography. |
| sampleQuantity | A quantity or size of the sample is unrelated to depth below a local surface. |
| sampleState | Composition, present condition and passage number do not establish life stage or other checklist fields. |
| sampleType | The type of sample is distinct from anatomical origin, explicitly identified by anatomicalStructure or anatomicalSystem. |
| sampleStorageTemperature | Storage temperature is outside the checklist. |
| sampleProcess | Processing and preparation techniques are distinct from the acquisition method. |
| experimentalPurpose | A description of planned or executed procedures is not a project name or a confirmed collecting or barcoding role. |
| funding | Funding information does not identify the project or the participating laboratory in its actual role. |
| conditionsOfAccess | Sample access terms are outside the checklist. |
| ethics | Associated ethics statements are outside the checklist. |
| studyID | A study identifier does not supply the name of the confirmed sequencing project. |
| sampleAvailability | Reuse availability is outside the checklist. |
| hasPart | Points toward a subsample or part. It cannot supply the source parent of this sample and establishes no other checklist relationship on its own. |
| citation | A sample publication citation is distinct from a citation identified as the actual collection method. |
| isControl | A control indicator is distinct from a documented role in a symbiotic system and does not auto-generate missing values. |
| additionalType | Further type of the item does not specify the material provenance or collection event. |
| description | Generic item description does not identify a checklist field. ENA SAMPLE/DESCRIPTION is outside scope. |
| disambiguatingDescription | A generic disambiguation is not a sample relation or provenance field. ENA SAMPLE/DESCRIPTION is outside scope. |
| image | A picture of an item is not an identifier of the specimen in a curated collection. |
| mainEntityOfPage | A page about this sample is not a registered equivalent sample or a parent/host resource. |
| name | The name of this sample may inform ENA SAMPLE/TITLE outside scope. It cannot identify a sequencing project, agent or related specimen. |
| potentialAction | A possible action involving the sample is distinct from a documented collection activity. |
| subjectOf | A work or event about the sample does not establish an eligible specimen relationship or collection event. |
| url | A URL for this item is distinct from a typed accession or a separately registered equivalent sample reference. |
