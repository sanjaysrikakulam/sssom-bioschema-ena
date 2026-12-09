# review/

## What this folder is
The reviews of the mapping (and of the plan and the design behind it), and what was done about each finding.
**The reviewer so far is an AI model (OpenAI Codex), not a person.** The review decision is therefore
"provisional (1 of 2)": the GBH2026 guide asks for two independent reviewers.

A **round** is one review of one version. **Triage** means going through each finding and answering it: accepted
(and fixed), or rejected with a reason.

## What's inside
| File | What it is | How to read it / what to expect |
|---|---|---|
| `review_record.md` | The overall decision, one table row per review round, and next steps. | **Read first.** The table shows each round's version, route proposed, and the result. |
| `mapping-review-NN-prompt.md` | What the reviewer was asked in round NN (01 to 05). | Short text. Shows the reviewer got files to read, not our conclusions. |
| `mapping-review-NN-codex.md` | The reviewer's report for round NN. | An AI's review, not a person's. Findings are ranked (critical, major, minor). |
| `mapping-review-NN-triage.md` | Our answer to each finding of round NN: accepted, or rejected with a reason, and what changed. | Usually a table. Read it with the report. |
| `design-review-codex.md`, `design-review-triage.md`, `plan-review-codex.md`, `plan-review-triage.md` | The same pair (report, triage) for the design and the plan made before mapping started. | These are git-ignored working documents (see `.gitignore`), so they are missing in a clone of the repository. |
| `web-research-notes.md` | Notes from web research on tools and correctness, with the action taken. | A table: finding, source, action. |

The review of the skill (not the mapping) is in `../skill-eval/blind-test/skill-review-01-triage.md`.

## Start here
1. Read `review_record.md`.
2. Pick one round and read its `-triage.md`, then the matching `-codex.md` for detail.

## See also
[mapping/](../mapping/README.md), [docs/learnings.md](../docs/learnings.md), [skill review 01 triage](../skill-eval/blind-test/skill-review-01-triage.md)
