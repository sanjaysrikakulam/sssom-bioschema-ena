# Coverage report

## BioSample 0.2-DRAFT to ENA ERC000056

File: `biosample_to_ERC000056.sssom.tsv` (next to its set config) · version 0.1.0 · 317 rows

Positive rows per predicate: `skos:exactMatch` 4, `skos:narrowMatch` 71

No-match rows: 31 unmapped source properties, 211 target fields without a source.

Target status counts: conditional 61, direct 1, external 211

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected → ISO date or datetime |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (narrowMatch, conditional) | locationOfOrigin: locationOfOrigin → Place.address.addressCountry(.name), Place.geo.addressCountry(.name), GeoCoordinates.addressCountry(.name), or explicit country/sea name → checklist term |

### Source properties without a target in `ena:ERC000056`

- **BioSample** (1): cellType
- **BioChemEntity** (3): biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation
- **Sample** (18): additionalProperty, keywords, datePublished, dateModified, dateCreated, submitter, maintainer, collector, contributor, contactPoint, sampleState, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, hasPart, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, potentialAction, sameAs, subjectOf, url

Optional fields (271): conditional 59, direct 1, external 211

## Worked example

See `worked_example.md` (next to this report).
