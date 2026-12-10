# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000011

File: `biosample-0.2-draft_to_ena-erc000011.sssom.tsv` (next to its set config) · version 0.1.0 · 80 rows

Positive rows per predicate: `skos:broadMatch` 3, `skos:exactMatch` 4, `skos:narrowMatch` 14

No-match rows: 47 unmapped source properties, 12 target fields without a source.

Target status counts: conditional 18, external 12

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected (Date \| DateTime) → ISO 8601 text, right-truncated as the checklist allows |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin → Place.address.addressCountry or GeoCoordinates.addressCountry (Country.name or Text) written as the INSDC country name ; mandatory target; if no country is present the submitter supplies it |

### Source properties without a target in `ena:ERC000011`

- **BioSample** (2): scientificName, associatedPhenotype
- **BioChemEntity** (4): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation
- **Sample** (30): additionalProperty, alternateIdentifier, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, contactPoint, collectionMethod, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleType, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, project, conditionsOfAccess, ethics, studyTitle, studyID, sampleAvailability, hasPart, citation, isControl
- **Thing** (11): additionalType, description, disambiguatingDescription, identifier, image, mainEntityOfPage, name, potentialAction, sameAs, subjectOf, url

Optional fields (28): conditional 16, external 12

## Worked example

See `worked_example.md` (next to this report).
