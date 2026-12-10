# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000056 (GSC MIxS Food and Production)

File: `bioschemas-biosample-0.2-draft_to_ena-erc000056.sssom.tsv` (next to its set config) · version 0.1.0 · 311 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:exactMatch` 8, `skos:narrowMatch` 31, `skos:relatedMatch` 2

No-match rows: 36 unmapped source properties, 233 target fields without a source.

Target status counts: conditional 33, direct 4, external 232, gap 1, lookup 3

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| collection date | mandatory | **direct** | dateCollected (exactMatch, direct) | dateCollected: Sample.dateCollected (Date\|DateTime) → ISO 8601 text, truncated as the source allows |
| geographic location (country and/or sea) | mandatory | **lookup** | locationOfOrigin (narrowMatch, lookup) | locationOfOrigin: Sample.locationOfOrigin → Place.address → PostalAddress.addressCountry (or GeoCoordinates.addressCountry, or Place.containedInPlace chain ending in a Country) → country name in the INSDC country list ; the Text branch only when it already is an INSDC country name ; ISO 3166-1 alpha-2 codes need a code-to-name table |

### Source properties without a target in `enachecklist:ERC000056`

- **BioSample** (2): anatomicalSystem, cellType
- **BioChemEntity** (4): biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (21): additionalProperty, keywords, datePublished, dateModified, dateCreated, dateProcessed, submitter, maintainer, collector, contributor, contactPoint, locationCreated, sampleState, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, hasPart, isPartOf, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, potentialAction, sameAs, subjectOf, url

Optional fields (271): conditional 33, direct 3, external 232, gap 1, lookup 2

## Worked example

See `worked_example.md` (next to this report).
