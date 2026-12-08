# Review record

Mapping: BioSchemas BioSample 0.2-DRAFT (with inherited Sample 0.3-DRAFT, BioChemEntity, Thing properties) → ENA
checklist ERC000053, plus a supplementary set for ENA sample-object core fields.

**Decision: provisional (1 of 2 independent reviewers).** The narrative guide asks for two independent reviewers.
So far one AI reviewer has reviewed the set in three rounds. No human has reviewed or curated it yet.

## Reviewer 1: AI model (Codex CLI 0.170.0, model gpt-6.2-sol), read-only

| Round | Date | Version reviewed | Report | Route proposed | Curator triage | Result |
|---|---|---|---|---|---|---|
| 01 | 2026-12-08 | mapping set 1.0.0, protocol 1.0 | `mapping-review-01-codex.md` | major | `mapping-review-01-triage.md` | protocol 1.1, set 1.1.0 |
| 02 | 2026-12-08 | mapping set 1.1.0, protocol 1.1 | `mapping-review-02-codex.md` | major (no critical) | `mapping-review-02-triage.md` | protocol 1.2, set 1.2.0 |
| 03 | 2026-12-08 | mapping set 1.2.0, protocol 1.2 | `mapping-review-03-codex.md` | major (no critical) | `mapping-review-03-triage.md` | protocol 1.3, set 1.3.0 |
| 04 | 2026-12-08 | mapping set 1.4.0, protocol 1.4 (owner's level-2 decision) | `mapping-review-04-codex.md` | major (no critical) | `mapping-review-04-triage.md` | protocol 1.4.1, set 1.4.1 (minor route, curator's call) |

Version 1.3.0 has not been reviewed after its fixes. 1.3.1 differs from 1.3.0 only by a header note on no-match rows (docs/learnings.md L9). The changes from 1.2.0 are listed in
`mapping-review-03-triage.md`.

Version 1.4.0 (protocol 1.4) applies the strictness level chosen by the use-case owner (level 2, P9) and the revised
event rule (P5). It is a protocol decision, not a fix round. Review round 04 covered it. Set 1.4.1 applies the round-04 triage (transfer
rules, P5 routing per value, the comparison tool); a short re-review of 1.4.0 → 1.4.1 is round 05. Comparisons:
`mapping/comparison/1.3.1_vs_1.4.1/` (strict → level 2, the full change) and `1.4.0_vs_1.4.1/` (review fixes).

Answers to the checklist's review questions (round 4, on 1.4.0, judged at level 2):

| Question | Answer | Reason |
|---|---|---|
| C5 Is the mapping in the agreed format? | yes | Both TSVs pass the pinned SSSOM 1.0.0 schema check and the project rules. |
| C6 Were all concepts mappable? | no | 40 source properties have no ERC000053 counterpart, and 17 target fields need submitter input. |
| C7 Were all mappings accurate? | no | Round 4 found transfer rules that could give wrong values (method text with only conditions, stage of a derived sample, earlier-origin routing). Fixed in 1.4.1; re-review is round 05. |
| C8 Is the use case addressable? | yes | The conditional crosswalk can guide ENA submissions, given submitter evidence and external lookups. |
| C9 Route | If no - minor changes needed -> update protocol | The reviewer proposed the major route. The curator (an AI agent) took the minor route as its own call (`mapping-review-04-triage.md`). Rounds 01–03 took the major route. |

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
