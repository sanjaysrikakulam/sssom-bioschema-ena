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

Version 1.3.0 has not been reviewed after its fixes. 1.3.1 differs from 1.3.0 only by a header note on no-match rows (docs/learnings.md L9). The changes from 1.2.0 are listed in
`mapping-review-03-triage.md`.

Version 1.4.0 (protocol 1.4) applies the strictness level chosen by the use-case owner (level 2, P9) and the revised
event rule (P5). It is a protocol decision, not a fix round. Review round 04 (`mapping-review-04-*`) covers it; until
that round is triaged here, 1.4.0 is unreviewed. Comparison with 1.3.1: `mapping/comparison/1.3.1_vs_1.4.0/`.

Answers to the checklist's review questions (round 3, on 1.2.0):

| Question | Answer | Reason |
|---|---|---|
| C5 Is the mapping in the agreed format? | yes | Both TSVs pass the pinned SSSOM 1.0.0 schema check and the project rules. |
| C6 Were all concepts mappable? | no | 40 source properties have no ERC000053 counterpart, and 15 target fields (17 in 1.3.0) need submitter input. |
| C7 Were all mappings accurate? | no | Round 3 still found rules that could give wrong values. The 1.3.0 fixes address them but are unreviewed. |
| C8 Is the use case addressable? | yes | The conditional crosswalk can guide ENA submissions, given submitter evidence and external lookups. |
| C9 Route | if no - major changes -> go to 'pre-mapping' and recreate protocol | Followed three times (protocol 1.1, 1.2, 1.3). |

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
