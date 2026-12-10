## Round 10 verdict

**Major changes.** No critical findings. The four `original_*` rows now require ex-situ provenance, but the ordinary collection rows and both SSSOM headers still permit a conflicting interpretation. Q42-A and Q46-A are implemented as recorded. The `sameAs` row needs an owner clarification about when an accession is extracted and when it is resolved.

I made no file edits. Both validators passed on all four frozen TSVs. The 21 source hashes in each manifest matched, both checklist answer files passed validation, and all four comparison reports and both coverage reports regenerated identically. The full `reproduce.sh` requires a writable scratch directory, which the review environment did not provide.

### Round 09 follow-up

M, C and P refer to the 1.6.0 main curation table, core curation table and conventions. The same row numbers apply to 1.5.2. [M](../mapping/versions/1.6.0/curation.main.tsv) · [C](../mapping/versions/1.6.0/curation.core.tsv) · [P](../mapping/versions/1.6.0/conventions.md)

| Round-09 finding | Status | Evidence |
|---|---|---|
| 1. Ex-situ gate | **Partly fixed** | P22 and M24, M39–41 require both facts. M23 and M34–38 still route documented earlier values without applying the full gate. |
| 2. Relationship pooling, specimen labels and shared roles | **Partly fixed** | P83–85 and M83/M90 share the role confirmation. P123–125 and M58–60 add label rendering and conflict handling, but precedence and claim identity remain ambiguous. |
| 3. Identifier evidence | **Fixed in P6 and the rows** | P47–95 distinguishes the three identifier routes. M83 requires host identity, regex and registration. M84–85 and M91–92 require a verified linked-item identifier and collection codes. Both headers still overstate the untyped-value ban. |
| 4. Institution and affiliations | **Fixed** | M79 separates organization and person branches. M76/M78 select the role-relevant affiliation. M31 withholds the institution until the address is supplied. |
| 5. Q42 marking and endpoint decision | **Partly fixed** | In 1.5.2 all 16 comments carry the provisional mark, but coverage and examples omit it. In 1.6.0 P173–178 records both decisions, M6/M47 stay `closeMatch`, and M86–89 cite Q46-A. |
| 6. Structured paths | **Partly fixed** | Manifest lines 20–22 pin the new types. M3–4/C3 cite them, M6 specifies age and unit paths, M37 adds `Place.geo.addressCountry`, and M39 requires a country. The `Country.name` branch still lacks P12 evidence. |
| 7. Release metadata, rubric and example | **Partly fixed** | Headers and answers include round 09, and the current rubric follows P9. The example fixes voucher placement and distinguishes host regex from registration. The frozen review summary, checklist route and header history still need reconciliation. |

### Changed rows

I checked all **34 main and 3 core changes** in 1.5.2 and **19 main and 2 core changes** in 1.6.0. Both diffs preserve direction, row membership, base scores, dispositions and combination flags. The only 1.6.0 row edits are the 16 predicate-and-comment changes and five comment edits for `sampleType` and Start/End.

The 0.50 typed-ID scores and 0.55–0.60 alias and equivalent-sample scores reflect conditional evidence. The 0.70–0.80 place-component scores are defensible for the documented local paths, and the 0.60 endpoints retain sampling-order confirmation and four-way `joint` output. The anatomy and sample-type alternatives, collector address gate, linked-item IDs, shared host-role check and core taxon fallback have defensible predicates, scores and combination flags under the agreed reading, subject to the findings below.

### Ranked findings

**Major**

1. **P5 can discard a valid ordinary value or misroute an earlier one.** A wild-caught specimen sampled again in 2026 fails the ex-situ gate. M23 can still send its documented 2025 date exclusively to the original row, while P32 and the worked example can be read to send both dates to the ordinary field. Both headers also omit the ex-situ requirement. Use one routing rule across the ordinary, original and Start/End rows and headers. Send the value confirmed for the submission event to the ordinary field, require both facts for `original_*`, and hold an earlier-only value for review. Test the two dates and two locations explicitly. [P5](../mapping/versions/1.6.0/conventions.md#L15) · [M23](../mapping/versions/1.6.0/curation.main.tsv#L23) · [Header](../mapping/versions/1.6.0/set_config.main.yaml#L91)

2. **P7 and P10 still leave relationship precedence open to two readings.** P10 asks whether a more specific property exists for the claim, while M58 asks whether that property actually carries it. P7 also permits distinct verified claims but specifies one clause per specimen. Settle the fallback when the specific property is absent, deduplicate by verified specimen identity and relation kind, and define how compatible claims about one specimen serialize. Require one verified scalar display identifier or name, and send ambiguous identities or incompatible claims to review before pooling. [P7](../mapping/versions/1.6.0/conventions.md#L123) · [P10](../mapping/versions/1.6.0/conventions.md#L213) · [M58](../mapping/versions/1.6.0/curation.main.tsv#L58)

**Minor**

- **Owner finding on Q42-A.** A `sameAs` URL that embeds an accession supports `narrowMatch` under the project’s reading of a qualified identity reference. M71’s comment also says a page can *resolve* to an accession, while its transformation only extracts one. Restrict the row to extraction from verified accession-bearing URLs, or explicitly document a lookup branch and judge it under P9 test 6. Q46-A is defensible for a confirmed sampling line as a project interpretation of part–whole hierarchy. Say so explicitly in both headers and correct the sentence implying the endpoints used to be `closeMatch`. [M71](../mapping/versions/1.6.0/curation.main.tsv#L71) · [P9](../mapping/versions/1.6.0/conventions.md#L173) · [W3C SKOS Primer](https://www.w3.org/TR/skos-primer/#sechierarchy)
- **Finish validation and path evidence.** Cite or pin `Country` for M37/M39 and put the `AdministrativeArea` citation or unpinned notice in M36’s comment as P12 requires. In M6, require a single numeric age and send conflicting `unitCode` and `unitText` to review. Keep M36/M37 `conditional` for local extraction and label their gazetteer and reverse-geocoding branches as lookup fallbacks. [M6](../mapping/versions/1.6.0/curation.main.tsv#L6) · [M36](../mapping/versions/1.6.0/curation.main.tsv#L36) · [P12](../mapping/versions/1.6.0/conventions.md#L246)
- **Align the release record and examples with the rules.** Update both headers for P6’s verified untyped accession route and P10’s claim-level rule. Correct the frozen review summary’s seven-round count, checklist B8’s version and the stale route wording. Describe CC BY 4.0 as pending participant confirmation and retain `UnspecifiedMatching`, blank author/reviewer IDs and provisional **1 of 2** status. In the example, give Madagascar through a structured address or explicit country verification, route bare “near Oxford” text to the submitter under the current rows, and state host registration and alias uniqueness as assumptions. [Review record](../mapping/versions/1.6.0/review_record.md#L6) · [Checklist](../mapping/versions/1.6.0/checklist_answers.yaml#L30) · [Worked example](../mapping/versions/1.6.0/worked_example.md#L104)

### Checklist answers

- **Agreed format? Yes.** Both sets in both snapshots validate as SSSOM with the declared extensions.
- **All concepts mappable? No.** Thirty-seven source properties have no checklist counterpart, and `depth` remains external.
- **All mappings accurate at level 2? No.** The event-routing and relationship-precedence rules can yield inconsistent outputs.
- **Use case addressable? Yes.** All ten mandatory fields have conditional routes, with submitter input where evidence is missing or disputed.

**Route — major.**