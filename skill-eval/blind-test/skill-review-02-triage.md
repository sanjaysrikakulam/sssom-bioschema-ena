# Skill review 02: triage

Review: [skill-review-02-codex.md](skill-review-02-codex.md) (Codex, read-only; prompt in
[skill-review-02-prompt.md](skill-review-02-prompt.md)). Verdict: **rework**. Each finding was checked against the
files before deciding. Content fixes go through the isolated author (sandboxed, sees only the training rows), not the
lead: fix round 1 of at most 2; after that the owner decides.

| # | Finding | Decision | Reason / action |
|---|---|---|---|
| 1 | Critical: rubric example "`creator` → `affiliation` (another part of the Person)" paraphrases a held-out pair | **accept** | Checked: the example was already in the skill used for iterations 1–3 (in HEAD), so those runs saw it too. Replace with a component example from another family (author task A1). Note in BENCHMARK.md as a limit for the earlier iterations. |
| 2 | Worked guard example (edition date / original publication date, 0.80 / 0.60) mirrors two training rows | **accept** | New text from this round. Replace with separate guard and selector examples of another shape, no scores on the guard (A2). |
| 3a | "Series title doubling as programme name" mirrors a training row | **accept** | A3. |
| 3b | "Part of / has part / related to / same as" + "registered identifiers, one combined text" mirrors training rows | **accept** | Keep the role test, drop the list and the two output forms (A4). |
| 3c | "Stage or state at the time the target means" mirrors a training guard | **accept** | Drop the example, keep the rule (A5). |
| 4 | Owner question on conditional rows reads two ways (every `conditional` row vs only selectors) | **accept** | One sentence in SKILL.md, process.md, review prompt, rubric (C). BRIEF.md decision 5 is the owner's verbatim text (Q8/Q10) and stays; it already scopes the rule to selectors. |
| 5 | Ordered questions can fix a predicate before scope/subsumption/component checks; five reference rows could flip | **accept** | One decision path: referent, scope, component → predicate by level (incl. broad/narrow) → confirm vs select (B). |
| 6 | External pass can add unsupported rows, turn `gap` into `external`, leave contradictory no-match rows | **accept** | Replacement text as proposed, plus the carrier transport exception (D). |
| 7a | `lookup` vs `conditional` precedence unclear | **accept** | E1. |
| 7b | 0.60 cap reads as covering all project-specific handling | **accept** | E2 in the skill. AGENTS.md already scopes the cap to "a row that depends on a convention this project writes (e.g. a `propertyID` label)"; reworded there to "a selector convention" by the lead (rule text, not mapping content). |
| 7c | Component score vs event score; "source object" excluded categorically | **accept** | E3: event evidence limits the component's score; routing follows the target definition and recorded project rules. |
| 8a | BRIEF.md "(P9)" names a rule the blind agent cannot see | **defer to owner** | The sentence is the owner's verbatim choice (Q10 A). The rubric carries the substance. Raised with the owner before iteration 4 results are discussed; not changed. |
| 8b | BRIEF.md stopping point ("up to and including snapshot") vs workbook | **reject** | Unchanged since iteration 1; all earlier runs produced the workbook. Changing it now would make iteration 4 less comparable with 1–3. |
| 9a | Leak check covers the skill only, not BRIEF.md | **accept (manual)** | The BRIEF.md diff (decision 5) was read by hand and by this review; no pair named. Automating it is a follow-up. |
| 9b | Held-out original-coordinate rows share a decision family with training location rows; group families in the split | **reject** | The split was fixed (seed 20261209) before any skill text was written; regrouping now would be chosen after seeing the skill. Stated as a limit of the held-out claim in BENCHMARK.md. |

After the author's fix round: port with a rules/format check, run the skill tests and the leak check
(`bash reproduce.sh`), then a short Codex re-review of the change between the two skill versions.
