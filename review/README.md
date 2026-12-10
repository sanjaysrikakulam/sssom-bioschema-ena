# review/

## What this folder is
The reviews of the mapping (and of the plan and design behind it), and what was done about each finding.
**So far there has been one independent reviewer (OpenAI Codex); no person has reviewed it yet.** The GBH2026 guide asks for two
independent reviewers, so the review decision is "provisional (1 of 2)".

A **round** is one review of one version, or of the diff between two versions. **Triage** means answering each
finding: accepted (and fixed), or rejected with a reason. Every round, with its version and whether it was a diff
review, is listed in [review_record.md](review_record.md). Round 14 (a diff review of 1.6.5) was the last Codex
round, by project decision. When the rows were limited to keys, not values, findings 1, 2 and 4 moved to the open items in [docs/converter-notes.md](../docs/converter-notes.md). Sets 1.7.0 (protocol
1.8.0), 1.7.1 (protocol 1.8.1, `tolid` only from `alternateIdentifier`) and 1.7.2 (the `tolid`
row's `combination` set to `alone`) are unreviewed; the human reviewer is next (`mapping-review-14-triage.md`).

## What's inside
| File | What it is | How to read it |
|---|---|---|
| `review_record.md` | The overall decision, one table row per round, and what the human reviewer should do. | **Read first.** The table gives each round's version, the route the reviewer proposed, and the result. |
| `mapping-review-NN-prompt.md` (NN = round number) | What the reviewer was asked in round NN. | Short. Shows that the reviewer got files to read, not our conclusions. |
| `mapping-review-NN-codex.md` | The reviewer's report for round NN. | Findings ranked critical, major or minor. |
| `mapping-review-NN-triage.md` | Our answer to each finding of round NN, and what changed. | Usually a table. Read it next to the report. |
| `design-review-*.md`, `plan-review-*.md` | The same kind of files for the design and the plan made before mapping started. | Git-ignored working documents (see `../.gitignore`): they exist only in the original working copy, not in a clone. The same holds for the `docs/superpowers/` design and plan that some early reports and prompts link to. |
| `web-research-notes.md` | Web research on tools and correctness, with the action taken. | One table: finding, source, action. |

The reviews of the skill itself are in `../skill-eval/blind-test/skill-review-NN-*.md`.

## Start here
1. Read `review_record.md`.
2. Pick one round and read its `-triage.md`, then the matching `-codex.md` for detail.

## See also
[mapping/comparison/](../mapping/comparison/README.md) (what each round changed), [docs/learnings.md](../docs/learnings.md)
