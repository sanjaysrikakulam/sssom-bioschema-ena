You are an independent reviewer of a change to an agent skill. Do NOT edit any files.

The skill is `.claude/skills/sssom-crosswalk-mapping/` (SKILL.md, references/, assets/, scripts/, tests/). It guides
an AI agent to build an SSSOM crosswalk between two metadata schemas. The change is the uncommitted diff:
run `git diff -- .claude/skills/` to see it. The project's own rules are in `AGENTS.md` and
`protocol/conventions.md`; the project's current mapping is `mapping/curation.main.tsv` and
`mapping/curation.core.tsv` (set 1.4.2).

Check:
1. Code: `scripts/manifest.py` (new `add` command) and `scripts/fill_checklist.py` (`--dump`). Bugs, edge cases
   (paths, existing manifests with other columns, duplicate rows, encodings), and whether the new tests in
   `tests/test_manifest.py` and `tests/test_review_fixes.py` would fail without the change.
2. Rules: do the new rubric and SKILL.md rules contradict each other, the rest of the skill, AGENTS.md or
   protocol/conventions.md? In particular the new "selected values from generic carriers" rule, the 0.60 cap for
   project-written key conventions, the exactMatch/closeMatch check, and the paired-field rule.
3. Consistency with the current mapping: would any row in mapping/curation.*.tsv violate a new rule? List each.
4. Wording: is any new instruction ambiguous enough that an agent would apply it two ways? Give the sentence and a
   better one.
5. The rewritten `assets/set_config.template.yaml`: is it still a usable template (valid YAML, every key the
   builder needs, no leftover project-specific decision)?

Report a numbered list ranked critical / major / minor, each with file:line, the problem, evidence, and a fix.
End with "ship", "ship after fixes" or "rework".
