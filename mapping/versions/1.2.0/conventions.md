# Conventions the crosswalk relies on (protocol 1.2)

These conventions belong to this crosswalk. They are not BioSchemas or ENA rules. A converter applies a row only
when the record follows the convention, or when the submitter confirms the fact the convention would carry.

## P5 Collection events

- **Submission collection event**: the event in which the material submitted for sequencing was collected with the
  intention of sequencing (ENA's "collection date" definition). The ordinary collection fields come from
  `dateCollected`, `locationOfOrigin` and `environmentalSystem` only when the record or the submitter states that the
  value describes this event. Those fields are collection date, geographic location (latitude, longitude, region
  and locality, country and/or sea), elevation and habitat.
- **Documented earlier origin**: for a specimen held ex situ (zoo, botanic garden, culture collection etc.), an
  earlier collection or origin that is distinct from the submission event. It need not be wild. It fills the
  `original_*` fields.
- **Dates**: keep the given precision (YYYY, YYYY-MM, YYYY-MM-DD, date-time) or a `start/end` interval. Values
  must be real calendar dates (reject 2026-02-31) and must match the target field's regex. The pinned regexes accept
  `Z` or an hour-only offset (`+01`), so convert `±hh:mm` offsets to UTC with `Z`. They reject fractional seconds,
  so truncate them. Failures go to review.

## P6 Identifier evidence: `propertyID` contract

`identifier` and `alternateIdentifier` identify the record's own resource. A typed identifier row applies only to a
`PropertyValue` whose `propertyID` equals the value below (case-insensitive). The issuer must be stated in the
`PropertyValue` (`name`, `description`) or in the record, or confirmed by the submitter. Untyped values are never
routed.

| Target field | `propertyID` | Referent and extra evidence | Multiplicity rule |
|---|---|---|---|
| tolid | `ToLID` | the specimen; the ToLID is issued by the Tree of Life ID service | single: identifier and alternateIdentifier with the same value → one value; different values → review |
| specimen_id | `specimen_id` | the recorded specimen; issuer = the project or collection that assigned it | single, as above |
| GAL_sample_id | `GAL_sample_id` | the sample as named by its genome acquisition lab (the lab in GAL) | single, as above |
| specimen_voucher | `specimen_voucher` | a **distinct** physical specimen kept after sequencing; the record or submitter must confirm that this sample was taken from it and name the holding institution | multiple: each distinct value once, order kept; format `institution_code:[collection_code:]id` (collection code optional) |
| bio_material | `bio_material` | a **distinct** biological material (stock centre, culture collection); link confirmed as for vouchers | multiple, as for vouchers |
| sample alias (core set) | `alias` | the submitter's own local name for the sample, unique within the Webin account; explicit designation (this propertyID, or submitter confirmation) is required | single |

**sample same as**: only accessions of an already registered, equivalent INSDC/BioSamples sample. The record's own
accession or URL is never used (no self-references). Values from `alternateIdentifier` and `sameAs` are pooled and
deduplicated. The value must match one accession family of the field's regex (ERS/DRS/SRS, SAMEA/SAMN/SAMD, EGAN).
Mixed families can't form one valid value and go to review.

## P7 Combination of rows (`combination` extension slot)

- `alone`: the only row that feeds its target.
- `alternative`: several rows feed the same target. The `value_transformation` gives the precedence (a lower row
  applies only when no higher row yields a verified value) or the pooling rule, and what happens when verified values
  conflict (the submitter decides).
- `joint`: the row's value is valid only together with the rows named in its `value_transformation`, which may be
  for another target. Example: latitude and longitude come from one `GeoCoordinates`, or neither is used.

Precedence lists in 1.2.0:
- project name: `project` > `studyID` > `studyTitle`.
- organism part: `anatomicalStructure` > `anatomicalSystem` > `sampleType`.
- sample alias: `identifier` > `alternateIdentifier`.
- TAXON_ID: `scientificName` > `taxonomicRange`.
- DESCRIPTION: `description` > `disambiguatingDescription`.

Pooled: sample same as (`alternateIdentifier`, `sameAs`); relationship (`isRelatedTo`, `hasPart`, `isPartOf`), where
verified relations are written as one text, one clause per related specimen, separated by `; `.

## `additionalProperty` carrier (from protocol 1.1)

A `PropertyValue` whose `name` is exactly an ERC000053 attribute tag may carry that attribute's value (the EBI
BioSamples convention). This is opt-in transport, not a mapping, so the fields it can carry stay `external` in the
coverage report.

## P8 Provenance

Rows are drafted by an AI agent and reviewed by AI reviewers, so they carry `semapv:UnspecifiedMatching` with an
empty author_id and reviewer_id. `build_sssom.py --promote` (→ `semapv:ManualMappingCuration`) is allowed only after a
human curator has checked every row and corrected it where needed. That curator is author_id; a second person who
reviewed the set is reviewer_id. Reviewing alone is not curation.
