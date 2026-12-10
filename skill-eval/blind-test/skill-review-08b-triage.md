# Skill review 08b: triage (exposure list re-audit)

Review: [skill-review-08b-codex.md](skill-review-08b-codex.md) (Codex, read-only; prompt
[skill-review-08b-prompt.md](skill-review-08b-prompt.md)). Run 2026-12-10, after the review-08 fixes and two renames.
Verdict: **exposure list correct, 12 entries (8 pair, 4 predicate)**. The report had no absolute local links, so no
text was rewritten.

No copy of the skill as review 08 read it (before its fixes) was kept, so the reviewer got
[skill-review-08-diff.patch](skill-review-08-diff.patch) (iteration-5 skill → current skill, regenerated in this round),
[skill-review-08b-diff.patch](skill-review-08b-diff.patch) (the renames only) and the review-08 triage's fix list.

## Changes before the re-audit (owner approval, 2026-12-10)

- `tests/test_diff_sssom.py`: fixture row `date → collection date` (`s:date → o:date`, comment "Dates.") renamed to
  `alpha → beta field` (`s:alpha → o:beta`, comment "Alpha values."), the names used in `test_compare_sets.py` since
  review 07. Predicate and values unchanged; skill tests 113 OK before and after.
- `scripts/compare_sets.py` `_name` docstring: `'sex → sex (s:sex → o:sex)'` → `'gamma → gamma field (s:gamma → o:gamma)'`
  (labels differ from ids, so the shown form matches what `_name` returns).
- `exposure-1.7.0.tsv`: the two entries justified only by these examples (`dateCollected → collection date`, pair;
  `sex → sex`, pair) removed; header updated. 14 → 12 entries (8 pair, 4 predicate).
- `leak_allow.tsv`: its two entries were these two files at their old hashes, so they no longer matched anything; removed
  (header only). Check 14 passes on the current skill and brief with an empty allow list; on the old skill copy it
  flags exactly these two files.

## Findings

| # | Finding | Rank | Checked | Decision |
|---|---|---|---|---|
| 1 | Keep the four iteration-4 pair entries (criterion 2); two are held-out, two train | none | True: `split-1.6.0.tsv` gives elevation and original latitude `heldout`, original longitude and collecting institution `train` | accepted, no change |
| 2 | Keep the eight endpoint entries (4 pair, 4 predicate): rubric "Start and end positions need an ordered path" and ordered test 3 "a start or end position" → `narrowMatch` map one-to-one onto them | none | True: `references/predicate_and_confidence_rubric.md` lines 84 and 128-131 read as quoted | accepted, no change |
| 3 | Add no entry: the review-08 fix texts (selector evidence, project key contract, shelfmark example, `external`/`gap`, `lookup`, required partner, precedence) set method but decide no held-out pair or predicate | none | True for pairs. The shelfmark worked example (generic list + type label → `narrowMatch`, base 0.50) has the same shape as the typed-identifier rows (`identifier`/`alternateIdentifier` → `specimen id`, `tolid`), but names none of them; review 08 finding 3 already ruled that this typed-ID pattern names no specific decision | accepted, no change; the analogy is listed for the owner below |
| 4 | The renamed examples no longer name or map onto `sex → sex` or `dateCollected → collection date`; the fixture predicate (`narrowMatch`) differs from the reference (`exactMatch`) | none | True (diff and reference row checked) | accepted, no change |

Result: `exposure-1.7.0.tsv` unchanged by the re-audit, 12 entries (8 pair, 4 predicate); 4 of the 21 held-out pairs
are exposed, so 17 count as held-out, not exposed.

## For the owner

- The shelfmark worked example in the rubric teaches the typed-identifier pattern (`narrowMatch`, conditional, base
  0.50) in another domain. Neither review counts it as exposing `specimen id` or `tolid`; if you see it differently,
  those predicates would be added as `predicate` entries. The skill rule was not changed.
- `snapshot.py` still points `promote.review_record` at the live record (review 08 finding 6, left to you).

After this round: skill tests 113 OK; blind-test Python tests OK; `test_run_scripts.sh` 21 passed; `bash reproduce.sh`
all checks passed. `skill-review-08-diff.patch` regenerated; skill and exposure list re-hashed in
`runs/iteration-6/FROZEN.tsv`.
