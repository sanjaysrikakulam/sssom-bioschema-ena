# Triage of review round 06 (Codex gpt-6.2-sol, read-only diff review of 1.4.2 → 1.4.3)

Report: `mapping-review-06-codex.md`. Prompt: `mapping-review-06-prompt.md`. Route proposed: minor changes (no
critical findings). Each finding was checked against the files before deciding. Owner rulings of this round
(project → project name exactMatch, anatomicalSystem → organism part broadMatch, P10) were not reopened by the
curator; disagreement with them is recorded for the owner. Fixes are in set 1.4.4, protocol 1.5.1
(`mapping/comparison/1.4.3_vs_1.4.4/`).

| # | Finding | Decision | Change |
|---|---|---|---|
| 1 (major) | P10's opening rule is broader than its exceptions: read literally, P5 guards, P7 precedence/joint checks and P9 validation would become relatedMatch triggers; `lookup` selectors; `additionalProperty` transport | **Accepted** (wording; no row changes: the reviewer found no row that breaks P10 and no project selector above 0.60) | P10 now applies only to conditions that select what the source property does not establish (kind, role or referent, event, kind of relation); confirmations, P5 guards, P7 rules and validation keep the predicate; `conditional` or `lookup`; `additionalProperty` transport stays external. Header note (13) aligned. Protocol 1.5.1. |
| 2 (major) | project → project name: the reviewer reads the ENA clause as a role selector (P10 → relatedMatch); exactMatch acceptable only as an explicit owner exception | **Accepted as documentation; predicate kept** (owner ruling Q5, 2026-12-09) | Comment states the level-2 reading as the owner's ruling and why `studyTitle` stays relatedMatch; transformation: all distinct verified sequencing projects are written, contradictory evidence about which project qualifies blocks the studyID/studyTitle fallbacks. **For the owner:** the reviewer's role-selector reading stays open. |
| 3 (minor) | Worked example: evidence for collecting affiliation, habitat, stage; P6 alias exception; "BioSchemas has only one dateCollected" | **Accepted** | Evidence notes added (affiliation at collection, habitat of this sampling; stage already stated); alias line names the P6 exception; the dateCollected sentence now says this record supplies one value. |
| 4 (minor) | `mapping_date` 2026-12-08 on rows asserted 2026-12-09; project history wrong (1.0.0 was closeMatch) | **Accepted** | `mapping_date: 2026-12-09` in both set configs; history corrected ("closeMatch in 1.0.0, relatedMatch in 1.1.0–1.4.2"). |
| row note | developmentalStage → lifestage: apply the 23-value check to stages derived from QuantitativeValue; conflicting stages/ages to the submitter | **Accepted** | Transformation extended. |

The report's file links were rewritten from absolute local paths to repo-relative links; no other text changed.
