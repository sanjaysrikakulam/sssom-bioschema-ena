# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA ERC000053 Tree of Life checklist

File: `biosample-0.2-draft_to_erc000053.sssom.tsv` (next to its set config) · version 0.1.0 · 93 rows

Positive rows per predicate: `skos:broadMatch` 3, `skos:closeMatch` 1, `skos:exactMatch` 3, `skos:narrowMatch` 43, `skos:relatedMatch` 1

No-match rows: 41 unmapped source properties, 1 target field without a source.

Target status counts: conditional 41, external 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| organism part | mandatory | **conditional** | anatomicalSystem (broadMatch, conditional), anatomicalStructure (broadMatch, conditional) | anatomicalSystem: anatomicalSystem → AnatomicalSystem.name or DefinedTerm.name ; only if the named system itself was the sampled anatomical part ; prefer anatomicalStructure for the same part, then anatomicalSystem / anatomicalStructure: anatomicalStructure → AnatomicalStructure.name or DefinedTerm.name ; non-cell part actually sampled ; prefer anatomicalStructure for the same part, then anatomicalSystem |
| lifestage | mandatory | **conditional** | developmentalStage (closeMatch, conditional) | developmentalStage: developmentalStage → stage text or DefinedTerm.name ; when it describes the source organism at collection |
| project name | mandatory | **conditional** | project (narrowMatch, conditional), studyTitle (narrowMatch, conditional) | project: project → ResearchProject.name ; only if this project organized sequencing of the sample ; prefer project, then studyTitle / studyTitle: studyTitle → project name text ; only when the named study is itself the sequencing-organizing project and the title is its name ; prefer project, then studyTitle |
| collected_by | mandatory | **conditional** | collector (exactMatch, conditional) | collector: collector → Person.name or Organization.name ; for the collector of the checklist specimen |
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected → ISO text ; for the checklist sampling event, including a single collection with no evidence of a separate earlier event |
| geographic location (latitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin as GeoCoordinates or as Place.geo(GeoCoordinates).latitude → WGS84 decimal degrees ; for the checklist sampling event, including one collection with no separate earlier event |
| geographic location (longitude) | recommended | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin as GeoCoordinates or as Place.geo(GeoCoordinates).longitude → WGS84 decimal degrees ; for the checklist sampling event, including one collection with no separate earlier event |
| geographic location (region and locality) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin(Place).address(PostalAddress).addressRegion and addressLocality → region then locality ; for the checklist sampling event, including one collection with no separate earlier event |
| habitat | mandatory | **conditional** | environmentalSystem (broadMatch, conditional) | environmentalSystem: environmentalSystem → Text description or DefinedTerm.name ; when describing the location of the sample material for the checklist collection |
| sex | mandatory | **conditional** | sex (exactMatch, conditional) | sex: sex → Text or DefinedTerm.name as sex label ; for the organism from which the sample was obtained |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin(Place).address(PostalAddress).addressCountry or GeoCoordinates.addressCountry, or an explicitly named sea in the origin place/text → checklist country or sea name ; for the checklist sampling event, including one collection with no separate earlier event |
| collecting institution | mandatory | **conditional** | collector (narrowMatch, conditional, joint) | collector: collector(Person).affiliation → Organization.name and address ; the collecting person belonged to this institution for that event ; joint with collector → collected_by for the same person per protocol/conventions.md |
| specimen_voucher | recommended | **conditional** | isRelatedTo (narrowMatch, conditional) | isRelatedTo: isRelatedTo → documented linked item identifier ; linked physical specimen is confirmed as the preserved voucher remaining after sequencing and no more specific source property carries the claim |

### Source properties without a target in `enaXml:ERC000053`

- **BioSample** (3): scientificName, associatedPhenotype, cellType
- **BioChemEntity** (5): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (24): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, contactPoint, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, citation, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, subjectOf, url

Optional fields (29): conditional 28, external 1

## Optional target fields

| Field (target label) | Status | Source properties (predicate) or external origin |
|---|---|---|
| Latitude Start | **conditional** | locationOfOrigin (narrowMatch, conditional) |
| Longitude Start | **conditional** | locationOfOrigin (narrowMatch, conditional) |
| Latitude End | **conditional** | locationOfOrigin (narrowMatch, conditional) |
| Longitude End | **conditional** | locationOfOrigin (narrowMatch, conditional) |
| relationship | **conditional** | isRelatedTo (narrowMatch, conditional) / hasPart (narrowMatch, conditional) / isPartOf (narrowMatch, conditional) |
| sample symbiont of | **conditional** | isRelatedTo (narrowMatch, conditional) |
| symbiont | **conditional** | isRelatedTo (relatedMatch, conditional) |
| sample collection method | **conditional** | collectionMethod (narrowMatch, conditional) |
| sample coordinator affiliation | **conditional** | maintainer (narrowMatch, conditional) / contributor (narrowMatch, conditional) |
| sample same as | **conditional** | isRelatedTo (narrowMatch, conditional) / sameAs (narrowMatch, lookup) |
| sample derived from | **conditional** | isRelatedTo (narrowMatch, conditional) |
| barcoding center | **conditional** | contributor (narrowMatch, conditional) |
| tolid | **conditional** | alternateIdentifier (narrowMatch, conditional) / identifier (narrowMatch, conditional) |
| identified_by | **conditional** | contributor (narrowMatch, conditional) |
| elevation | **conditional** | locationOfOrigin (narrowMatch, conditional) |
| identifier_affiliation | **conditional** | contributor (narrowMatch, conditional) |
| original collection date | **conditional** | dateCollected (narrowMatch, conditional) |
| original geographic location | **conditional** | locationOfOrigin (narrowMatch, conditional) |
| original geographic location (latitude) | **conditional** | locationOfOrigin (narrowMatch, conditional) |
| original geographic location (longitude) | **conditional** | locationOfOrigin (narrowMatch, conditional) |
| sample coordinator | **conditional** | maintainer (narrowMatch, conditional) / contributor (narrowMatch, conditional) |
| GAL | **conditional** | contributor (narrowMatch, conditional) |
| specimen_id | **conditional** | alternateIdentifier (narrowMatch, conditional) / identifier (narrowMatch, conditional) |
| GAL_sample_id | **conditional** | alternateIdentifier (narrowMatch, conditional) / identifier (narrowMatch, conditional) |
| proxy voucher | **conditional** | isRelatedTo (narrowMatch, conditional) |
| proxy biomaterial | **conditional** | isRelatedTo (narrowMatch, conditional) |
| bio_material | **conditional** | isRelatedTo (narrowMatch, conditional) |
| culture_or_strain_id | **conditional** | isRelatedTo (narrowMatch, conditional) |
| depth | **external** | Supply the sampling depth from the site measurement or field log. sampleQuantity measures sample size and locationOfOrigin elevation uses a different vertical datum. additionalProperty has no declared depth semantics. |

## Worked example

[Worked example](worked_example.md)
