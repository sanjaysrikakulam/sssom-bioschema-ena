# Triage of review round 07 (Codex gpt-6.2-sol, read-only diff review of 1.4.3 → 1.4.4)

Report: `mapping-review-07-codex.md`. Prompt: `mapping-review-07-prompt.md`. Route proposed: minor changes (no
critical findings). Fixes are in set 1.4.5, protocol 1.5.2 (`mapping/comparison/1.4.4_vs_1.4.5/`). This was the
second fix round in this chain; by the project's review rule (at most two fix rounds), further findings on 1.4.5 go to
the use-case owner instead of another fix round. No pair and no predicate changed in 1.4.4 or 1.4.5.

| # | Finding | Decision | Change |
|---|---|---|---|
| 1 (major) | P9 and P10 can yield different predicates for one row (e.g. the lifestage referent check: confirmation or selector?) | **Accepted** | P10 states which rule decides: P9 decides the predicate from the definitions; P10 applies only when the definitions alone give no counterpart (generic identifier or relation, or a definition that fits only some kinds, roles or events). The lifestage check and the owner's project reading are classified there as confirmations. Header note (13) aligned. |
| 2 (minor) | Alias exception not stated in P6 and the headers; worked-example evidence for affiliation, habitat, alias | **Accepted** | P6 and header note (9) state the exception (a value the submitter designates for a target); the example labels the affiliation and the alias designation as assumptions and uses the P5 default for habitat. |
| 3a (minor) | `mapping_tool` lists rounds 01-05; README still names 1.4.2 | **Accepted** | `mapping_tool` names rounds 01-07; README is updated with the other docs. |
| 3b (minor) | The set-level `mapping_date` redates unchanged rows | **Rejected, with reason** | `mapping_date` is set at set level in this project: each set version is asserted as a whole on its date, and earlier dates stay in the frozen snapshots of earlier versions. Row-level dates would add no evidence the snapshots do not already hold. |

The report's file links were rewritten from absolute local paths to repo-relative links; no other text changed.
