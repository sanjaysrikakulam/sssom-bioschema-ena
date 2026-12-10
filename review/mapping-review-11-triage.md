# Mapping review 11 (re-review 1.6.0 → 1.6.1 → 1.6.2, protocol 1.7.1): triage

Review: [mapping-review-11-codex.md](mapping-review-11-codex.md) (Codex, read-only; prompt
[mapping-review-11-prompt.md](mapping-review-11-prompt.md)), run 2026-12-10. Verdict: **major changes**, no critical
finding. The reviewer reports that both validators passed on all six frozen files, the four comparison reports
regenerated identically and all source hashes matched; `reproduce.sh` could not run in its read-only sandbox (the
curator ran it outside: all checks passed). Round-10 findings 3, 4 and 5 are fixed, 1, 2 and 6 partly.

The report's links were written relative to the repository root; they were rewritten to `../` links so that they
resolve from `review/`. No other text changed.

The three fix rounds of this cycle (1.5.1, 1.5.2 and the owner-approved 1.6.1) are used, so these findings go to the
use-case owner. The curator's checks and proposed fixes are below; **nothing is applied until the owner decides.**
"Checked" says what the curator verified in the files; "not checked" means the finding is taken from the report only.

| # | Finding | Rank | Checked | Proposed |
|---|---|---|---|---|
| 1 | P5 event routing still differs between rows: M24 and M39 say "a subsample of a wild-caught specimen … goes to the ordinary fields", while M23 and test line 203 (R24) send an earlier date without ex-situ provenance to review; no fixture has a submission value next to an earlier value | major | True: M24 and M39 text in `versions/1.6.2/curation.main.tsv`; test lines 203–204 | one per-value rule in P5, rows, headers and worked example (classify each value by event, then check conflicts); add two-date and two-place fixtures with and without ex-situ provenance |
| 2 | P7/P10 relationship output underdetermined: R10 and R20 expect NONE although M58 allows "other" and gives "sibling and voucher of X"; clause order (line 135) undefined; P10 wording mixes claim-level and property-level exclusions | major | True: M58–M60 example and kinds list; test lines 129, 135, 188. Same item the owner already queued for this re-review (`review_record.md`, "Known item") | fixed list of relation kinds with directional wording (no voucher); identity evidence and one display label; clause order; P10 and headers separate the pooled-claim fallback from the `sample derived from` / `sample same as` exclusions; fixtures for compatible and incompatible claims about one specimen |
| 3 | Identifier evidence implicit in some positive fixtures: R10 "BioSamples accession" label vs M83/P6 "INSDC sample accession"; `catalogNumber` as a collection-identifier label (lines 187, 194); bare text values at lines 195–196 not shown to be collection identifiers | major | Partly: test lines 130, 187, 194–196 read; the row conditions of M83–M85, M91–M92 not re-read in full | state which labels and evidence suffice in P6 and the rows; add the missing evidence to the fixtures |
| 4 | Fixture outcomes not reproducible: line 23 habitat label needs verified ENVO label evidence; line 41 note `empty` should be `submitter` (M36 sends unusable text to the submitter); lines 106–109 `empty` vs worked example's submitter handoff; line 199 order of the pooled accessions unspecified, and `sameAs` has no accession of its own there | minor | Partly: lines 23, 41, 106, 199 read; M36 and the worked example not re-read | align the notes; define the order (or compare as sets); give R23's `sameAs` its own accession |
| 5 | Filtered test records drop R03's own-ID `specimen_voucher` and R06's negative-elevation `depth` exclusion checks; new branches untested (conflicting age units, object-valued country/region, lookup fallback); P12 citations for M58–M60; M39 rendering rule; elevation unit parsing | minor | True for the dropped lines: the filter rule in the file header (lines 4–6) leaves out NONE lines whose record has no property that a row for the field reads | restore the two as explicit NONE lines; add the fixtures; add the citations and rules |
| 6 | Release record: both headers assert CC BY 4.0 (the agent's choice, `README.md` "Licences"); Review C9 says "minor" while the rounds' verdicts were major; worked example's `NCBITaxon:30195` lacks the `inDefinedTermSet` evidence for the direct TAXON_ID branch; ex-situ example should say `environmentalSystem` describes the earlier collection | minor | True for the licence (header line 35, README) and C9 (`checklist_answers.yaml`); example items not checked | licence "pending participant confirmation" in the headers (or the owner confirms CC BY 4.0); C9 answer for the owner (the major verdicts were handled as owner-approved fix rounds); fix the example |

Route: the owner decides whether to run a further fix round for items 1–6, and in what scope. No item asks to change a
pair or predicate; items 1–3 change conditions and rules, items 4–6 change fixtures, notes and the release record.

## Owner decision and what was done (2026-12-10)

The owner approved a fourth fix round for all six items (answer 1A) and confirmed the CC BY 4.0 licence (answer 2A).
Set 1.6.3, protocol 1.7.2. No pair, predicate or score changed.

| # | Done in 1.6.3 |
|---|---|
| 1 | P5: each value is classified by event before values for one field are compared; when another value is identified as this sample's collection, an earlier value without ex-situ provenance goes nowhere, without review (P5 table, the 7 ordinary rows, both headers). M24 and M39 no longer say "goes to the ordinary fields"; they defer to the ordinary row. Worked example aligned. New test records R25 (ex situ) and R26 (not ex situ), each with a value identified as this sampling next to an earlier value. |
| 2 | P7: relationship kinds and wording fixed (parent of, child of, sibling of, has part, part of; another relation only in wording the submitter confirms); roles with their own ERC000053 field (host or symbiont, voucher, proxy voucher, proxy biomaterial) are not repeated in `relationship`; identity = equal identifiers, no merging by name; clause order isPartOf, hasPart, isRelatedTo. The "sibling and voucher of X" example is gone. P10 separates the per-property test (sample derived from, sample same as) from the per-claim test (pooled relationship); headers aligned. R10 and R20 notes cite the rule; new R27 (incompatible claims) and R28 (identical claims). |
| 3 | P6: label contract for INSDC sample accessions (`INSDC sample accession`, `BioSamples accession`, `BioSample accession`, `ENA sample accession`; ENA's regex accepts `SAM[END]…`) and for collection identifiers (`catalogNumber`, `collection identifier`, `specimen_voucher`, `bio_material`); a submitter confirmation that names the value verifies bare text. Rows M83–M85, M91, M92 cite it; the five test notes say which evidence applies. The INSDC biocollections list is not pinned, so the notes say the code check is a lookup. |
| 4 | R01 habitat note: the ENVO label check is a lookup (ENVO not pinned). R02 region/locality and R07 Start/End notes: `submitter`. P11 and M86–M89: a valid line with unconfirmed order goes to the submitter. sample same as: order defined (alternateIdentifier values, then sameAs, record order, each once; P7, M15, M71); new R29 gives sameAs an accession of its own. |
| 5 | R03 specimen_voucher and R06 depth restored as explicit NONE lines. New R30 (conflicting age units → review), R31 (Country and AdministrativeArea objects), R32 (gazetteer fallback). M38: unit parsing and the mean-sea-level reference spelled out (schema.org: "numbers alone should be assumed to be a value in meters"). M39: object values render as their name. M58–M60: P12 citations added. |
| 6 | Licence confirmed by the owner (README, glossary, checklist note C10). C9 note says the answer is the route taken, not the reviewer's proposal. Worked example: `inDefinedTermSet` added to the taxon term; the ex-situ record's description now says the habitat is the earlier wild site's. |
