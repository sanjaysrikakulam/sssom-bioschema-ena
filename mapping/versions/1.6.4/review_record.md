# Review record

Mapping: BioSchemas BioSample 0.2-DRAFT (with inherited Sample 0.3-DRAFT, BioChemEntity, Thing properties) → ENA
checklist ERC000053, plus a supplementary set for ENA sample-object core fields.

**Decision: provisional (1 of 2 independent reviewers).** The narrative guide asks for two independent reviewers.
So far one AI reviewer has reviewed the set in twelve rounds (01–12; 06, 07 and 09–12 were diff reviews). No human has reviewed or curated it yet.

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
| 11 | 2026-12-10 | diff 1.6.0 → 1.6.1 → 1.6.2, protocol 1.7.1 (re-review of the round-10 fixes; test records) | `mapping-review-11-codex.md` | major (no critical) | `mapping-review-11-triage.md` | protocol 1.7.2, set 1.6.3 (fourth fix round, approved by the owner) |
| 12 | 2026-12-10 | diff 1.6.2 → 1.6.3, protocol 1.7.2 (re-review of the round-11 fixes) | `mapping-review-12-codex.md` | major (no critical) | `mapping-review-12-triage.md` | protocol 1.7.3, set 1.6.4 (fifth fix round, approved by the owner) |

The Codex reports linked to files by absolute local paths. After the reviews, those links were rewritten to
repo-relative links (`../sources/...`). No other text in the reports changed.

### Versions and their review state
Each step is in `mapping/comparison/` (see its README); `1.3.1_vs_1.4.2/` shows the whole move from the strict level to level 2.

- **1.3.0, 1.3.1** (protocol 1.3): fixes from round 03 (listed in `mapping-review-03-triage.md`). 1.3.1 only adds a
  header note on no-match rows (`docs/learnings.md` L9). Unreviewed.
- **1.4.0** (protocol 1.4): the strictness level chosen by the use-case owner (level 2, P9) and the revised event
  rule (P5). A protocol decision, not a fix round. Round 04 reviewed it and 1.4.1 applies that triage; round 05
  re-reviewed 1.4.1 and 1.4.2 applies that triage. **1.4.2 is unreviewed.**
- **1.4.3** (protocol 1.5): three owner decisions (2026-12-09): project → project name exactMatch, anatomicalSystem →
  organism part broadMatch, and P10 conditional rows. Round 06 reviewed the diff 1.4.2 → 1.4.3 and 1.4.4 applies
  that triage; round 07 re-reviewed 1.4.4 and 1.4.5 applies that triage. **1.4.5 is unreviewed.** 1.4.4 and 1.4.5
  change no pair or predicate.
- **1.5.0** (protocol 1.6.0): the owner's decisions after comparing with the curated sheet: the P9 ordered
  predicate tests, generic roles and relations with confirming guards, start/end positions from a GeoShape line,
  and the `itemLocation` ruling (15 new rows, 26 predicate changes). Round 08 reviewed it; 1.5.1 applies the
  owner's answers (43A, 44A, 45A) and the curator fixes. Round 09 re-reviewed 1.5.1 (its four major findings were
  places where the protocol text and the rows disagreed); 1.5.2 applies that triage, the second and last fix round
  of this cycle.
- **1.6.0** (protocol 1.7.0): the owner's decisions Q42-A and Q46-A (2026-12-09, may be revisited): components and
  typed identifiers become narrowMatch (16 rows), and the Start/End rows stay narrowMatch. Round 10 reviewed 1.5.2
  and 1.6.0; the owner approved a third fix round, and 1.6.1 (protocol 1.7.1) applies that triage.
- **1.6.2**: adds the test records (`mapping/test_records.tsv`) and changes no row. Round 11 (2026-12-10) reviewed
  1.6.1 and 1.6.2 (major, no critical finding).
- **1.6.3** (protocol 1.7.2): applies the round-11 triage in a fourth fix round approved by the owner (2026-12-10):
  events are classified before conflicts are checked, relationship kinds and clause order are fixed, the identifier
  label contract is written, an unconfirmed line order goes to the submitter, and the test records gain R25–R32 and
  two exclusion lines. No pair or predicate changes. Round 12 (2026-12-10) reviewed it (major, no critical
  finding: event routing between P5 and P11, specimen identity in P7).
- **1.6.4** (protocol 1.7.3): applies the round-12 triage in a fifth fix round approved by the owner (2026-12-10):
  P5 classification comes before P11's line count and before asking for the ordinary value, specimen identity
  needs the same scheme or issuer and value, the same IRI or a confirmation, converted elevations keep the exact
  product, the headers name the excluded relationship roles and review rounds 01–12, and the ENVO label and the
  NCBI biocollections code lists are pinned in `sources/`. Test records R33 and R34 added. No pair or predicate
  changes. **1.6.4 is unreviewed.**

The next full review should be the human reviewer's.

The relationship example "sibling and voucher of X", noted by the owner on 2026-12-10, was removed in 1.6.3 (round
11, finding 2): roles with their own ERC000053 field are no longer written into `relationship`.

Answers to the checklist's review questions (round 12, on 1.6.3, judged at level 2; counts from 1.6.4;
the same answers are on the Review sheet via `protocol/checklist_answers.yaml`):

| Question | Answer | Reason |
|---|---|---|
| C5 Is the mapping in the agreed format? | yes | Both TSVs pass the pinned SSSOM 1.0.0 schema check and the project rules. |
| C6 Were all concepts mappable? | no | 37 source properties have no ERC000053 counterpart; 1 target field (depth) has no source, and 41 have conditional rows that need evidence or the submitter's confirmation. |
| C7 Were all mappings accurate? | no | Every round found transfer rules that could give wrong values. Round 11 (major, no critical finding) found that event routing, relationship output and the identifier evidence in some test records can still give divergent values in 1.6.1 and 1.6.2 (`mapping-review-11-triage.md`); 1.6.3 fixes them in a fourth fix round the owner approved. Round 12 (major, no critical) found P5/P11 routing of paired values and specimen identity still open (`mapping-review-12-triage.md`); 1.6.4 fixes them in a fifth fix round the owner approved, and is unreviewed. |
| C8 Is the use case addressable? | yes | The conditional crosswalk can guide ENA submissions, given submitter evidence and external lookups. |
| C9 Route | If no - minor changes needed -> update protocol | The answer gives the route taken after the latest round (round 12: fix round 1.6.4, protocol 1.7.3, approved by the owner), not the reviewer's proposal (major). Rounds 01–03: major route. Rounds 04–05: the reviewer proposed the major route; the curator (an AI agent) took the minor route as its own call, choosing the conservative rules (`mapping-review-0{4,5}-triage.md`); the owner should confirm these choices. Rounds 06–07: minor route. Rounds 08–10: the reviewer proposed the major route; owner decisions and curator fixes updated the protocol to 1.6.1, 1.6.2 and 1.7.1. Round 11: major route proposed; the owner approved a fourth fix round (1.6.3, protocol 1.7.2). Round 12: major route proposed; the owner approved a fifth fix round (1.6.4, protocol 1.7.3). |

## Reviewer 2: human (pending)

Not done. To be named by the participant. What the human reviewer should do:
1. Read `protocol/use_case.md`, `protocol/conventions.md` and `mapping/coverage_report.md`.
2. Check the rows of `mapping/versions/<latest>/curation.main.tsv` and `curation.core.tsv` against the source
   definitions, using `.claude/skills/sssom-crosswalk-mapping/references/adversarial_review_prompt.md` as the
   checklist.
   Check `mapping/versions/<latest>/test_records.tsv` too: each expected value (or `NONE` with its reason) must
   follow from the rows.
3. Record the answers C5–C9 here and on the Review sheet.
If a human curator checks and corrects every row, `build_sssom.py --promote` can set
`semapv:ManualMappingCuration`, author_id and reviewer_id (protocol P8). Until then the rows stay
`semapv:UnspecifiedMatching` with no author or reviewer.
