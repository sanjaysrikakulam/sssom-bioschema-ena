# Coverage report

## BioSchemas BioSample (0.2-DRAFT) to ENA default sample checklist (ERC000011)

File: `bioschemas-biosample-0.2-draft_to_ena-erc000011.sssom.tsv` (next to its set config) · version 0.1.0 · 87 rows

Positive rows per predicate: `skos:broadMatch` 3, `skos:exactMatch` 4, `skos:narrowMatch` 36

No-match rows: 41 unmapped source properties, 3 target fields without a source.

Target status counts: conditional 26, external 3, lookup 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional), dateCreated (narrowMatch, conditional) | dateCollected: dateCollected (Date \| DateTime) → ISO 8601 text ; precedence: dateCollected first; dateCreated only when dateCollected is absent (convention C7) / dateCreated: dateCreated (Date \| DateTime) → ISO 8601 text ; only when dateCollected is absent and the submitter confirms the sample was created by its collection (convention C7) |
| geographic location (country and/or sea) | mandatory | **lookup** | locationOfOrigin (narrowMatch, lookup) | locationOfOrigin: locationOfOrigin → country: Place.address.addressCountry, GeoCoordinates.addressCountry, or a Place.containedInPlace that is a Country → its name; an ISO 3166-1 code → the INSDC country name through a code table ; a sea name only from a Place the submitter confirms as a sea |

### Source properties without a target in `enachecklist:ERC000011`

- **BioChemEntity** (4): associatedDisease, biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation
- **Sample** (27): additionalProperty, keywords, datePublished, dateModified, dateProcessed, submitter, maintainer, contactPoint, collectionMethod, instrument, locationCreated, itemLocation, sampleQuantity, sampleState, sampleStorageTemperature, sampleProcess, experimentalPurpose, funding, project, conditionsOfAccess, ethics, studyTitle, studyID, sampleAvailability, hasPart, citation, isControl
- **Thing** (10): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, name, potentialAction, sameAs, subjectOf, url

Optional fields (28): conditional 25, external 3

## Worked example

See `worked_example.md` (next to this report).
