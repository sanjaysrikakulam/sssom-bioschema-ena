# Coverage report

## BioSchemas BioSample (0.2-DRAFT) to ENA sample checklist ERC000056 (GSC MIxS Food and Production)

File: `bioschemas-biosample-0.2_to_ena-erc000056.sssom.tsv` (next to its set config) · version 0.1.0 · 309 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:exactMatch` 7, `skos:narrowMatch` 41, `skos:relatedMatch` 2

No-match rows: 30 unmapped source properties, 228 target fields without a source.

Target status counts: conditional 34, direct 5, external 41, gap 187, lookup 6

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| collection date | mandatory | **direct** | dateCollected (exactMatch, direct), dateCreated (narrowMatch, conditional) | dateCollected: dateCollected (Date\|DateTime) → ISO 8601 text ; precedence 1 of 2 (the dateCreated row is used only when dateCollected is absent) / dateCreated: dateCreated (Date\|DateTime) → ISO 8601 text ; only when the record or the submitter confirms the date is the sample's collection (not the date it was added to a DataFeed, nor the creation of a derived sub-sample) ; precedence 2 of 2, only when dateCollected is absent |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin → the country component, first present of: Place.address (PostalAddress).addressCountry; Place.geo (GeoCoordinates).addressCountry; GeoCoordinates.addressCountry (when the value is GeoCoordinates); a Country reached through Place.containedInPlace ; Country → its name; ISO 3166 code → INSDC country name ; a Text-only locationOfOrigin is not parsed (the submitter supplies the country) |

### Source properties without a target in `enachecklist:ERC000056`

- **BioSample** (2): anatomicalSystem, cellType
- **BioChemEntity** (4): biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (16): additionalProperty, keywords, datePublished, dateModified, submitter, maintainer, collector, contactPoint, locationCreated, sampleState, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, isControl
- **Thing** (8): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, potentialAction, sameAs, url

Optional fields (271): conditional 33, direct 4, external 41, gap 187, lookup 6

## Worked example

See `worked_example.md` (next to this report).
