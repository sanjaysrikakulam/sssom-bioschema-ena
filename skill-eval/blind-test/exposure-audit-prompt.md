You audit an exposure list for a blind benchmark. Do NOT edit any files; read only. Your final answer is the report.

Blind agents get only the skill `.claude/skills/sssom-crosswalk-mapping/` (all files) and `skill-eval/blind-test/BRIEF.md`
(plus raw sources). They are scored against the reference
`mapping/versions/1.6.1/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv`, split into train/heldout by
`skill-eval/blind-test/split-1.6.0.tsv` (same pairs as 1.6.1). The criteria for calling a pair exposed are in
`skill-eval/blind-test/exposure-criteria.md`; the list is `skill-eval/blind-test/exposure-1.6.0.tsv` (kind = pair,
predicate or transfer). The list was written by the person who wrote the skill and brief edits.

1. For every heldout pair in the split, decide whether the skill or the brief exposes its pair, its predicate or its
   transfer path under the criteria. Quote the passage (file:line). List every exposure missing from the list.
2. For every listed entry, say whether it is justified; list entries that are not.
3. Check train pairs only for pair or predicate exposures that are missing.
Output a table: property, field, half, kind, listed (yes/no), verdict (missing / ok / not justified), evidence.
