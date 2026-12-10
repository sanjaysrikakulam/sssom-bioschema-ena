You are an independent reviewer of a change to an agent skill and to the benchmark that tests it (review 08). Do NOT
edit any files; read only. Write your report as your final answer.

Context: the skill `.claude/skills/sssom-crosswalk-mapping/` guides an agent to build an SSSOM crosswalk between any
two schemas. It must stay generic: its text must not give away decisions of this repository's reference mapping.
Blind agents get only the skill, `skill-eval/blind-test/BRIEF.md` and the sources, never the reference.

The owner decided this round:
- A row's `value_transformation` holds the source path, a short conversion, the one condition that selects the target
  field, and any joint or precedence partner. Value handling (several values, conflicts, formats, value checks) goes
  to optional converter notes outside the mapping. Test records and a long worked example are optional.
- The skill no longer runs an AI review loop. The finished file goes to human reviewers; the review stays
  "provisional (n of 2)" until they report; `--promote` only after a person checked every row. The review prompt is
  an optional checklist for a person or any model.
- One owner-question table in phase 1 replaces repeated questions. When a definition has two readings and nobody can
  be asked, take the literal reading and flag it. A generic target field does not repeat a claim that has its own
  target field. Repeated rules are kept once. `external` vs `gap` is defined.
- The benchmark brief keeps only the task, inputs, the owner's answers, how to work and the outputs. Iteration 6
  drops the value-transfer score and adds cost columns.

Files:
- Skill diff: `skill-eval/blind-test/skill-review-08-diff.patch` (a = skill used in iteration 5, b = current skill).
- Brief: `skill-eval/blind-test/runs/iteration-5/BRIEF.md` (old) and `skill-eval/blind-test/BRIEF.md` (new).
- Benchmark code diff: `skill-eval/blind-test/skill-review-08-code.diff` (`benchmark.py`, `test_benchmark.py`, `reproduce.sh`; a diff against the last commit, so it also holds earlier uncommitted work: review the iteration-6 parts, i.e. `EXPOSURE_FOR`, `vt_mean_len`, the iteration-6 columns and check 14).
- Exposure lists: `skill-eval/blind-test/exposure-1.6.0.tsv` (old) and `exposure-1.7.0.tsv` (new draft); criteria
  in `skill-eval/blind-test/BENCHMARK-details.md` (exposure and leakage sections); split in `split-1.6.0.tsv`.
- Reference: `mapping/versions/1.7.0/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv`.

Check:
1. Rules: does any change contradict another part of the skill, leave a dangling pointer, or drop a rule an agent
   needs to decide which target field a property feeds, its predicate, its score or its combination? Quote it.
2. Can an agent follow the skill end to end without a review loop and without test records, and still fill the
   GBH2026 checklist honestly (Review sheet, provenance)?
3. Brief: is anything the skill needs from the owner missing, or anything left that the skill already teaches? Does
   any line give away a reference pair or predicate?
4. Leaks: does any skill or brief text give away a pair or predicate of the reference? Quote it.
5. Exposure list audit: for each entry in `exposure-1.7.0.tsv` and each entry dropped from `exposure-1.6.0.tsv`, is the
   decision right under the criteria, given the new brief and skill text? List pairs that should be added.
6. Code: is `benchmark.py` correct, do the tests cover the new behaviour, and do iterations 1-5 stay unchanged? Is the
   extended check 14 sound?
Report a numbered list ranked critical / major / minor, each with file:line, the problem, evidence and a fix.
End with "ship", "ship after fixes" or "rework".
