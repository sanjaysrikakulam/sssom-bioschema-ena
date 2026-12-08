# Conventions the crosswalk relies on (protocol 1.3)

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
  `Z` or an hour-only offset (`+01`), so convert `±hh:mm` offsets (either sign) to UTC with `Z`. They reject
  fractional seconds, so truncate them. Times must be valid, and an interval's start must not be after its end (the
  regexes accept `2026-03-01/2025-03-01`). Failures go to review.
- **original collection date** is the documented date on which the original specimen was itself collected, not
  just any earlier date.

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
| sample alias (core set) | `alias` | the submitter's own local name for the sample, unique within the Webin account; explicit designation (this propertyID, or submitter confirmation) is required | single |

**specimen_voucher and bio_material are not routed from `identifier` or `alternateIdentifier`** (protocol 1.3).
Those properties identify the sample itself, while a voucher or a source material is a different physical
object. The fields are `external`: the submitter supplies them, or the record carries them through the opt-in
`additionalProperty` convention below (PropertyValue `name` = `specimen_voucher` or `bio_material`). Format
`institution_code:[collection_code:]id` (collection code optional); both fields are multiple, so each distinct value
is given once.

**sample same as**: only accessions of an already registered, equivalent INSDC/BioSamples sample. The record's own
accession or URL is never used (no self-references). Values from `alternateIdentifier` and `sameAs` are pooled and
deduplicated. The value must match one accession family of the field's regex (ERS/DRS/SRS, SAMEA/SAMN/SAMD, EGAN).
Mixed families can't form one valid value and go to review.

## P7 Combination of rows (`combination` extension slot)

- `alone`: the only row that feeds its target.
- `alternative`: several rows feed the same target. The `value_transformation` gives the precedence or the
  pooling rule. Precedence: a lower row applies only when every higher row is absent or unusable. A higher row
  with conflicting verified evidence blocks the fallback, and the conflict goes to the submitter. Pooling:
  identical values are written once, and incompatible verified values go to the submitter.
- `joint`: the row's value is valid only together with the rows named in its `value_transformation`, which may be
  for another target. Example: latitude and longitude come from one `GeoCoordinates`, or neither is used.

Precedence lists in 1.2.0:
- project name: `project` > `studyID` > `studyTitle`.
- organism part: `anatomicalStructure` > `anatomicalSystem` > `sampleType`.
- sample alias: `identifier` > `alternateIdentifier`.
- TAXON_ID and COMMON_NAME: `scientificName` > `taxonomicRange`.
- DESCRIPTION: `description` > `disambiguatingDescription`.

Pooled: sample same as (`alternateIdentifier`, `sameAs`); relationship (`isRelatedTo`, `hasPart`, `isPartOf`), where
verified relations are written as one text, one clause per related specimen, separated by `; `; identical relations once, incompatible claims (e.g. both "parent of X" and "child of X") to the submitter.

## `additionalProperty` carrier (from protocol 1.1)

A `PropertyValue` whose `name` is exactly an ERC000053 attribute tag may carry that attribute's value (the EBI
BioSamples convention). This is opt-in transport, not a mapping, so the fields it can carry stay `external` in the
coverage report.

## P8 Provenance

Rows are drafted by an AI agent and reviewed by AI reviewers, so they carry `semapv:UnspecifiedMatching` with an
empty author_id and reviewer_id. `build_sssom.py --promote` (→ `semapv:ManualMappingCuration`) is allowed only after a
human curator has checked every row and corrected it where needed. That curator is author_id; a second person who
reviewed the set is reviewer_id. Reviewing alone is not curation.
