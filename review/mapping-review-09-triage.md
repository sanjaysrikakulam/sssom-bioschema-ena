# Mapping review 09 (re-review 1.5.0 → 1.5.1, protocol 1.6.1): triage

Review: [mapping-review-09-codex.md](mapping-review-09-codex.md) (Codex, read-only; prompt
[mapping-review-09-prompt.md](mapping-review-09-prompt.md)). Verdict: **major changes**, no critical finding; both
validators passed; `reproduce.sh` could not run in the reviewer's read-only sandbox (it needs a scratch directory).
The four major findings are inconsistencies between the protocol text and the row text, not new mapping questions.
They are curator fixes in 1.5.2, which is **fix round 2 of 2**; after it, the use-case owner decides how to go on.
One minor finding (endpoint predicate) goes to the owner.

| # | Finding | Checked | Decision |
|---|---|---|---|
| 1 | P5 "Earlier collection" gate does not require ex-situ provenance; a non-ex-situ earlier collection could reach `original_*` | True: ENA's four original fields all start "For use if the specimen is from a zoo, botanic garden, culture collection etc." (`sources/ENA_ERC000053.xml`); P5 and the rows only mention it in brackets | accept: one gate with two required parts (documented ex-situ provenance, a documented distinct earlier collection), used by all four rows; negative example (a subsample of a wild-caught specimen) |
| 2a | P10 bars a generic relation when a more specific property exists "for that field"; P7 pools `isRelatedTo` with `hasPart`/`isPartOf` for relationship | True (wording) | accept: the bar applies to the same claim (kind of relation), not the field |
| 2b | `<specimen>` in relationship clauses is not defined | True | accept: the linked item's identifier as written, else its name |
| 2c | `symbiont` and `sample symbiont of` can disagree on the role | True: separate confirmations | accept: one shared confirmation; a disputed role → neither row |
| 3a | P6 still calls bio_material and specimen_voucher `external` | True: stale since 45A added the linked-item rows | accept: rewrite (not from own identifiers; from a confirmed linked item, else the carrier or the submitter) |
| 3b | P6 bans untyped values while `alternateIdentifier` → sample same as extracts accessions from text | True | accept: the ban is for typed-ID fields; sample same as is recognised by accession family plus verification (already in P6) |
| 3c | Host accession: regex offered as an alternative to typed evidence | True ("or a value matching the field's regex") | accept: verified as the host's INSDC sample accession (typed or confirmed) **and** regex **and** submitter confirms registration |
| 3d | Linked-item collection IDs only checked for shape | True | accept: a non-empty scalar verified as the linked object's collection identifier, plus form and codes |
| 4a | GAL row mixes "the maintainer is the lab" with a person's affiliation | True | accept: two branches (Organization confirmed as GAL; Person whose affiliation is confirmed as GAL) |
| 4b | Coordinator affiliation: several affiliations | Partly: rows already send several to the submitter | accept wording: the affiliation the record ties to the role, else the submitter picks |
| 4c | collecting institution writes a name without the mandatory address | True: ENA format "Institute Name, Institute Address" (`sources/ENA_ERC000053.xml`) | accept: nothing is written until the address is known |
| 5a | Q42 rows are not marked at row level; lifestage overlap scope unclear | True | accept: rows marked "Predicate provisional (Q42)"; P9 says overlap rows (lifestage, sampleType → organism part) stay closeMatch under every Q42 option |
| 5b | Start/End endpoints: no SKOS hierarchy from a location to a start point | Plausible; 43A settled the order, not the predicate | **owner** (Q46, with Q42) |
| 6a | Anatomy and taxon types not pinned; age paths; `Place.geo.addressCountry`; original location needs a country, not a sea | True: GeoCoordinates and GeoShape have `addressCountry` (`sources/schemaorg_GeoShape.html`) | accept: pin schema.org AnatomicalStructure, AnatomicalSystem, Taxon (P12); age = QuantitativeValue.value + unitCode/unitText, missing unit or a range → review; country path added; original location needs a country |
| 7a | Headers and checklist answers stop at round 07 / 1.4.5 | True | accept: headers and answers updated for 1.5.2 |
| 7b | The reusable rubric still prescribes relatedMatch for selected values | True | deferred: the skill update waits for Q42 (owner) |
| 7c | Worked example: voucher under recommended only; regex vs registration; outputs illustrative | True | accept |
