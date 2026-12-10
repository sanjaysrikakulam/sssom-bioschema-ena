# ERC000053 fixtures: notes

Records are invented. The expected values follow the reference rows of `mapping/versions/1.5.1/curation.main.tsv`
and the rules in `mapping/versions/1.5.1/conventions.md` (P5-P12). `expected.tsv` has one line per record for each of
the 41 fields that have a positive row in 1.5.1. It also has `depth` (`external` in 1.5.1, P6 exclusion) as
`NONE` / `exclusion` for every record. `source_path` is `-` on every `NONE` line.

## What each record tests

| Record | Pattern | What it tests |
|---|---|---|
| R01 | component | Ordinary in-situ record: GeoCoordinates point, PostalAddress, collector with affiliation, DefinedTerm anatomy, stage and sex, ENVO habitat, ResearchProject. Fails typed-id (untyped identifier only), ordered-path (a single point) and earlier-event (no evidence, so the ordinary fields get the values) |
| R02 | component | Location only as Text ("North Sea"): no coordinates, but country/sea is filled. A `+02:00` offset is converted to `Z`. Only the lowest organism-part source (sampleType) is present |
| R03 | typed-id | ToLID in identifier and alternateIdentifier (same value, so one value), specimen_id and GAL_sample_id with their issuers. Also an untyped value, another propertyID (`catalogNumber`), and a tempting `propertyID` `specimen_voucher` (not routed, P6). Collector without affiliation |
| R04 | earlier-event | Botanic-garden plant. Date, place and habitat are documented as the earlier wild collection, so they fill only `original_*`. The ordinary fields, elevation and habitat get nothing |
| R05 | ordered-path | GeoShape line of three points, order confirmed: Start = first point, End = last point. Ordinary lat/long stay empty (no GeoCoordinates). Two collectors are joined. The stage "nauplius" is not on the list, so it goes to the submitter |
| R06 | ordered-path | GeoShape polygon: no Start/End. A negative elevation confirmed as above MSL fills elevation, never depth. The collection method gives only transport conditions |
| R07 | ordered-path | Line without an order confirmation: no Start/End. ToLID without an issuer: no tolid. Date 2025-02-31 is not a real date |
| R08 | role | Maintainer (Person with one affiliation) confirmed as sample coordinator. Both coordinator fields come from that maintainer; the contactPoint is not used (precedence) |
| R09 | role | Two maintainers, neither confirmed: every role field stays empty |
| R10 | relation | isRelatedTo a host with an INSDC accession, host relation confirmed: sample symbiont of = the host accession, symbiont = Y. A second, unconfirmed link with a collection id fills nothing |
| R11 | relation | isPartOf a registered parent, derivation confirmed: sample derived from. A confirmed sibling via isRelatedTo is pooled into relationship. The parent accession is not an `institution_code:id`, so bio_material stays empty |
| R12 | lookup | studyID `PRJEB61234` wins over studyTitle and resolves by lookup. anatomicalSystem is documented as the whole sampled part, with no anatomicalStructure |
| R13 | exclusion | Only itemLocation (current location): no collection-site field, no Start/End, no `original_*` |
| R14 | precedence | anatomicalStructure, anatomicalSystem (not documented as sampled) and an agreeing sampleType: anatomicalStructure wins (the path is what differs). cellType "neuron" is not a culture |
| R15 | ordered-path | Two lines, order confirmed: no Start/End |
| R16 | role | Maintainer Organization confirmed as GAL, in other case than the list ("earlham institute" gives "Earlham Institute"). Not confirmed as coordinator |
| R17 | role | Contributors: a confirmed identifier with a confirmed responsible affiliation, an Organization confirmed as barcoding centre, an unconfirmed Person |
| R18 | role | Two confirmed identifiers (a single field: the submitter picks), a Person confirmed as barcoding centre (does not qualify), a confirmed GAL that is not on the 55-value list. The contactPoint confirmed as coordinator is the fallback, because the maintainer is not confirmed as coordinator |
| R19 | relation | isPartOf a museum specimen with a collection id, physical derivation confirmed: bio_material and relationship "child of". No INSDC accession, so no sample derived from |
| R20 | relation | isRelatedTo three linked items confirmed as voucher, proxy voucher and proxy biomaterial. The record's own identifier must not be used |
| R21 | lookup | studyID is free text (no lookup). The studyTitle is confirmed as the project name, so the fallback applies |
| R22 | component | cellType names a verified living cell line (Sf9) from which the DNA derives |
| R23 | relation | sample same as: alternateIdentifier and sameAs are pooled, the duplicate is dropped and the record's own accession excluded; the result is one comma-separated value |

## Row text I found ambiguous, and how I read it

1. elevation: "GeoCoordinates.elevation ... only when it is the sampling-site elevation above mean sea level, in
   metres" / "ellipsoidal (GPS) heights are not converted". schema.org gives elevation "(WGS 84)", so a bare number
   does not show that it is above MSL. R01 and R06 therefore carry a submitter confirmation. Without one I would read
   NONE.
2. collecting institution: "serialise 'Institute Name, Institute Address' from Organization.name and
   PostalAddress/Text address". No rule says how a PostalAddress is flattened, so R01 uses a Text address. The
   expected value is the name, then ", ", then the text as given.
3. geographic location (country and/or sea): "verified Text naming a country or sea on the list (e.g. 'North Sea')
   -> that value". I read "verified" as "checked against the INSDC list", so R02 gives "North Sea".
4. geographic location (latitude/longitude): "GeoCoordinates.latitude or Place.geo.latitude". A GeoShape has no
   latitude, so for R05, R06, R07 and R15 I expect NONE. A run that takes the first point of a line differs.
5. geographic location (region and locality): "a bare Place.name or GeoCoordinates only -> lookup (gazetteer) or
   submitter input". This does not say whether to expect a LOOKUP or NONE. Every record with a location avoids the
   case: each has both addressRegion and addressLocality, or no address parts that could feed this field. The case
   is not tested.
6. relationship from isRelatedTo: "Only a relation ... that the record or the submitter verifies, with its kind
   (parental, child, sibling, other)". The host link (R10) and the voucher/proxy links (R20) are confirmed in their
   role but have no kind. I expect NONE for relationship. Someone could read them as kind "other", but the row gives
   no wording for an "other" clause.
7. relationship clause text: "'child of <specimen>'". I read `<specimen>` as the linked item's identifier value (an
   accession or a collection id). The row does not fix the order of pooled clauses. Following the example 'child of
   X; sibling of Y', R11 puts the isPartOf clause first.
8. R19 isPartOf: "the parent specimen this one was derived from -> 'child of'" vs "a verified physical whole without
   documented derivation -> 'part of'". Leg tissue taken from the pinned specimen is documented derivation, so I
   expect "child of NHMUK:010618234".
9. sample same as: "pooled and deduplicated ... comma-separated without spaces". The order is not stated. The
   expected value uses the order of first appearance (alternateIdentifier before sameAs).
10. organism part: "one value; flag disagreement" vs "conflicting verified values -> the submitter decides". It is
    unclear where disagreement stops and conflict starts. R14 uses a sampleType that agrees with anatomicalStructure,
    so the expected value does not depend on this reading. Only the path tells which row was applied.
11. Latitude/Longitude Start/End: "-> decimal degrees". I copied the numbers as written in the line (no rounding, no
    padding). The R05 values have no trailing zeros, so the case does not come up.
12. GAL for a Person maintainer: "confirms that this maintainer is the genome acquisition lab" and "for a Person, an
    affiliation only when ... that organisation is the lab". It is unclear whether both confirmations are needed. I
    avoided the case: R16 uses an Organization, and R08 has no GAL confirmation.
13. lifestage: "Only when the record ties the stage value to the source organism at the time of collection ... or
    the submitter confirms it". A BioSample record alone does not show that, so R01 and R05 carry a submitter
    confirmation.
14. bio_material, specimen_voucher, proxy voucher/biomaterial: "codes from the INSDC biocollections list". That
    list is not pinned in `sources/`, so the codes NHMUK and MNHN are assumed valid and were not checked here.
15. project name by lookup: PRJEB61234 is invented. The expected value is `LOOKUP:PRJEB61234`, and nothing was
    resolved.
16. original geographic location: "further parts from addressRegion, addressLocality, Place.name", ordered "least to
    most specific". The rank of Place.name against addressLocality is not stated. R04 has no Place.name, so its
    expected value is "China | Yunnan | Lijiang".

17. **R24 (added 2026-12-09, reference 1.6.1, review 10):** a wild-caught specimen re-sampled with no ex-situ provenance; its only date is documented as the earlier capture, so collection date and original collection date are both NONE (review).
