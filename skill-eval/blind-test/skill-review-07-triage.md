# Skill review 07: triage

Review: [skill-review-07-codex.md](skill-review-07-codex.md) (Codex, read-only; prompt
[skill-review-07-prompt.md](skill-review-07-prompt.md); diff reviewed:
[skill-review-07-diff.patch](skill-review-07-diff.patch), iteration-5 skill → this round). Run 2026-12-10. Verdict:
**ship after fixes**. The reviewer confirmed the sssom-py citation (0.4.23, `NEW_ENUM_VALUES` and `enforce_version`),
found no leak of a reference pair, predicate or transfer path, and found the checklist table repair, the "Report the
counts" wording and the neutral comparison fixtures behaviour-neutral.

The report's links were rewritten from absolute local paths to `../../` links; no other text changed.

This round is the skill fix round the owner approved on 2026-12-10 (answer 3A). The six findings concern the round's
own edits, so they were fixed in the same round. The audit finding "long rubric bullets" was not taken up: shortening
them would rewrite rule text, which this readability round avoids.

| # | Finding | Rank | Checked | Decision and fix |
|---|---|---|---|---|
| 1 | The new term "selector … makes the row conditional" contradicts "Dispositions" (`lookup` also for a selector row) | major | True | accepted: a selector supplies meaning the source definition lacks; asserting it is the owner's choice (step 3); its label follows "Dispositions" |
| 2 | The new term "guard" (only confirms) conflicts with predicate test 1 ("established … by a guard the record or the submitter can satisfy") | major | True: test 1 uses "guard" for selecting checks too | accepted, fixed in the definition (not in test 1, to keep the rule text): a guard is a check the record or the submitter can satisfy; it confirms when the definitions already map the value, and acts as a selector when it supplies missing meaning |
| 3 | The new test read this repository's mapping (fails in a blind run with no mapping yet) and covered only one singular branch | major | True | accepted: the line is now built by `coverage_report.no_match_line(n_src, n_tgt)`; the test checks counts 0, 1 and 2 on both sides with no project files. Seen failing first (`AttributeError`), then 113 tests OK; the generated `mapping/coverage_report.md` is byte-identical |
| 4 | `S=<skill dir>/scripts` cannot be pasted; `$S` unquoted; validate, snapshot and compare examples still use bare script names; `sssom validate` ignores where sssom-py was found | minor | True | accepted: a copyable example assignment, `"$S/…"` quoted in every SKILL.md command, and the sssom command that passed the pre-mapping check |
| 5 | The shortened cap pointer in "Conditional rows" drops the cap's condition | minor | True | accepted: the pointer now says only "steps 4 and 6" |
| 6 | The C18 gloss attributes strictness to the workbook question | minor | True: C18 is the dropdown for the semantic terms used; the skill records strictness in its note | accepted in all three files: "C18 is the dropdown for the semantic terms used between source and target; its note records the agreed strictness level" |

After the fixes: skill tests 113 OK, leak check exit 0, `bash reproduce.sh` all checks passed. The fixes themselves
were not re-reviewed (the review asked for these changes; a re-review is optional).
