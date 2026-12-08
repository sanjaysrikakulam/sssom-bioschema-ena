# Coverage report

## BioSchemas BioSample (0.2-DRAFT, 10 selected properties) to ENA default sample checklist (ERC000011)

File: `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000011.sssom.tsv` · version 1.1.0 · 33 rows

Positive rows per predicate: `skos:broadMatch` 1, `skos:closeMatch` 3, `skos:narrowMatch` 2, `skos:relatedMatch` 3

No-match rows: 3 unmapped source properties, 21 target fields without a source.

Target status counts: conditional 8, direct 1, external 21

### Mandatory and recommended target fields

| Field (ENA tag) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |
|---|---|---|---|---|
| collection date | mandatory | **conditional** | dateCollected (narrowMatch, conditional) | dateCollected: Only when dateCollected is the collection of the submitted material (not an earlier wild-origin collection of an ex-situ specimen) ; Date -> copy (YYYY, YYYY-MM or YYYY-MM-DD) ; DateTime -> convert to UTC and write YYYY-MM-DDThh:mm[:ss]Z (the ENA regex accepts only Z or +-hh offsets, not +hh:mm) ; validate against the ERC000011 collection date regex ; absent or ex-situ -> no value; submitter supplies a date or an INSDC missing-value term (e.g. 'not collected', 'missing') |
| geographic location (country and/or sea) | mandatory | **conditional** | locationOfOrigin (relatedMatch, conditional) | locationOfOrigin: Only when locationOfOrigin is where the submitted material was collected ; Place.address.addressCountry (Country.name or ISO 3166 code) -> INSDC country list name (validate against the 294 allowed values) ; GeoCoordinates.addressCountry -> same ; Text or Place without country -> reverse geocoding/manual review, else no value; submitter supplies country or a missing-value term |

### Source properties without an ERC000011 target

- **BioSample** (1): scientificName
- **Thing** (2): identifier, name

Optional fields (28): conditional 6, direct 1, external 21

## Worked example

See `mapping/worked_example.md`.
