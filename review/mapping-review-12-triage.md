# Mapping review 12 (re-review 1.6.2 → 1.6.3, protocol 1.7.2): triage

Review: [mapping-review-12-codex.md](mapping-review-12-codex.md) (Codex, read-only; prompt
[mapping-review-12-prompt.md](mapping-review-12-prompt.md)), run 2026-12-10. Verdict: **major changes**, no critical
finding. The reviewer reports that both validators passed on both versions, both comparison reports regenerated
exactly and the snapshot hashes matched; `reproduce.sh` could not run in its read-only sandbox (the curator ran it
outside: all checks passed). Round-11 findings 3 and 6 are fixed, 1, 2, 4 and 5 partly. The changed predicates and
scores were judged defensible; every changed positive fixture output passed its pinned ENA regex or value list.

The report linked files by absolute local paths; they were rewritten to `../` links. No other text changed.

All fix rounds the owner approved for this cycle are used (the fourth was 1.6.3), so these findings go to the
use-case owner. **Nothing is applied until the owner decides.** Each finding was checked in the 1.6.3 snapshot.

| # | Finding | Rank | Checked | Proposed |
|---|---|---|---|---|
| 1 | P5 and P11 can still route one record differently. P5's table drops an earlier non-ex-situ value when another value is identified, but P5's negative example, both headers and the worked example still say it goes to review; P11 sends "several lines" to the submitter even when one is the submission line and the other an earlier line | major | True: `conventions.md` lines 34–37 (negative example), `set_config.*.yaml` P5 note ("such a value goes to review"), `worked_example.md` ex-situ section (curator's 1.6.3 wording), P11 line 263 | one sentence in all four places: review only when no value is identified as this sample's collection; P11 counts lines after P5 classification; a paired-line fixture |
| 2 | P7 identity by bare identifier equality can merge distinct specimens (two collections with local ID `42`); no serialisation example for two compatible claims; the header wording "kinds without their own ERC000053 field" could suppress R11's `child of`, since derivation has its own field (`sample derived from`) | major | True: M58–M60 "identifiers are equal"; the header sentence is the curator's 1.6.3 wording and contradicts P7, which lists only host/symbiont, voucher, proxy voucher and proxy biomaterial | identity = same identifier scheme or issuer plus value, a stable IRI, or a same-specimen confirmation; one compatible-claims example; headers list the four excluded roles exactly as P7 |
| 3 | M38: "no added decimals" vs a unit conversion (100 ft → 30.48 m) leaves the precision open | minor | True: M38 parsing rule | keep the converted value's significant digits (e.g. 30.48), validate against the pinned regex; one unit-bearing fixture |
| 4 | Lookup evidence (ENVO label, collection codes) not frozen; both headers' `mapping_tool` still say "review rounds 01-09" | minor | True: `set_config.main.yaml` line 43; R01 and R19/R20 notes say "not pinned here" | update `mapping_tool` to rounds 01–12; pin the ENVO term page and the INSDC collection-code list, or record the lookup responses |

Route: the owner decides whether to run a further fix round. No item asks to change a pair, predicate or score.

## Owner decision and what was done (2026-12-10)

The owner approved a fifth fix round for all four items ("yes start"). Set 1.6.4, protocol 1.7.3. No pair, predicate
or score changed.

| # | Done in 1.6.4 |
|---|---|
| 1 | P5 negative example, both headers and the worked example: an earlier non-ex-situ value goes to review only when no value is identified as this sample's collection, else nowhere. The "Earlier collection" case and the 7 ordinary rows ask for the ordinary value only when none is identified. P11 and M86–M89 classify lines by P5 first; only candidate lines count. New test record R33 (a submission line next to an earlier survey line). |
| 2 | P7 and M58–M60: two links are one specimen only with the same identifier scheme or issuer and value, the same stable IRI, or a confirmation; one compatible-claims example ("sibling and littermate of X"). Both headers name the four excluded roles instead of "kinds without their own field". |
| 3 | M38: a converted elevation is the exact product, no rounding, no trailing zeros, and must match the pinned regex. New test record R34 ("3,200 ft" → 975.36). |
| 4 | Both `mapping_tool` headers: review rounds 01–12. Pinned in `sources/` (manifest, licences `TODO: check`): the OLS record of ENVO:01000174 ("forest biome") and the NCBI biocollections institution and collection code lists (NHMUK: Natural History Museum, London; MNHN:ZA: a listed collection). Test notes R01, R19 and R20 cite them. |
