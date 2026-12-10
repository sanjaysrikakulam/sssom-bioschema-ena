You are an independent reviewer of a change to an agent skill. Do NOT edit any files.

The skill is `.claude/skills/sssom-crosswalk-mapping/` (SKILL.md, references/, assets/, scripts/, tests/). It guides
an AI agent to build an SSSOM crosswalk between two metadata schemas. The change is the uncommitted diff:
run `git diff -- .claude/skills/` to see it. The skill will be given to other AI agents in a blind test: they get
the skill, `skill-eval/blind-test/BRIEF.md` (also changed: `git diff -- skill-eval/blind-test/BRIEF.md`) and the
source files, never this repository's mapping.

The project's own rules are in `AGENTS.md` (changed: `git diff -- AGENTS.md`) and `protocol/conventions.md`. The
reference answer the blind agents are scored against is
`mapping/versions/1.4.3/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` (curation in
`mapping/versions/1.4.3/`). `skill-eval/blind-test/split.tsv` splits the reference's positive pairs into a
`train` half and a `heldout` half. The skill change was written from the train half only; the held-out half
measures whether the skill generalises. `skill-eval/blind-test/leak_check.py` (with `leak_allow.tsv`) is the
automated check for literal leaks.

Check:
1. Leaks, held-out pairs first. Does any passage in the skill diff or the BRIEF.md diff give away a reference
   decision: a subject-object pair, a predicate or score for a named pair, a condition that only fits one
   reference row, or the same decision reworded with other names (a paraphrase whose structure maps one-to-one onto
   a reference row)? For each, quote the passage, name the reference row and its split half, and say whether it is
   a literal or a paraphrased leak. General rules that many rows follow are not leaks; say why you judged each
   borderline case either way.
2. Rules: do the new rules contradict each other, the rest of the skill, AGENTS.md or protocol/conventions.md?
   In particular: the owner question on conditional rows (assert or external), "Definitions first: does a
   condition select or confirm?", the ordered questions per row, the external pass, dispositions
   (direct/conditional), and the 0.60 cap.
3. Wording: is any new instruction ambiguous enough that an agent would apply it two ways? Give the sentence, the
   two readings and a better sentence.
4. Steps: can an agent that sees only the skill, BRIEF.md and the sources follow the new steps? Name any step that
   refers to something such an agent cannot see (a project file, a protocol rule number, a review).
5. Consistency with the reference: list reference rows (1.4.3) that the new rules would decide differently, with
   the rule and the row. These are not leaks; they show where the skill and the reference disagree.

Report a numbered list ranked critical / major / minor, each with file:line, the problem, evidence, and a fix.
End with "ship", "ship after fixes" or "rework".
