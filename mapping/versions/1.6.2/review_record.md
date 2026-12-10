# Review record

Mapping: BioSchemas BioSample 0.2-DRAFT (with inherited Sample 0.3-DRAFT, BioChemEntity, Thing properties) → ENA
checklist ERC000053, plus a supplementary set for ENA sample-object core fields.

**Decision: provisional (1 of 2 independent reviewers).** The narrative guide asks for two independent reviewers.
So far one AI reviewer has reviewed the set in ten rounds (01–10; 06, 07, 09 and 10 were diff reviews). No human has reviewed or curated it yet.

## Reviewer 1: AI model (Codex CLI 0.170.0, model gpt-6.2-sol), read-only

| Round | Date | Version reviewed | Report | Route proposed | Curator triage | Result |
|---|---|---|---|---|---|---|
| 01 | 2026-12-08 | mapping set 1.0.0, protocol 1.0 | `mapping-review-01-codex.md` | major | `mapping-review-01-triage.md` | protocol 1.1, set 1.1.0 |
| 02 | 2026-12-08 | mapping set 1.1.0, protocol 1.1 | `mapping-review-02-codex.md` | major (no critical) | `mapping-review-02-triage.md` | protocol 1.2, set 1.2.0 |
| 03 | 2026-12-08 | mapping set 1.2.0, protocol 1.2 | `mapping-review-03-codex.md` | major (no critical) | `mapping-review-03-triage.md` | protocol 1.3, set 1.3.0 |
| 04 | 2026-12-08 | mapping set 1.4.0, protocol 1.4 (owner's level-2 decision) | `mapping-review-04-codex.md` | major (no critical) | `mapping-review-04-triage.md` | protocol 1.4.1, set 1.4.1 (minor route, curator's call) |
| 05 | 2026-12-08 | mapping set 1.4.1, protocol 1.4.1 (re-review of round-04 fixes) | `mapping-review-05-codex.md` | major (no critical) | `mapping-review-05-triage.md` | protocol 1.4.2, set 1.4.2 (minor route, curator's call; conservative options for the owner to confirm) |
| 06 | 2026-12-09 | diff 1.4.2 → 1.4.3, protocol 1.5 (owner decisions: two predicates, P10 conditional rows) | `mapping-review-06-codex.md` | minor (no critical) | `mapping-review-06-triage.md` | protocol 1.5.1, set 1.4.4 (minor route) |
| 07 | 2026-12-09 | diff 1.4.3 → 1.4.4, protocol 1.5.1 (re-review of round-06 fixes) | `mapping-review-07-codex.md` | minor (no critical) | `mapping-review-07-triage.md` | protocol 1.5.2, set 1.4.5 (minor route; second and last fix round, further findings go to the owner) |
| 08 | 2026-12-09 | mapping set 1.5.0, protocol 1.6.0 (owner decisions after the curated-sheet comparison) | `mapping-review-08-codex.md` | major (no critical) | `mapping-review-08-triage.md` | protocol 1.6.1, set 1.5.1 (owner decisions 43A, 44A, 45A and curator fixes; fix round 1 of 2; Q42 open) |
| 09 | 2026-12-09 | diff 1.5.0 → 1.5.1, protocol 1.6.1 (re-review of round-08 fixes) | `mapping-review-09-codex.md` | major (no critical) | `mapping-review-09-triage.md` | protocol 1.6.2, set 1.5.2 (curator fixes; fix round 2 of 2, further findings go to the owner; Q42 and Q46 open) |
| 10 | 2026-12-09 | diff 1.5.1 → 1.5.2 → 1.6.0, protocols 1.6.2 and 1.7.0 (re-review of round-09 fixes; owner decisions Q42-A, Q46-A) | `mapping-review-10-codex.md` | major (no critical) | `mapping-review-10-triage.md` | protocol 1.7.1, set 1.6.1 (third fix round, approved by the owner) |

The Codex reports linked to files by absolute local paths. After the reviews, those links were rewritten to
repo-relative links (`../sources/...`). No other text in the reports was changed.

Version 1.3.0 has not been reviewed after its fixes. 1.3.1 differs from 1.3.0 only by a header note on no-match rows (docs/learnings.md L9). The changes from 1.2.0 are listed in
`mapping-review-03-triage.md`.

Version 1.4.0 (protocol 1.4) applies the strictness level chosen by the use-case owner (level 2, P9) and the revised
event rule (P5). It is a protocol decision, not a fix round. Review round 04 covered it, and 1.4.1 applied that triage. Round 05
re-reviewed 1.4.1, and 1.4.2 applies that triage. **1.4.2 is unreviewed.** Version 1.4.3 (protocol 1.5) applies three decisions of the use-case owner
(2026-12-09): project → project name exactMatch, anatomicalSystem → organism part broadMatch, and P10 conditional rows.
Round 06 reviewed the diff 1.4.2 → 1.4.3; 1.4.4 (protocol 1.5.1) applies that triage. Round 07 re-reviewed 1.4.4;
1.4.5 (protocol 1.5.2) applies that triage. **1.4.5 is unreviewed.** No pair or predicate changed after 1.4.3. The
next full review should be the human reviewer's. Version **1.5.0** (protocol 1.6.0, 2026-12-09) applies the use-case
owner's decisions after comparing with the curated sheet: the P9 ordered predicate tests, generic roles and
relations with confirming guards, start/end positions from a GeoShape line, and the `itemLocation` ruling (15 new
rows, 26 predicate changes). Round 08 reviewed 1.5.0 (route: major, no critical); 1.5.1 (protocol 1.6.1) applies the owner's answers to the
review's questions (43A, 44A, 45A) and the curator fixes. The SKOS reading of component and typed-identifier
predicates (Q42) is open, so those predicates are provisional. Round 09 re-reviewed 1.5.1 (route: major, no critical; the four major findings were inconsistencies between the protocol text and the rows); 1.5.2 (protocol 1.6.2) applies that triage and is the second and last fix round of this cycle. Version **1.6.0** (protocol 1.7.0) applies the use-case owner's decisions Q42-A and Q46-A (2026-12-09, to be revisited if needed): components and typed identifiers become narrowMatch (16 rows), and the Start/End rows stay narrowMatch. Round 10 re-reviewed 1.5.2 and 1.6.0 (route: major, no critical); the owner approved a third fix round, and **1.6.1** (protocol 1.7.1) applies that triage. **1.6.2** adds the test records (`mapping/test_records.tsv`) and changes no row. **1.6.1 and 1.6.2 are unreviewed.** Comparisons are in `mapping/comparison/`:
- `1.3.1_vs_1.4.2/`: strict → level 2, the full change;
- `1.3.1_vs_1.4.0/`, `1.4.0_vs_1.4.1/` and `1.4.1_vs_1.4.2/`: the steps;
- `1.4.2_vs_1.4.3/` to `1.6.1_vs_1.6.2/`: one folder per later version.

Answers to the checklist's review questions (round 5, on 1.4.1, judged at level 2):

| Question | Answer | Reason |
|---|---|---|
| C5 Is the mapping in the agreed format? | yes | Both TSVs pass the pinned SSSOM 1.0.0 schema check and the project rules. |
| C6 Were all concepts mappable? | no | 40 source properties have no ERC000053 counterpart, and 17 target fields need submitter input. |
| C7 Were all mappings accurate? | no | Rounds 4–5 found transfer rules that could give wrong values (event and specimen routing, shortened dates, stage and name guards). Fixed in 1.4.1 and 1.4.2; 1.4.2 is unreviewed. |
| C8 Is the use case addressable? | yes | The conditional crosswalk can guide ENA submissions, given submitter evidence and external lookups. |
| C9 Route | If no - minor changes needed -> update protocol | In rounds 04 and 05 the reviewer proposed the major route. The curator (an AI agent) took the minor route as its own call, choosing the conservative rules (`mapping-review-0{4,5}-triage.md`). Rounds 01–03 took the major route. |

## Reviewer 2: human (pending)

Not done. To be named by the participant. What the human reviewer should do:
1. Read `protocol/use_case.md`, `protocol/conventions.md` and `mapping/coverage_report.md`.
2. Check the rows of `mapping/versions/<latest>/curation.main.tsv` and `curation.core.tsv` against the source
   definitions, using `.claude/skills/sssom-crosswalk-mapping/references/adversarial_review_prompt.md` as the
   checklist.
3. Record the answers C5–C9 here and on the Review sheet.
If a human curator checks and corrects every row, `build_sssom.py --promote` can set
`semapv:ManualMappingCuration`, author_id and reviewer_id (protocol P8). Until then the rows stay
`semapv:UnspecifiedMatching` with no author or reviewer.
