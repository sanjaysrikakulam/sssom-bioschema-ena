# Coverage report

## BioSchemas BioSample 0.2-DRAFT to ENA sample checklist ERC000056

File: `bioschemas-biosample_to_ena-erc000056.sssom.tsv` (next to its set config) · version 0.1.0 · 312 rows

Positive rows per predicate: `skos:closeMatch` 4, `skos:exactMatch` 6, `skos:narrowMatch` 18, `skos:relatedMatch` 1

No-match rows: 37 unmapped source properties, 246 target fields without a source.

Target status counts: conditional 25, direct 1, external 238, gap 8, lookup 1

### Mandatory and recommended target fields

| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| collection date | mandatory | **conditional** | dateCollected (exactMatch, conditional) | dateCollected: dateCollected (Date or DateTime) -> ISO 8601 date or date-time text ; condition: the value is a real collection date, not one of the target's 'missing'/'not collected' strings |
| geographic location (country and/or sea) | mandatory | **lookup** | locationOfOrigin (narrowMatch, lookup) | locationOfOrigin: locationOfOrigin (schema:Place).address.addressCountry (PostalAddress) or Place.addressCountry -> the INSDC country or sea name ; only when a country value is present; conversion to the INSDC country list label |

### Source properties without a target in `ena:ERC000056`

- **BioSample** (3): scientificName, anatomicalSystem, cellType
- **BioChemEntity** (4): biologicalRole, isInvolvedInBiologicalProcess, isLocatedInSubcellularLocation, taxonomicRange
- **Sample** (21): additionalProperty, keywords, datePublished, dateModified, dateCreated, submitter, maintainer, collector, contributor, contactPoint, locationCreated, sampleState, funding, conditionsOfAccess, ethics, studyID, sampleAvailability, isRelatedTo, hasPart, isPartOf, isControl
- **Thing** (9): additionalType, description, disambiguatingDescription, image, mainEntityOfPage, potentialAction, sameAs, subjectOf, url

Optional fields (271): conditional 24, direct 1, external 238, gap 8

## Worked example

See `worked_example.md` (next to this report).
