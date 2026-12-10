# Conventions the crosswalk relies on (protocol 1.8.1)

## Scope: keys, not values (protocol 1.8.0, owner decision B, 2026-12-10)

- The crosswalk maps keys (fields), not values. A row says which BioSchemas property feeds which ENA field, with
  which predicate and score.
- A positive row's `value_transformation` gives the source path, the conversion in a few words, at most one
  condition that selects the target key, and a pointer to the converter notes.
- This file keeps what decides keys and predicates: P5's event cases as far as they pick ordinary or `original_*`
  fields, the P6 `propertyID` contract, P7's combination kinds and precedence lists, P9, P10, P11's line rule, P12.
- Value handling (several values and their conflicts, merging links, clause wording and order, rounding, offsets,
  unit parsing, pooled order) moved to the converter notes (`docs/converter-notes.md`). That page is outside the mapping's
  scope and not reviewed. Each place below where a rule moved has a one-line pointer.

These conventions belong to this crosswalk. They are not BioSchemas or ENA rules. A converter applies a row only
when the record follows the convention, or when the submitter confirms the fact the convention would carry.

## P5 Collection events

- **Submission collection event**: the event in which the sample (the material submitted) was collected. ENA's
  "collection date" adds "with the intention of sequencing". That clause states a purpose. It does not change
  which event is meant, so it is not checked (protocol 1.4, user decision; learnings L17). The ordinary collection
  fields are collection date, geographic location (latitude, longitude, region and locality, country and/or
  sea), elevation, habitat, and (from protocol 1.6.0) Latitude/Longitude Start and End (P11).
- **`itemLocation` is the item's current location** (where it is kept now), not where it was collected. It never
  feeds a collection-site field (owner ruling, 2026-12-09; learnings L22).
- **Which key a value feeds** (protocol 1.4.1–1.7.4, reviews 04–13):
  - a value for the collection of this sample (identified by the record, or by default; the default and how several
    values are sorted are converter guidance, with open items) → the ordinary field (BioSchemas defines `dateCollected`, `locationOfOrigin` and `environmentalSystem` for the
    collection of the sample);
  - a value documented as an earlier collection of this same specimen or of the material it came from, with
    documented ex-situ provenance ("Earlier collection", below) → only the matching `original_*` field; ERC000053 has
    no original habitat, original elevation or original Start/End field, so such a value feeds none of those;
  - a value documented as another event that is not a collection of this specimen or its material (e.g. a survey of
    the site, the origin of a founder, parent or population) → no collection field (protocol 1.7.4, review 13).
- **"Earlier collection" gate**: both parts documented by the record or the submitter: (a) ex-situ provenance, i.e.
  the specimen is or was held in a zoo, botanic garden, culture collection or similar (ENA: "For use if the specimen
  is from a zoo, botanic garden, culture collection etc."); and (b) the value describes an earlier collection of this
  same specimen, or of the material it came from, distinct from the submission collection event (not the origin of
  a founder, parent or population).
- Moved to the converter notes (Events and several values): the six routing cases for several values (Identified, Default,
  Unclear, Other event, Earlier collection, Earlier not ex situ), review hand-offs and the negative examples.
- **Documented earlier origin**: for a specimen from an ex-situ holding (zoo, botanic garden, culture collection
  etc.), an earlier collection or origin that is distinct from the submission event. It need not be wild, and the
  specimen need not still be held there. All four original_* rows use one gate, the "Earlier collection" case above,
  with both parts required (protocol 1.6.2, review 09). The original location text needs a verified country (a sea
  name alone is not enough). A wild-caught specimen without ex-situ provenance feeds no `original_*` field.
- **Dates**: formats, offsets, intervals and calendar checks moved to the converter notes (Units and formats).
- **original collection date** is the documented date on which the original specimen was itself collected, not
  just any earlier date.
  A documented earlier date that is not that date (e.g. a date of arrival at the zoo) goes to neither field; it is
  submitter input.

## P6 Identifier evidence: `propertyID` contract

`identifier` and `alternateIdentifier` identify the record's own resource. A typed identifier row applies only to a
`PropertyValue` whose `propertyID` equals the value below (case-insensitive). The issuer must be stated in the
`PropertyValue` (`name`, `description`) or in the record, or confirmed by the submitter. Untyped values are never
routed to the typed identifier fields below, with one exception: a value the submitter designates for a target (e.g.
as the sample alias) may be used for that target, because the designation is the evidence (protocol 1.5.2). sample
same as is not a typed identifier field: it takes verified accessions recognised by their accession family (below).

| Target field | `propertyID` | Referent and extra evidence |
|---|---|---|
| tolid | `ToLID` | the specimen; the ToLID is issued by the Tree of Life ID service; read from `alternateIdentifier` only (protocol 1.8.1) |
| specimen_id | `specimen_id` | the recorded specimen; issuer = the project or collection that assigned it |
| GAL_sample_id | `GAL_sample_id` | the sample as named by its genome acquisition lab (the lab in GAL) |
| sample alias (core set) | `alias` | the submitter's own local name for the sample, unique within the Webin account; explicit designation (this propertyID, or submitter confirmation) is required |

Single values, conflicts between `identifier` and `alternateIdentifier`, and value checks moved to the converter notes
(Identifiers).

**Carrier of the ToLID** (protocol 1.8.1, owner decision 3b, 2026-12-10): `tolid` is read from `alternateIdentifier`
only, as in the human-curated sheet, which calls the ToLID "a stable alternate identifier assigned to a biological
specimen". A `ToLID` `PropertyValue` in `identifier` is not routed to `tolid` (set 1.7.1 removed `identifier → tolid`).
The other typed identifier fields keep both carriers.

**specimen_voucher and bio_material are not routed from the record's own `identifier` or `alternateIdentifier`**
(protocol 1.3). Those properties identify the sample itself, while a voucher or a source material is a different
physical object. From protocol 1.6.1 (owner decision 45A) the fields take the identifier of a confirmed linked item
(below); otherwise the submitter supplies them, or the record carries them through the opt-in `additionalProperty`
convention below (PropertyValue `name` = `specimen_voucher` or `bio_material`). Value format and multiplicity: converter notes
(Identifiers).

**Identifiers of a linked item** (protocol 1.6.0, P10 relation rows): `sample symbiont of`, `proxy voucher` and
`proxy biomaterial` take an identifier of the item `isRelatedTo` points to, never the record's own. `sample symbiont
of` takes the linked host sample's INSDC sample accession (an `identifier`/`alternateIdentifier` of the linked
Sample whose `propertyID` names an INSDC sample accession, or a value the record or the submitter states is that
accession). The proxy fields, bio_material and specimen_voucher from a linked item take a value that the record (a
`propertyID` naming a collection identifier) or the submitter verifies as the linked object's collection identifier.
Regex, registration, format and multiplicity checks moved to the converter notes (Identifiers).

Which labels count (protocol 1.7.2, review 11; a convention this project writes, compared case-insensitively):
- An INSDC sample accession: `propertyID` `INSDC sample accession`, `BioSamples accession`, `BioSample accession` or
  `ENA sample accession`. BioSamples accessions count because ENA's `sample symbiont of` regex accepts them
  (`SAM[END][AG]?\d+`) next to `[ESD]RS…` accessions (`sources/ENA_ERC000053.xml`).
- A collection identifier: `propertyID` `catalogNumber`, `collection identifier`, `specimen_voucher` or
  `bio_material`.
- A submitter confirmation that names the value as the linked item's identifier (e.g. "NHMUK:010618235 is the
  voucher specimen kept after sequencing") verifies that value, also when the record gives it as bare text.

**Linked material and voucher** (protocol 1.6.1, owner decision 45A): `isPartOf` → bio_material takes the
collection identifier of the linked material this sample was physically obtained from; `isRelatedTo` →
specimen_voucher takes the identifier of a linked item confirmed as the voucher specimen; `isRelatedTo` → symbiont
gives `Y` or `N` from a confirmed host-symbiont relation and this record's role. symbiont and sample symbiont of
share one confirmation (this record is the symbiont, the linked sample its host, or the reverse); a disputed or unclear
role blocks both rows (protocol 1.6.2, review 09).

**Exclusions** (owner, 2026-12-09): `alternateIdentifier` → specimen_voucher, `alternateIdentifier` →
culture_or_strain_id and `locationOfOrigin` → depth are not mapped (the first two name a different object than the
sample; GeoCoordinates and GeoShape have no depth, and a negative elevation is not a depth). `cellType` →
culture_or_strain_id is a separate row and stays.

**sample same as**: only accessions of an already registered, equivalent INSDC/BioSamples sample. The record's own
accession or URL is never used (no self-references). Pooling, accession families and serialisation moved to the
converter notes (Identifiers).

## P7 Combination of rows (`combination` extension slot)

- `alone`: the only row that feeds its target.
- `alternative`: several rows feed the same target, in the precedence order listed below, or pooled (sample same
  as, relationship). How a converter applies precedence, pools values and handles conflicts moved to the converter notes
  (Precedence and pooling).
- `joint`: the row's value is valid only together with the rows named in its `value_transformation`, which may be
  for another target. Example: latitude and longitude come from one `GeoCoordinates`, or neither is used. Start and
  End (P11): all four come from one and the same line.
- **One agent per role** (protocol 1.6.0): a name field and its affiliation field come from one chosen agent. Details
  moved to the converter notes (Precedence and pooling).

Precedence lists in 1.2.0:
- project name: `project` > `studyID` > `studyTitle`.
- organism part: `anatomicalStructure` > `anatomicalSystem` > `sampleType`.
- sample alias: `identifier` > `alternateIdentifier`.
- TAXON_ID and COMMON_NAME: `scientificName` > `taxonomicRange`.
- DESCRIPTION: `description` > `disambiguatingDescription`.
- sample coordinator and sample coordinator affiliation (1.6.0): `maintainer` > `contactPoint` (one agent, above).

Pooled: sample same as (`alternateIdentifier`, `sameAs`) and relationship (`isRelatedTo`, `hasPart`, `isPartOf`).
A role that ERC000053 records in its own field (host or symbiont, voucher, proxy voucher, proxy biomaterial) is not
written into `relationship` (protocol 1.7.2, review 11). Order, separators, wording, identity of linked specimens and
collisions moved to the converter notes (Identifiers; Relationship text).

## `additionalProperty` carrier (from protocol 1.1)

A `PropertyValue` whose `name` is exactly an ERC000053 attribute tag may carry that attribute's value (the EBI
BioSamples convention). This is opt-in transport, not a mapping, so the fields it can carry stay `external` in the
coverage report.

## P8 Provenance

Rows are drafted by an AI agent and reviewed by AI reviewers, so they carry `semapv:UnspecifiedMatching` with an
empty author_id and reviewer_id. `build_sssom.py --promote` (→ `semapv:ManualMappingCuration`) is allowed only after a
human curator has checked every row and corrected it where needed. That curator is author_id; a second person who
reviewed the set is reviewer_id. Reviewing alone is not curation.

## P9 Strictness level (from protocol 1.4)

Before mapping, the use-case owner chooses how strict the predicates are. The level is recorded here and in the
set header comment. **This crosswalk uses level 2** (user decision, 2026-12-08).

| Level | A row is judged on | `exactMatch` when | Otherwise |
|---|---|---|---|
| 1, loose | term name + definition | the concepts are the same | broad / narrow / related by concept |
| 2, standard | level 1 + value types (ranges) | same concept, and the values carry over without losing what the target asks for: a shared value type (e.g. Text on both sides), or a representation-only conversion (object → its name or label, date/datetime → ISO text, unit conversion) | `closeMatch` when the conversion can lose meaning (free text → a controlled list); broad / narrow / related by concept |
| 3, strict | level 2 + event, entity, scope qualifiers, units, patterns, value lists | definitions, value types and constraints all agree, and values transfer unchanged or with a syntactic change | close / broad / narrow / related (protocol 1.0–1.3 behaviour) |

Rules at every level:
- **Same concept** is judged on what the field records. A purpose clause ("with the intention of sequencing") or a
  wording difference that does not change what is recorded ("conditions and methods" vs "method") is not a scope
  difference at levels 1–2.
- **Ordered tests** (protocol 1.6.0, owner decisions 22A and 30A, from the curated sheet's reading). For each pair,
  take the first test that applies:
  1. The referent and the source path are established: by the definitions, by a confirming guard the record or the
     submitter can satisfy (P10), or by the published definition of a nested type that is not pinned (P12; the
     comment says so). Otherwise there is no row.
  2. Same concept, and values carry over (shared value type or a representation-only conversion) → `exactMatch`.
  3. The target adds meaning the source lacks, or is a part or kind of the source value → `narrowMatch` ("the
     qualifier wins"): an earlier (original) event, a start or end position, a derivation ("derived from"), a specific
     role or kind of relation that a generic source property does not name; from protocol 1.7.0 also a component the
     source structure names (a latitude, an affiliation's name) and an identifier picked by its type label (same
     referent, one scheme).
  4. The target covers a broader concept than the source (organ or substance vs organ; any relationship vs a part
     link) → `broadMatch`.
  5. Value sets of the same kind that overlap, neither containing the other (`sampleType` → organism part,
     `developmentalStage` → lifestage) → `closeMatch`.
  6. A different value reached through a lookup or a confirmed alias (a name looked up from an accession; a study
     title confirmed to be the project's name) → `relatedMatch`.
  Remember the direction: rows read source → target, so `narrowMatch` says the target is the narrower concept.
  **SKOS reading (owner decisions Q42-A and Q46-A, 2026-12-09, protocol 1.7.0; the owner may revisit them).** Review
  08 noted that SKOS defines `closeMatch` as "sufficiently similar that they can be used interchangeably in some
  information retrieval applications", while the SKOS Primer (§2.3) allows part-whole and kind-of links to be read as
  hierarchy. So a component or a typed identifier of the source value is `narrowMatch` (test 3; these rows were
  `closeMatch` in 1.5.0–1.5.2), and a start or end point of a sampling line is a qualified part of the collection
  location, so the Start/End rows stay `narrowMatch` as they were from 1.5.0 (review 09 asked; a project
  interpretation of part-whole hierarchy). Base scores did not change: the evidence is the same.
- **`exactMatch` with a note:** when the value types differ, the `comment` says so ("Level 2 exactMatch: same
  concept; ranges differ only in representation …"), and the `value_transformation` gives the conversion.
- **Conditions do not change the predicate at levels 1–2.** They stay in `value_transformation` and make the row
  `conditional`.
- **Single values that do not fit** (protocol 1.4.1, after review 04). The predicate describes the fields. Some
  values cannot carry over with their meaning: a method text that gives only conditions, a name not registered in
  INSDC Taxonomy, a time with fractional seconds. A converter sends those values to the submitter or to review
  (converter notes). It never transfers them silently, and they do not weaken the predicate.
- **`base_confidence` scores the evidence for the chosen predicate**, as before. A level change re-scores only the
  rows whose predicate changed.

## P10 Conditional rows (from protocol 1.5; narrowed in 1.5.1 and 1.5.2 after reviews 06-07)

The use-case owner chose to **assert conditional rows** (decision 2026-12-09) rather than leave such target fields
`external`. When a source value can fill a target field only under a condition that can be stated and checked,
the row is asserted with the predicate the P9 tests give (before 1.6.0: always `skos:relatedMatch`), disposition
`conditional` (or `lookup` when the value is resolved through a lookup), with the condition in
`value_transformation`.

- This applies only when the condition **selects** something the source property itself does not establish: the
  kind of value (a type label on an identifier, the P6 `propertyID` contract), its role or referent, or the event
  (P5 original-collection routing), or the kind of relation (part, parent, same-as).
- It does not apply to checks that keep the predicate (P9): a confirmation of a value of the same concept (the
  submitter confirms which project the sample belongs to), the ordinary event guards of P5, the precedence and
  joint rules of P7, and value validation (allowed values, regex, real dates). Those rows keep their predicate and
  are `conditional` because of the check.
- **Which rule decides (1.5.2):** P9 decides the predicate from the two definitions. P10 applies only when the
  definitions alone give no counterpart: the source property is generic (an identifier, a relation) or its
  definition fits the target only for some kinds, roles or events of value. When the definitions already give a
  counterpart, a check that this record's value is that counterpart is a confirmation and the P9 predicate stays:
  `developmentalStage` → lifestage stays `closeMatch` (the check ties the stage to the source organism at
  collection), and `project` → project name stays `exactMatch` (the use-case owner's reading: once the submitter
  confirms the sample's project is the sequencing project, it is the same concept; P9 test 2 comes before test 3;
  confirmed again by the owner on 2026-12-09, decision 44A).
- **Generic roles and relations** (protocol 1.6.0, owner decisions 25A and 34bA): a generic role property
  (`maintainer`, `contactPoint`, `contributor`) or relation property (`isRelatedTo`) may feed a field for a specific
  role or kind of relation when the record or the submitter confirms that role or relation for this sample, and only
  when no more specific source property exists for that claim (the same kind of relation or role; protocol 1.6.2,
  review 09). The test differs by target (protocol 1.7.2, review 11). For a single-purpose field it is per
  property: `isRelatedTo` is never a fallback for sample derived from (the schema has `isPartOf`) or sample same as
  (the schema has `sameAs`), even when this record leaves those properties empty. For the pooled relationship text
  it is per claim: `isRelatedTo` adds a claim when this record's `hasPart` and `isPartOf` are absent or do not
  carry it (P7). A value the submitter supplies separately is
  submitter input, not a transfer. These rows are `narrowMatch` (P9 test 3) and conditional.
- Opt-in transport through the `additionalProperty` carrier stays `external`: it is a convention for carrying a
  value, not a mapping, and P10 does not turn it into one.
- When the condition rests on a convention this project writes (P6, the `additionalProperty` carrier), the base
  score is at most 0.60, and the convention is recorded in this file.
- Without a condition that can be stated and checked, the field stays `external` and the comment names the
  candidate.

## P11 Geometry: start and end positions (from protocol 1.6.0)

ERC000053's Latitude/Longitude Start and End record where one sampling event (a cast, a tow, a transect) started
and ended. BioSchemas `locationOfOrigin` may be a `Place`, and a schema.org `Place.geo` may be a `GeoShape`
(`sources/schemaorg_Place.html`, `sources/schemaorg_GeoShape.html`).

- Only a GeoShape `line` feeds these fields. schema.org: "A line is a point-to-point path consisting of two or more
  points … expressed as a series of two or more point objects separated by space". Start = the first point, End =
  the last point. A `box`, `circle`, `polygon` or single point (an area or a point has no start or end) feeds none
  of them.
- The record or the submitter must confirm that the point order is the order of sampling (owner decision 43A,
  2026-12-09, after review 08: a line drawn the other way describes the same place but would swap start and end).
- The line must describe this sample's collection (P5). A line documented as another event, or as an earlier ex-situ
  collection, feeds none of the four (ERC000053 has no original Start/End fields). Whether review may choose an
  earlier, non-ex-situ line is open (converter notes, Open items).
- Joint (P7): all four values come from the same line.
- Moved to the converter notes (Geometry: Start and End): point parsing and ranges, several lines, event routing among
  several lines, and the submitter hand-offs.

## P12 Pinned definitions of nested types (from protocol 1.6.0)

A row that reads a value inside a nested type (e.g. `locationOfOrigin` → `Place.geo` → `GeoShape.line`) cites that
type's pinned definition in `sources/` (`manifest.tsv`; here the schema.org V30.1 pages for Place, GeoCoordinates,
GeoShape, PostalAddress, Person, Organization, PropertyValue, DefinedTerm, from 1.6.1 ResearchProject, QuantitativeValue, DefinedTermSet, from 1.6.2 AnatomicalStructure, AnatomicalSystem, Taxon, and from 1.7.1 Country, AdministrativeArea). When a definition is not pinned and
nobody can be asked to supply it, the row is still decided from the published definition and its comment says
"definition not pinned" (owner decision 26A).
