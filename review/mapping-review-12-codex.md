## Round 12 · 1.6.2 → 1.6.3 · Major changes

I checked all **23 changed checklist rows** and **33 changed or added fixture expectations** at strictness level 2. The core set has zero changed rows. Both SSSOM validators passed on both versions, both comparison reports regenerated exactly, and the snapshot source hashes and checklist answers checked out. `bash reproduce.sh` could not complete because the sandbox blocked its scratch directory. The transfer review was manual. No files were edited.

### Round-11 findings

| Finding | Status | Evidence |
|---|---|---|
| 1. Event routing | **Partly fixed** | R25–R26 demonstrate value-by-value routing. The old unconditional wild-capture wording is gone from M24 and M39. P5’s example, both headers, the worked example and P11 still diverge on when an earlier value triggers a handoff. |
| 2. Relationship pooling | **Partly fixed** | M58–M60 and P7 settle the common wording, role exclusions and property order. R10, R11 and R20 now have a clear route under the row text. Bare identifier equality can still merge distinct specimens, and R28 exercises fallback suppression rather than compatible-claim rendering. |
| 3. Identifier evidence | **Fixed** | P6 lines 84–91 and M83–M85, M91–M92 name the accepted labels and explain when a confirmation verifies bare text. R10, R19 and R20 supply that evidence. |
| 4. Fixture reproducibility | **Partly fixed** | R02 and R07 now give the required submitter handoffs. M15/M71 define the accession order, and R29 exercises URL extraction independently. R01 line 24 describes an ENVO check whose result still sits outside the frozen fixture. |
| 5. Exclusions, branches and citations | **Partly fixed** | Lines 58 and 108 restore the exclusions. R30–R32 cover the new cases, M58–M60 cite the nested types, and M39 specifies object rendering. M38 adds unit handling but leaves conversion precision unresolved. |
| 6. Release record and examples | **Fixed** | The owner confirmed CC BY 4.0, and checklist line 131 records both the major verdict and the approved fix-round route. The worked example supplies the taxonomy term set and identifies the earlier habitat at lines 14–16 and 118–131. The review remains provisional, **1 of 2**. |

### Changed rows and fixture trace

`M` denotes a line in the 1.6.3 curation table. All changed rows run BioSchemas subject → ENA object and retain `conditional` disposition. The base scores fit the stated evidence and the project’s selector cap. [Curation table](../mapping/versions/1.6.3/curation.main.tsv)

| Rows | Predicate, base confidence and combination | Transfer check |
|---|---|---|
| M15, M71 | `narrowMatch` 0.55 / 0.60, `alternative` | Typed equivalent accessions are narrower. The comments distinguish extraction from lookup. Registration, equivalence, self-exclusion, ordering, deduplication and the pooled regex support R23 and R29. |
| M23, M24 | `exactMatch` 0.80 / `narrowMatch` 0.60, `alone` | Same sampling date versus a qualified earlier date. The comments and date, precision and offset checks support the predicates. R25’s dates and R26’s ordinary date and original `NONE` follow the row routing. |
| M34–M39 | `narrowMatch`, respectively 0.80 / 0.80 / 0.70 / 0.75 / 0.70 / 0.60. M34–M35 `joint`, others `alone`. | The component and earlier-event rationales hold. Same-point WGS84 bounds and precision, address paths, country list and country-first rendering support R25–R26 and R31. R02 correctly goes to the submitter. R32 correctly requests a lookup. Elevation serialization needs the fix below. |
| M42 | `exactMatch` 0.85, `alone` | The comment supports a representation-only conversion for the same habitat. R01’s expected `forest biome` follows after label verification. The term and label agree. [ENVO term reference in MIxS](https://cmungall.github.io/gensc.github.io/mixs6/env_broad_scale.html) |
| M58–M60 | `narrowMatch` 0.60 / `broadMatch` 0.55 / `broadMatch` 0.55, `alternative` | M58 adds a verified specimen relation. The ENA target is broader than each documented part link. The comments and linked paths support those readings. R10/R20 correctly produce `NONE` for excluded roles, R27 goes to the submitter for opposing claims, and R28 produces one `child of` clause. |
| M83–M85, M91–M92 | `narrowMatch` 0.55 / 0.50 / 0.50 / 0.50 / 0.50, `alone` | The comments support the selected host, proxy, derivation and voucher roles. R10 meets the host accession, regex and registration guards. R19–R20 meet the linked collection-ID guards, and R03’s own ID is excluded. [NCBI collection codes](https://www.ncbi.nlm.nih.gov/IEB/ToolBox/C_DOC/lxr/source/data/institution_codes.txt) |
| M86–M89 | `narrowMatch` 0.60 each, `joint` | The endpoint comments follow Q46-A. The first and last points of one valid, order-confirmed line supply all four WGS84 values. R07 correctly sends all four to the submitter for unconfirmed order. |

R06 correctly transfers no depth from signed elevation. R30 correctly sends the conflicting age units to review because `ANN` means year. All changed positive outputs passed their applicable pinned ENA regexes and value lists. [Fixture expectations](../mapping/versions/1.6.3/test_records.tsv) · [UNECE unit codes](https://unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf#page=11)

### Ranked findings

**Critical:** None.

1. **Major — P5 and P11 can still route one record differently.** P5 line 25 drops the earlier non-ex-situ value when the submission value is identified. P5 lines 34–37, both headers and the worked example still say the earlier value goes to review. P11 lines 260–263 and M86–M89 can also send a confirmed submission line plus an earlier line to the submitter as “several lines.” Apply P5 classification before counting eligible lines or checking conflicts. Ask for the ordinary value only when it is missing or unresolved. Add a paired-line fixture, then align both headers and the examples. [Conventions](../mapping/versions/1.6.3/conventions.md#L15) · [Main header](../mapping/versions/1.6.3/set_config.main.yaml#L94) · [Worked example](../mapping/versions/1.6.3/worked_example.md#L135)
2. **Major — P7 can merge distinct specimens and the headers overstate the role exclusion.** M58–M60 equate raw identifier strings, so two collections using local ID `42` can trigger false deduplication or an artificial conflict. Require a verified scheme or issuer plus value, a stable resource IRI, or explicit same-specimen confirmation. Give an exact serialization example for two compatible claims about one specimen. Also enumerate the P7 role exclusions in both headers. The current “without their own ERC000053 field” wording could suppress R11’s `child of` clause even though R11 legitimately expects both `relationship` and `sample derived from`. [P7](../mapping/versions/1.6.3/conventions.md#L136) · [R11](../mapping/versions/1.6.3/test_records.tsv#L138)
3. **Minor — M38 leaves numeric serialization ambiguous.** `100 ft × 0.3048` gives `30.48 m`, while “no added decimals” permits a reader to write `30`. Specify conversion precision and rounding, validate the serialized value against the pinned elevation regex, and add a unit-bearing fixture. [M38](../mapping/versions/1.6.3/curation.main.tsv#L38)
4. **Minor — Freeze lookup evidence and align header provenance.** Pin the ENVO label and collection-code evidence used by the positive fixtures, or provide recorded lookup responses. Both `mapping_tool` headers still list rounds 01–09 while the review record documents rounds 10–11. Align the headers with the recorded history and retain `semapv:UnspecifiedMatching` and blank author and reviewer IDs. [Fixture R01](../mapping/versions/1.6.3/test_records.tsv#L24) · [Header](../mapping/versions/1.6.3/set_config.main.yaml#L43) · [Review record](../mapping/versions/1.6.3/review_record.md#L23)

- **Is the mapping in the agreed format? Yes.** Both sets validate as SSSOM with the four declared extensions.
- **Were all concepts mappable? No.** Thirty-seven source properties have no checklist counterpart, and `depth` remains external.
- **Were all mappings accurate at level 2? No.** The changed predicates are defensible, but event routing and specimen identity can still change the transferred values.
- **Is the use case addressable? Yes.** All ten mandatory checklist fields have conditional routes, with submitter input for missing or disputed evidence.

**Route — major.** Settle the event and specimen-identity rules before rebuilding and re-reviewing the affected transfers.