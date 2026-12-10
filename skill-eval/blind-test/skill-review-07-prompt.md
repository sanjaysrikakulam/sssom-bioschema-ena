You are an independent reviewer of a change to an agent skill (review 07). Do NOT edit any files; read only. Write your
report as your final answer.

Context: the skill `.claude/skills/sssom-crosswalk-mapping/` guides an AI agent to build an SSSOM crosswalk. The skill
must stay generic (any source schema, any target checklist); its text must not give away decisions of this
repository's reference. Blind agents get the skill and `skill-eval/blind-test/BRIEF.md`, never the reference.

This round is meant to be a readability fix with no change to any rule, plus two small code/test changes. The full
change since the skill version used in blind-test iteration 5 is `skill-eval/blind-test/skill-review-07-diff.patch`
(a = iteration-5 skill, b = current files). The intended changes:
- SKILL.md: commands use `$S` (the skill's scripts folder) instead of a bare `scripts/` path, as process.md already does;
  a pointer to a short term list; "Report the counts" wording.
- The note on checklist cell Pre-mapping C18 is explained (SKILL.md, process.md, rubric).
- Rubric: a term list (referent, carrier, selector, guard, disposition) at the top; one duplicated sentence on the
  0.60 cap in "Conditional rows" replaced by a pointer to "Decide each row", steps 4 and 6.
- provenance_rules.md: a source for the sssom-py claim.
- checklist_questions.md: a table that a paragraph split in two is joined again.
- scripts/coverage_report.py: singular/plural in the "No-match rows" line, with a new test
  (tests/test_coverage_report.py).
- tests/test_compare_sets.py: sample data changed (a date field renamed to a neutral field name).

Check:
1. Does any change alter a rule, a threshold or a decision an agent would take? Quote it. A readability change must
   not change behaviour.
2. Are the five term definitions correct and consistent with how the rubric and SKILL.md use the terms elsewhere?
   Quote any use that contradicts a definition.
3. Is `$S` defined before first use in SKILL.md, and do all commands in SKILL.md now run from a project root?
4. Is the sssom-py claim supported by the cited source (`.venv/lib/python3.12/site-packages/sssom/constants.py`)?
5. Leaks: does any changed text give away a pair, predicate or transfer path of
   `mapping/versions/1.6.3/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv`? Quote it.
6. The code and tests: correct, and does the test fail without the fix?
Report a numbered list ranked critical / major / minor, each with file:line, the problem, evidence, and a fix.
End with "ship", "ship after fixes" or "rework".
