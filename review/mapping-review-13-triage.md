# Mapping review 13 (re-review 1.6.3 → 1.6.4, protocol 1.7.3): triage

Review: [mapping-review-13-codex.md](mapping-review-13-codex.md) (Codex, read-only; prompt
[mapping-review-13-prompt.md](mapping-review-13-prompt.md)), run 2026-12-10. Verdict: **major changes**, no critical
finding. The reviewer reports both validators passed on both snapshots, the comparison reports regenerated exactly
and the source hashes matched; `reproduce.sh` could not run in its read-only sandbox (the curator ran it outside:
all checks passed). Round-12 finding 3 (elevation precision) is fixed; 1, 2 and 4 partly. All changed predicates and
scores were judged supported; every revised fixture value follows from the pinned evidence.

The report's links were rewritten from absolute local paths to `../` links; no other text changed.

The fix rounds the owner approved for this cycle are used (the fifth was 1.6.4), so these findings go to the
use-case owner. **Nothing is applied until the owner decides.** Each finding was checked in the 1.6.4 snapshot.

| # | Finding | Rank | Checked | Proposed |
|---|---|---|---|---|
| 1 | P5 and P11 still disagree on paired events: P5 says an earlier path "goes to the submitter", P11 (1.6.4) drops an earlier line when a candidate exists; R33's earlier line is a survey of the station, not an earlier collection of this specimen; the worked example lets an unlabelled value beside a documented earlier value count as default | major | True: `conventions.md` lines 27–29 vs line 264 (P11, curator's 1.6.4 wording); worked example line 135 | define three outcomes once in P5 (identified submission value; unlabelled value beside a documented earlier value; out-of-scope other event) and point P11, rows, headers and example to it; give R33 an expected disposition for its second line |
| 2 | P7 identity: an equal `propertyID` label (e.g. `catalogNumber`) is not a shared namespace, so two collections' local `42` can still merge; equal displayed IDs for different specimens make the text ambiguous | major | True: P7 "the same `propertyID`" counts as the same scheme; P6 treats `catalogNumber` as a type label, not a namespace | identity needs a scoped namespace (issuer or collection code) plus value, an IRI or a confirmation; qualified display IDs or the submitter on collisions; two fixtures |
| 3 | Header history still calls 1.6.3 unreviewed and omits 1.6.4; the worked example's point-only record should note the Start/End submitter handoff | minor | True: `set_config.*.yaml` history sentence (not updated in 1.6.4); worked example section 1 | update the history sentence; one line in the example |

Route: the owner decides whether to run a further fix round. No item asks to change a pair, predicate or score.

## Owner decision and what was done (2026-12-10)

The owner approved a sixth fix round for all three items (answer "A"), followed by one diff review (round 14). After
round 14 the AI review loop stops, whatever it finds; remaining findings go to the human reviewer. Set 1.6.5,
protocol 1.7.4. No pair, predicate or score changed.

| # | Done in 1.6.5 |
|---|---|
| 1 | P5 defines the outcomes once: a new "Other event" case (a value documented as another event that is not a collection of this specimen or its material, e.g. a survey of the site or a founder's origin, goes nowhere and blocks nothing); the Default case needs no documented other or earlier value for the field, so an unlabelled value next to a documented earlier value is not the default; where the table sends a value to `original_*` and ERC000053 has no such field (habitat, elevation, Start/End), it goes nowhere and the ordinary field follows the table. P11, the 7 ordinary rows, M86–M89, both headers and the worked example point to these cases. R33's second line is explained as an "Other event" survey line. |
| 2 | P7 and M58–M60: identity needs the same namespace (an issuer, institution or collection code stated with the value, or a globally unique accession family such as INSDC sample accessions) and value, the same IRI or a confirmation; an equal `propertyID` label such as `catalogNumber` is not a namespace. Equal written identifiers for links not shown to be one specimen send the relationship to the submitter. Both headers aligned. New R35 (two `catalogNumber` 42 links from NHMUK and MNHN → submitter) and R36 (two links with one INSDC accession → "sibling and littermate of SAMEA7650002"). |
| 3 | Both headers: history says 1.6.3 was reviewed in round 12, 1.6.4 in round 13, 1.6.5 unreviewed at build time; `mapping_tool` names rounds 01–13. Worked example: the point-only record notes that Start/End values go to the submitter (P11). |
