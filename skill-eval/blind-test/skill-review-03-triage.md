# Skill review 03 (re-review of fix round 1): triage

Review: [skill-review-03-codex.md](skill-review-03-codex.md) (Codex, read-only; prompt in
[skill-review-03-prompt.md](skill-review-03-prompt.md)). Verdict: **rework**. Fixed per the reviewer: findings 2, 3a,
3c, 7b, 9a of review 02 (items 7, 9, 10 here). Fix round 2 of 2 goes through the isolated author (`TASK4`);
after it, remaining findings go to the owner.

| # | Finding | Decision | Reason / action |
|---|---|---|---|
| 1 | Critical: new paraphrase leak for the held-out original-coordinate rows ("the material the item came from may count", "scores as the event row, not 0.80", "latitude and longitude from one point") | **accept** | Checked. The first two phrases came from the lead's own instructions to the author (TASK3 E3), written from review 02's finding 7c, which named held-out rows: the lead carried reference content into the brief. The third phrase was already in the skill used for iterations 1–3 (HEAD). Fix: drop the examples, keep the rules; non-geographic `joint` example (TASK4 F1). Lesson recorded: instructions to the isolated author must be written without looking at the reference rows a finding cites. |
| 2 | Decision path still leaves choices open: referent "no row" stop, "lists kinds the other lacks", mixed definitions; five reference rows could flip under literal readings | **accept in part** | Accept the three wording fixes, plus "event wording in a source definition does not by itself make another event" (F2). Reject encoding the owner-specific readings (`project` → `project name` exactMatch, `developmentalStage` → `lifestage` closeMatch) into the blind skill: they are owner rulings recorded in `protocol/conventions.md` P10; iteration 4 reports will name them where a model differs. |
| 3 | Selectors have two disposition rules; `lookup` can be overridden; "builder accepts one decision per target" is wrong | **accept** | Checked against `build_sssom.py` (several positive rows per target are allowed; no-match next to positive is rejected). F3. |
| 4 | External pass: "unless the owner opted in to a key convention" can promote transport into a mapping | **accept** | F4. |
| 5 | Event routing: earlier-event output not tied to owner choice and target eligibility; "Without that, the value goes to the ordinary field" | **accept** | F5. |
| 6 | BENCHMARK.md lacks the note that iterations 1–3 saw the old affiliation example | **accept** | Done in the documentation step (Task 14), together with the `joint` coordinate example from item 1. |
| 7 | Worked-date pair and role-title analogy | fixed | — |
| 8 | "linked work → translated from" still paraphrases a training relation row (origin/derivation) | **accept** | F6: a link whose target role is not origin or derivation. |
| 9 | Stage example and score cap | fixed | — |
| 10 | Brief passed manual leak review; "(P9)" still with the owner | noted | Owner item. |
