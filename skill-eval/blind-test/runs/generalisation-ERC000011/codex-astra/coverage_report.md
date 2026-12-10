# Coverage report

## BioSample 0.2-DRAFT to ENA ERC000011

File: `biosample_to_erc000011.sssom.tsv` (next to its set config) · version 0.1.0 · 87 rows

Positive rows per predicate: `skos:broadMatch` 3, `skos:exactMatch` 3, `skos:narrowMatch` 40

No-match rows: 40 unmapped source properties, 1 target field without a source.

Target status counts: conditional 29, external 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected → ISO collection date for the sampled specimen |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin → explicit country/sea text, Place.name for a country/sea, Place.containedInPlace.name for a confirmed country/sea, or addressCountry on GeoCoordinates, Place.geo or Place.address (Country.name or text) → listed name |

### Source properties without a target in `ena:ERC000011`

- **BioSample** (1): anatomicalSystem
- **BioChemEntity** (4): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation
- **Sample** (24): additionalProperty, alternateIdentifier, keywords, datePublished, dateModified, dateCreated, dateProcessed, collectionMethod, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleStorageTemperature, experimentalPurpose, funding, project, conditionsOfAccess, ethics, studyTitle, studyID, sampleAvailability, citation, isControl
- **Thing** (11): additionalType, description, disambiguatingDescription, identifier, image, mainEntityOfPage, name, potentialAction, sameAs, subjectOf, url

Optional fields (28): conditional 27, external 1

## Worked example

See `worked_example.md` (next to this report).
