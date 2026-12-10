# Converter notes: value handling

## What this page is

- Guidance for whoever writes a converter from BioSchemas BioSample markup to ENA ERC000053.
- It was moved out of the mapping rows when the project limited them to keys, not values (2026-12-10; mapping set 1.7.0, protocol 1.8.0;
  [learnings](learnings.md) L31).
- It is **not reviewed**. The rules below were written and reviewed during rounds 01–14, when they still sat in the
  rows. Since 1.7.0 they are kept here and no reviewer checks them.
- No converter exists. Nothing on this page was run.

Where the text comes from:
- `protocol/conventions.md` at protocol 1.7.4 (P5, P6, P7, P11). The key-level part of each rule stays in
  [conventions.md](../protocol/conventions.md); this page holds the rest.
- The `value_transformation` texts of mapping set 1.6.5. The full texts are kept unchanged in
  [`mapping/versions/1.6.5/curation.main.tsv`](../mapping/versions/1.6.5/curation.main.tsv) and
  [`curation.core.tsv`](../mapping/versions/1.6.5/curation.core.tsv).

Worked examples: [`mapping/test_records.tsv`](../mapping/test_records.tsv) gives invented records with the value a
converter should write, or `NONE` and why.

Citations: "protocol 1.x" is the protocol version that added the rule; "review NN" is the review round that asked
for it ([review/](../review/README.md)).

Contents:
- [Events and several values](#events-and-several-values)
- [Identifiers](#identifiers)
- [Relationship text](#relationship-text)
- [Geometry: Start and End](#geometry-start-and-end)
- [Units and formats](#units-and-formats)
- [Precedence and pooling](#precedence-and-pooling)
- [Open items](#open-items)

## Events and several values

### Routing value by value (from P5)

The key-level part stays in P5: a value for this sample's collection feeds the ordinary fields, an earlier ex-situ
collection feeds only `original_*`, another event feeds nothing. How a converter sorts several values is below.

Each value is first classified by event with the cases below. Only then are the values for one field compared, so
an earlier value never conflicts with a value identified as this sample's collection (protocol 1.7.2, review 11).
Routing value by value dates from protocol 1.4.1, refined in 1.4.2 after reviews 04–05.

| Case | When | The value goes to |
|---|---|---|
| Identified | The record says the value describes the collection of this sample (e.g. "sampled in the garden on …") | the ordinary field, even when the record also documents an earlier origin |
| Default | No evidence either way, and no other value for the field is documented as another event or an earlier collection (an unlabelled value next to a documented earlier value is not Default; protocol 1.7.4, review 13) | the ordinary field (BioSchemas defines `dateCollected`, `locationOfOrigin` and `environmentalSystem` for the collection of the sample) |
| Unclear | Evidence of another event (an ex-situ, banked or derived specimen; "native range" wording), or conflicting values | nowhere until the submitter says which event and which value; a single-valued field gets one resolved value |
| Other event | The value is documented as describing another event that is not a collection of this specimen or of the material it came from (e.g. a survey of the site, the origin of a founder, parent or population) | nowhere: it never fills an ordinary or `original_*` field and never blocks another value (protocol 1.7.4, review 13) |
| Earlier collection | Both documented by the record or the submitter: ex-situ provenance and an earlier collection of this same specimen or its material (the P5 gate) | only the matching `original_*` field; the ordinary field takes a value identified as this sample's collection, if there is one, else the submitter supplies it (protocol 1.7.3) |
| Earlier, not ex situ | The value is documented as an earlier collection of this specimen or its material, but there is no documented ex-situ provenance (protocol 1.7.1, review 10) | review: the submitter says which value describes the collection of this sample; that value goes to the ordinary field, the other nowhere; `original_*` stays empty. When another value is identified as this sample's collection (Identified), that value fills the ordinary field and the earlier value goes nowhere, without review (protocol 1.7.2, review 11) |

- Ordinary and original coordinates each come from their own site and are never mixed.
- ERC000053 has no original habitat, original elevation or original Start/End field. Where the table sends a value
  to `original_*`, such a value goes nowhere instead. The ordinary field is filled as the table says (an identified
  value, else the submitter or review; protocol 1.7.4, review 13).
- Negative example (protocol 1.7.3, review 12): a tissue subsample taken in 2026 from a specimen caught in the wild
  in 2025 has no ex-situ provenance, so the `original_*` fields stay empty. A value the record identifies as this
  sample's collection goes to the ordinary field, and the 2025 capture value goes nowhere. Only when no value is
  identified as this sample's collection does the 2025 value go to review ("Earlier, not ex situ").
- Test records: R04, R24, R25, R26, R33.
- Open: how Default and "Other event" combine, see [Open items](#open-items).

### Several values for a single-valued field

From the 1.6.5 rows:
- organism part: one value; flag disagreement between the anatomy rows and `sampleType` (see
  [Precedence and pooling](#precedence-and-pooling)).
- sex: one value; flag conflicting values.
- culture_or_strain_id (`cellType`): several candidate lines → the submitter (review 08).
- lifestage: conflicting stages or ages → the submitter.
- habitat: a term that cannot be resolved to a label, or conflicting terms → the submitter.
- geographic location fields: conflicting place evidence → the submitter (review 08).
- barcoding center, identified_by, GAL: several confirmed agents → the submitter picks one (the field is single).
- collecting institution: several affiliations → review; none → the submitter supplies it; several collectors with
  different institutions → the submitter.

## Identifiers

The `propertyID` label contract (which label selects which field) stays in P6. The rest:

- **tolid, specimen_id, GAL_sample_id** (P6 multiplicity rule): single-valued. For specimen_id and GAL_sample_id,
  `identifier` and `alternateIdentifier` with the same value → one value; different values → review. tolid is read
  from `alternateIdentifier` only (set 1.7.1, a project decision); two different ToLIDs there → review. The value is
  `PropertyValue.value` as one scalar text (trimmed); a Boolean, number-only or structured value → review (review 08).
- **sample alias** (core set): unique within the Webin account (not checked by the mapping); conflicting local ids,
  or two designated aliases that disagree → review.
- **sample same as** (P6, P7; protocol 1.7.2, reviews 08 and 11):
  - verify registration and same-sample identity; never the record's own accession or URL (no self-references);
  - `alternateIdentifier` PropertyValue → value; Text → extract the accession; `sameAs` URL → extract the accession;
  - values from `alternateIdentifier` and `sameAs` are pooled and deduplicated;
  - one accession family per value (ERS/DRS/SRS, SAMEA/SAMN/SAMD or EGAN); mixed families can't form one valid value
    and go to review;
  - serialise as one value: the pooled accessions comma-separated without spaces, `alternateIdentifier` values
    first, then `sameAs`, each in record order, each accession once; then validate the whole value against the
    field's regex.
  - Test record: R29.
- **sample derived from**: one accession, a comma-separated list or a range, regex-validated; every accession in a
  list or range must be registered and verified.
- **sample symbiont of** (protocol 1.6.2, review 09): all three are required: the P6 evidence that the value is the
  linked host sample's INSDC sample accession, a match with the field's regex, and the submitter's confirmation that
  it is registered. The regex alone is not evidence. Never the record's own identifier. Several or conflicting host
  accessions → the submitter (the field is single). A disputed or unclear host/symbiont role → neither this row nor
  symbiont.
- **symbiont**: the role of this record must be unambiguous; competing or unclear roles → review, and then neither
  symbiont nor sample symbiont of applies (review 09). The linked sample's accession is not needed for this flag
  (a project decision).
- **Collection identifiers of a linked item** (specimen_voucher, bio_material, proxy voucher, proxy biomaterial;
  protocol 1.6.1–1.7.2, reviews 08, 09, 11):
  - one non-empty identifier or alternateIdentifier value (PropertyValue.value or Text) of the linked item;
  - a submitter confirmation that names the value counts, also for bare text; the form alone is not evidence;
  - the form `institution_code:[collection_code:]id`, codes from the INSDC biocollections list
    (`sources/ncbi_biocollections_*.txt`);
  - the linked item must not be the sample submitted for sequencing; never the record's own identifier;
  - the fields are multiple: each distinct value once.
  - Test records: R19, R20.
- **TAXON_ID** (core set; review 08): an identifier counts only in the NCBITaxon namespace (`NCBITaxon:<n>`,
  `http://purl.obolibrary.org/obo/NCBITaxon_<n>` or an NCBI Taxonomy browser URL with `id=<n>`; verify the
  namespace); a bare `termCode` counts only when its `inDefinedTermSet` is NCBI Taxonomy. A name goes through the ENA
  taxonomy service. Ambiguous, unregistered or conflicting values → review.

## Relationship text

The key-level part stays in P10: which claims may feed `relationship` (per claim; never a role that ERC000053
records in its own field). The text itself (protocol 1.6.2–1.7.4, reviews 09–13):

- **Pooling.** `relationship` is single-valued. Verified relations from `isRelatedTo`, `hasPart` and `isPartOf` are
  pooled into one text, one clause per related specimen, separated by `; ` (e.g. "child of X; sibling of Y").
  Unverified links are dropped.
- **Duplicates and conflicts.** Identical relations are written once. Incompatible verified claims about the same
  specimen (e.g. both "parent of X" and "child of X") go to the submitter before anything is pooled. Test records
  R27, R28.
- **`<specimen>`** is the linked item's identifier as written in the record (PropertyValue.value or Text), else its
  `name`. A linked item with neither, or with several candidate identifiers, goes to the submitter.
- **Wording** (protocol 1.7.2, review 11): parental "parent of <specimen>", child "child of <specimen>", sibling
  "sibling of <specimen>", physical part or whole without documented derivation "has part <specimen>" / "part of
  <specimen>". Another specimen-to-specimen relation is written only in wording the submitter confirms.
- **Merging claims.** Claims are deduplicated by the linked specimen's identity and the kind of relation.
  Compatible claims about one specimen are written in one clause, kinds joined by " and ", the specimen written once
  at the end (e.g. "sibling and littermate of X", where "littermate of" is wording the submitter confirmed). Test
  record R36.
- **Identity** (protocol 1.7.3–1.7.4, reviews 12–13). Two links name the same specimen only with evidence: the same
  namespace and the same value, the same stable IRI (`@id` or `url`), or a record or submitter confirmation that
  they are one specimen. A namespace is an issuer, institution or collection code stated with the value (e.g. an
  NCBI biocollections code such as `NHMUK`), or a globally unique accession family (INSDC sample accessions). An
  equal `propertyID` label alone (e.g. `catalogNumber`) names a kind of identifier, not a namespace. Equal values
  without a shared namespace, and names, never merge links (the submitter decides).
- **Collisions** (protocol 1.7.4, review 13). When the identifiers written for links not shown to be one specimen
  are equal as text (e.g. two `catalogNumber` values `42` from different collections), the clauses would be
  ambiguous, so the relationship goes to the submitter. Test record R35.
- **Order.** Claims from `isPartOf`, then `hasPart`, then `isRelatedTo`, each in record order; within one clause the
  kinds follow the wording order above.
- Open: identity scope and the collision check, see [Open items](#open-items).

## Geometry: Start and End

P11 keeps the key rule: only a GeoShape line feeds Latitude/Longitude Start and End, the point order must be
confirmed as the sampling order (a project decision), and all four come from one line. The rest:

- **Parsing** (schema.org GeoShape): points separated by spaces, each "lat,long" or "lat long", at least two
  points. Start = the first point, End = the last point. Output decimal degrees (WGS84), latitude within ±90,
  longitude within ±180.
- **Unconfirmed order**: a valid line whose order is not confirmed goes to the submitter, who confirms the order
  before any of the four values is written (protocol 1.7.2, review 11). Test record R07.
- **Events first** (protocol 1.7.3–1.7.4, reviews 12–13): each line is classified by the P5 cases above. A line
  identified as this sample's collection (Identified), or the only line with no event evidence (Default, a
  project decision), is a candidate. A line documented as an earlier collection or as another event never is; it goes
  nowhere. With no candidate, the four values follow P5 for the ordinary field: the submitter supplies them, or
  review decides (Earlier, not ex situ). Unclear event evidence, or an unlabelled line next to a documented earlier
  line, sends the lines to the submitter. Test record R33.
- **To the submitter**: several candidate lines, a line with a malformed or out-of-range point, and a `box`,
  `circle`, `polygon` or single point (GeoCoordinates or a one-point line), which have no start or end. Test records
  R01, R06, R15.
- **Joint** (P7): Latitude/Longitude Start from the first point and Latitude/Longitude End from the last point of
  the same line, else none of the four.
- Open: whether an earlier, non-ex-situ line can be chosen by review, see [Open items](#open-items).

## Units and formats

**Dates** (collection date, original collection date; P5, protocol 1.4.2):
- ISO 8601; keep the given precision (YYYY, YYYY-MM, YYYY-MM-DD, date-time).
- Values must be real calendar dates (reject 2026-02-31) and match the target field's regex. Times must be valid.
  Failures → review. Test record R07.
- The pinned regexes accept `Z` or an hour-only offset (`+01`), so convert `±hh:mm` offsets (either sign) to UTC
  with `Z`.
- They reject fractional seconds, so the submitter confirms before a shortened value is written (P9 single values).
- Interval text (`start/end`) is outside the declared Date/DateTime range and goes to review; an accepted interval's
  start must not be after its end (the regexes accept `2026-03-01/2025-03-01`).
- No value for collection date → an INSDC missing-value term chosen by the submitter.

**Coordinates** (geographic location latitude/longitude, original latitude/longitude):
- decimal degrees WGS84, latitude within -90..90, longitude within -180..180, at most 8 decimals;
- latitude and longitude from the same point (joint, P7); Text or a Place without `geo` → no value;
- original coordinates: numeric only; text or malformed values → the submitter (review 08).

**Elevation** (protocol 1.7.2–1.7.3, reviews 08, 11, 12):
- only the sampling-site elevation above mean sea level; the reference must be stated by the record or confirmed by
  the submitter, else the submitter; ellipsoidal (GPS) heights are not converted to mean sea level, leave empty;
- a bare number is metres (schema.org: "numbers alone should be assumed to be a value in meters");
- text "NUMBER UNIT" with a thousands comma removed: m/metre(s) as is, ft/feet × 0.3048, km × 1000; any other unit,
  several numbers or non-numeric text → the submitter;
- keep the given precision, no added decimals (120 stays "120"); a converted value is the exact product, without
  rounding and without trailing zeros ("100 ft" → 30.48, "3,200 ft" → 975.36, "0.12 km" → 120); the written value
  must match the pinned elevation regex. Test record R34.

**Country and/or sea** (reviews 08–10):
- `addressCountry` of `Place.address`, `Place.geo` (GeoCoordinates or GeoShape) or `GeoCoordinates` (Country.name
  or Text) → one of the 294 INSDC country/sea values;
- verified Text naming a country or sea on the list (e.g. "North Sea") → that value; ISO country codes → the list's
  name; unparseable text → the submitter;
- fallback branch (a lookup, not the main path): coordinates only → reverse geocoding.

**Region and locality** (reviews 08, 10):
- both parts needed: `addressRegion` + `addressLocality`, or verified text naming region and locality;
  `addressRegion` may be an AdministrativeArea → its name (pinned, P12);
- serialise region then locality, separated by `:` (e.g. "Oxfordshire:Wytham");
- fallback branch: a bare `Place.name` or GeoCoordinates only → gazetteer lookup, else submitter input.

**Original geographic location** (reviews 09, 11):
- country first, then optional more specific parts from least to most specific, separated by ` | ` (e.g.
  "United Kingdom | Norfolk | Norwich");
- country required: `Place.address.addressCountry` (Country.name or Text) or verified text, checked against the
  INSDC country/sea list and naming a country (a sea name alone is not enough); no verified country → the submitter;
- further parts from `addressRegion`, `addressLocality`, `Place.name`; an object value renders as its name
  (AdministrativeArea.name, Country.name; pinned, P12); numeric coordinates do not go into this text field.

**Other fields** (1.6.5 rows):
- organism part: keep `termCode`/URL for traceability; Text is not in the JSON-LD range and is accepted only as
  compatibility input; exclude cell-level values.
- lifestage: a value that fits none of the 23 values goes to the submitter (no nearest-value guess). Age
  (QuantitativeValue): one numeric `value` with its unit from `unitCode` or `unitText`; a missing unit, `unitCode`
  and `unitText` that disagree, several values or a range (`minValue`/`maxValue`) → review (reviews 09–10); age →
  stage only with a documented species-specific rule, and the result must be one of the 23 values; otherwise the
  submitter. Test record R30.
- collected_by: several collectors → names joined with ", " (identifiers are lost); Text is outside the declared
  range and is accepted only as compatibility input.
- collecting institution (reviews 08–09): serialise "Institute Name, Institute Address" from `Organization.name` and
  the PostalAddress or Text `address`; a confirmed institution without an address → nothing is written until the
  submitter adds the address.
- sample collection method: text that gives only acquisition conditions (e.g. "kept on ice during transport"), or
  mixes conditions and method so that the method is unclear → the submitter supplies the method.
- habitat: keep the ENVO id if the submission tool supports it.
- GAL: case-insensitive match against the 55 values of the GAL list, written as listed; no match → the submitter.
- identified_by: an Organization → the submitter (ENA asks for the expert's name; review 08).
- SCIENTIFIC_NAME (core set): drop a leading higher-rank prefix (e.g. "Apidae") only when that taxon is in the
  lineage of the resolved TAXON_ID and the remaining name is registered; a prefix that conflicts with the lineage →
  review; a name not registered, or registered only after removing qualifiers (subspecies, cf., aff.) → review;
  never substitute another name automatically.
- TITLE (core set): several names or languages → pick one by a documented preference (e.g. English, shortest
  descriptive); a name that is too long or not descriptive → the submitter supplies a title.
- DESCRIPTION (core set): one description; absent or unusable text (empty, a placeholder) → the
  `disambiguatingDescription` fallback; conflicting verified descriptions → the submitter.

## Precedence and pooling

The precedence lists stay in P7 (which row comes first for a key). How a converter applies them (P7, protocol 1.2–1.6.1):

- **Precedence**: a lower row applies only when every higher row is absent or unusable. A higher row with
  conflicting verified evidence blocks the fallback, and the conflict goes to the submitter.
- **Pooling**: identical values are written once; incompatible verified values go to the submitter. Pooled fields:
  sample same as ([Identifiers](#identifiers)) and relationship ([Relationship text](#relationship-text)).
- **project name**: several verified projects → one value each (the field is multiple); distinct verified
  sequencing projects are all written; contradictory evidence about which project is the sequencing project blocks
  the `studyID` and `studyTitle` fallbacks and goes to the submitter.
- **One agent per role** (protocol 1.6.0–1.6.1): when two fields describe the same role (a name and its
  affiliation), the agent is chosen once and both fields come from that agent.
  - Sample coordinator: a confirmed `maintainer`, else a confirmed `contactPoint`; both coordinator fields come from
    that agent. Several confirmed agents for a single-valued field → the submitter picks one.
  - Coordinator affiliation: `Person.affiliation.name`; several affiliations → the one the record or the submitter
    ties to the coordinator role, else the submitter picks one (review 09); the chosen agent has no affiliation, or is
    an Organization → nothing (the submitter supplies it); never another agent's affiliation (review 08).
  - identified_by and identifier_affiliation come from the same confirmed `contributor`; an affiliation that ENA ties
    to the role also needs evidence that the organisation acted in that role (several or unconfirmed → the
    submitter; review 08).
  - Unconfirmed role → nothing. Test records R09, R16, R18.

## Open items

These come from review round 14 ([triage](../review/mapping-review-14-triage.md)). The project closed them as
outside the mapping's scope (rows hold keys, not values; 2026-12-10). They are **not decided**: both readings are listed for
whoever writes a converter.

1. **Default next to another event** (round 14, finding 1). A field has an unlabelled value and a value documented
   as another event (e.g. a survey line).
   - Reading A: P5's Default needs "no other value for the field documented as another event or an earlier
     collection", so the unlabelled value is not Default and goes to the submitter.
   - Reading B: an "Other event" value "never blocks another value", so it is set aside first and the unlabelled
     value is Default and is written.
   - No test record covers it (R33's first line is identified, not unlabelled).
2. **An earlier, non-ex-situ line for Start/End** (round 14, finding 1).
   - Reading A: such a line goes nowhere (P11 and the Start/End rows of 1.6.5); with no candidate the submitter
     supplies the four values.
   - Reading B: "Earlier, not ex situ" lets review choose that line for the ordinary fields, so review could pick it
     for Start/End.
   - No test record covers it.
3. **Namespace scope for specimen identity** (round 14, finding 2).
   - Reading A: an issuer or institution code stated with the value is a namespace (protocol 1.7.4 text).
   - Reading B: the namespace must be the scope in which the value is unique; where numbering is collection-local,
     that is the collection (the pinned NCBI list has MNHN and its collections MNHN:IM, MNHN:P,
     `sources/ncbi_biocollections_Collection_codes.txt`).
4. **What the collision check compares** (round 14, finding 2).
   - Reading A: the identifiers as written (protocol 1.7.4 text).
   - Reading B: the final displayed text, names included (a clause falls back to `name`).
5. **Where the namespace is stated** (round 14, finding 4). R35 puts `NHMUK` and `MNHN` in `PropertyValue.name`;
   P7 said only "stated with the value". Options: state the collection scope in R35's confirmations, or say which
   property carries the namespace. R35's expected `NONE` does not depend on it (the written values are equal text).
