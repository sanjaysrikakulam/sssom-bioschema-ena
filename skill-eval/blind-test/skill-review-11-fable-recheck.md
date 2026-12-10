**Skill review 11:** an independent, read-only re-check of skill fix round 10 and the iteration-7 setup, by a Claude Code sub-agent ("Fable go/no-go re-check"), 2026-12-10, before probe 1. Temp paths are replaced by "(local temp file)".
**Triage:** the owner's answers B1b–B5a in [BENCHMARK-details.md](BENCHMARK-details.md#iteration-7) (probe rule, pass bar, exposure list) and the pass bar in [BENCHMARK.md](BENCHMARK.md#pass-bar).

## Verification report: skill fix round 10 and the iteration-7 benchmark setup

**Verdict: no-go for the probe as it stands, but only two small things block it.** The probe decision rule is not written anywhere, and round 10 added one contradiction to the skill, whose fix changes the frozen skill hash. Everything mechanical checks out: all hashes, 63 tests, render, the probe path and the attempt limits.

### A. Findings

**Critical**

- None.

**Major**

1. **The probe decision rule is not stated.** `BENCHMARK.md` ("Probe first"), `runs/README.md:17` and `benchmark.py:848` only call the probe "a check that the setup runs". Nothing says what "on track" means for one attempt, so the decision to launch the full iteration would be made after seeing the numbers.
   - Fix: write the rule into `BENCHMARK.md` before launch (proposal in B1).

2. **New contradiction in the rubric: "Per property or per claim" against "Target side".**
   - `references/predicate_and_confidence_rubric.md:306-307` (new): a record has `translator`, the target has "translator name", and "a pooled 'credits' field may take both".
   - `:317-318` (older): a generic free-text role or relation field on the target "does not repeat a claim that has its own target field".
   - A literal model following 317 drops `isPartOf → relationship`, because the reference also has `isPartOf → sample derived from`.
   - Step 5 (`:254-255`) also lets "rows selected from more general properties" follow the same-concept row as alternatives. That is exactly what the per-property rule forbids for roles and links.
   - Fix: decide which rule holds (B5), reword the other, add "except where 'Per property or per claim' bars it" to step 5, then re-hash FROZEN.

3. **The strict exposure list is not consistent with its own "by shape" standard.** All 51 entries (28 pair, 23 predicate) are defensible; none is wrong. Missing under the same standard:
   - **Typed identifiers:** `alternateIdentifier → specimen id / tolid / gal sample id` and `identifier → specimen id / gal sample id`; three are held-out. Rubric `:126-129` ("test 3, narrowMatch… Never exactMatch"), the shelfmark worked check (`:411-420`), `SKILL.md:205` (`PropertyValue.propertyID`), and round-09 text ("write the project conventions… its type-label slot", "a missing convention is never a reason for external") give pair and predicate as directly as the generic-roles rule gives the 16 role entries that are listed.
   - **Ordinary location fields:** `locationOfOrigin → geographic location latitude / longitude / country andor sea` (held-out) and `→ region and locality` (train). The list counts `dateCollected → collection date` as pair-exposed through "the ordinary field of an event pair"; the same rule, with "a station's earlier siting", covers these.
   - **Train only, no score effect:** `isPartOf → sample derived from / bio material` and `sameAs → sample same as`, by the same reasoning that lists `collector → collected by`.
   - Applied consistently, the strict fixed set falls from 10 to 4 pairs, two of which are doubtful rows.
   - The set is also insensitive as it is: iteration 5 → 6 it moved 20→18, 24→24, 17→18, 18→17 (of 30) while recall fell 14 to 18 points for three agents. See B3.

4. **The pass bar is clear on measures but not fair as a test.** (`BENCHMARK.md`, "Pass bar".)
   - It asks for "at or above iteration 5" with no tolerance on five measures for four agents, about 20 conditions. Iteration-5 attempts already spread widely (Qwen recall 42–63 %, Sonnet 63–71 %, fixed-15 per attempt 6–13), so an unchanged skill would fail by noise.
   - It does not say whether figures are pooled or means (precision differs), or whether recall is with or without doubtful rows.
   - The precision clause is still marked "to confirm".
   - It also requires ERC000011 and "bigger checklist" runs that are not prepared, so iteration 7 alone cannot pass.
   - Not said next to the bar: iteration 5 ran with the 67-line brief that carried rulings.

**Minor**

5. **Accepted extras:** the 16 role pairs are a neutral grid. It is the four agent properties × the six role fields without a dedicated source property, minus the reference's eight pairs; three of them were never produced by any run. Two judgement calls are not rule-derived:
   - `collector` is left out, yet `submitter`, an equally specific role, is in. No skill rule says a dedicated property cannot feed another role field.
   - `isRelatedTo → sample derived from` (16 of 24 runs) and `→ bio material` (6) are called forbidden "because isPartOf is the dedicated property". But `inventory/source_properties.tsv` gives `isPartOf`, `hasPart` and `isRelatedTo` the same definition, so only the name makes `isPartOf` dedicated. See B4.
6. **"Confirm" has two senses.** In step 3 it is the class where the predicate stays and the row is asserted under either choice. In `SKILL.md:213`, rubric `:147` and `adversarial_review_prompt.md:37` a "confirming condition/guard" on a generic agent is a selector. Use "a condition the record or submitter can satisfy" in the second sense.
7. **"Transport" has two senses.** It is a carrier that admits anything (`:122`), and also "an arbitrary agreed key name alone" on a fixed-kind carrier (`:143-144`).
8. **`benchmark.py`:**
   - `--attempt 0` is accepted and stored as `pi-qwen@0` (`check_plan` has no lower bound).
   - The probe table shows held-out without exposed of 16, not the fixed-15 figure the bar uses.
   - The overall table prints fixed sets as counts without a percentage, which misleads once attempts are 3 against 5.
9. **Stale text:**
   - `BENCHMARK-details.md:549` and `README.md:28` still say the skill hash is pending.
   - The `fixed-heldout-1.7.1.tsv` header says "iteration-5, -6 or -7 exposure list", which is ambiguous now that a strict list exists.
   - `test_render_real_json_unchanged_before_1_7_1_block` compares against the working-tree file, so it is not an independent baseline.

**Status of the earlier findings**

| Finding | Status | Evidence |
|---|---|---|
| A1 free key/value carrier | fixed | rubric `:12-15`, `:75-77`, `:86-87`, `:122-124`, `:280-284`; `SKILL.md:224-226` |
| A2 roles under confirms and selects | fixed | rubric `:224-237`; residual wording in finding 6 |
| A3 order of work | fixed | rubric `:65`, `:90-92`, `:180-186` agree |
| A4 per-property / per-claim | added | rubric `:302-307`; introduces finding 2 |
| A7 stale manifest hash | fixed | all 17 FROZEN hashes recomputed and match |
| A9 it5/it6 against 1.7.1 | fixed | `benchmark_tables.md:499-513`, recomputed independently from `benchmark.json` |
| A10–A14 wording, duplicates, tuned text | as far as the diff shows, fixed | "original" removed in three places; template example and numbering (7)–(10) fixed; one disposition rule (`:370`, `:381-383`). I found no record of the original wording of these findings, so this is judged from the summary. |

**Leak by name:** none. `leak_check.py` exits 0 on the skill, and a grep of the new text for crosswalk terms finds nothing.

### B. Questions for the owner

**B1. What makes the probe "on track"?**
- Background: one attempt per agent is noisy; fixed sets of 10–15 pairs cannot gate a single run.
- Example, lowest iteration-5 attempt against 1.7.1: recall Sonnet 63 %, DeepSeek 48 %, Qwen 42 %; strict precision 84 / 83 / 71 %. Iteration-6 best recall was 60 / 35 / 38 %.
- Options:
  - (a) Setup only: three ok runs, 0 validator errors.
  - (b) (a), plus at least 2 of 3 agents at or above their lowest iteration-5 recall, and none below its lowest iteration-5 strict precision.
  - (c) (a), plus every agent above its iteration-6 best recall.
- Recommendation: (b), written into `BENCHMARK.md` before launch.

**B2. How much tolerance does the pass bar get?**
- Background: about 20 conditions with a strict "≥" fail by chance (finding 4).
- Example: Qwen iteration-5 recall is 51 % pooled, with attempts at 42, 46 and 63 %.
- Options:
  - (a) Keep the strict "≥".
  - (b) Pooled figures; recall and fixed-15 at or above iteration 5 minus half its attempt range; precision not below the lowest iteration-5 attempt; the strict set reported only.
  - (c) Require it on 3 of 4 agents.
- Recommendation: (b). Also name the generalisation runs as a separate, later gate.

**B3. What should the strict exposure list contain?**
- Background: applied consistently it leaves 4 pairs (finding 3).
- Options:
  - (a) Add the missing entries and accept a 4-pair set as descriptive only.
  - (b) Redefine strict as "text new since iteration 6 with a worked example" and document why typed identifiers and ordinary locations stay out.
  - (c) Drop the strict set from the bar and report it only.
- Recommendation: (c) now, with (a) for honesty in the list.

**B4. Are `isRelatedTo → sample derived from / bio material` and `collector → other role fields` permitted extras?**
- Background: the source definitions of `isPartOf` and `isRelatedTo` are identical; the exclusion rests on the property name.
- Example: 16 of 24 runs asserted `isRelatedTo → sample derived from`.
- Options:
  - (a) Keep them excluded; the name counts.
  - (b) Accept them.
  - (c) Keep them excluded, and say in the skill that a property's name counts as "defined for that purpose".
- Recommendation: (c), so the rule that the score relies on is actually in the skill.

**B5. Does a pooled target field repeat a claim that has its own field?**
- Background: the reference has both `isPartOf → sample derived from` and `isPartOf → relationship`; the new example says yes, "Target side" says no.
- Options:
  - (a) Yes: limit "Target side" to claims the pooled field's definition does not ask for.
  - (b) No: change the library example and review `isPartOf → relationship` in the reference.
- Recommendation: (a). It matches the reference and the per-claim rule.

### C. Go / no-go for the probe

**No-go as is.** Go after:
1. the probe rule is written into `BENCHMARK.md` (B1);
2. the finding-2 contradiction is fixed (B5 and the step-5 clause), FROZEN is re-hashed, and the two stale "hash pending" lines are corrected.

B2, B3 and B4 can wait, but must be settled before the full iteration 7. If any of them leads to a skill edit, as B4(c) does, make it before the probe.

### D. Checked and not checked

**Checked**
- Read `skill-review-10-diff.patch` in full, the added lines of `skill-review-09-diff.patch`, the current rubric in full, and the pitfalls section of `SKILL.md`.
- Recomputed all 17 FROZEN hashes with the method written in the file: all match.
- Ran `test_benchmark.py`: 63 tests pass.
- Ran `render` into `/tmp`: identical to `benchmark_tables.md`.
  - Lines 1–343 (iterations 1–6) are byte-identical to an older render from 09:55 found in (local temp file).
  - Lines 1–59 are identical to git HEAD.
  - The first like-for-like block is identical to the 09:59 copy.
- Dry-ran the probe path on a `/tmp` copy of `benchmark.json`, using iteration-6 outputs as stand-ins:
  - `7-probe` is stored apart and rendered apart;
  - codex is refused in the probe;
  - attempt 4 is refused for the 3-attempt agents and attempt 6 for the pi agents;
  - a wrong reference or exposure list is refused.
- Audited the exposure list entry by entry.
- Doubtful counts match `benchmark.json` (0, 1, 1, 1 of 24), and no other reference pair is at or below 1.
- Recomputed the accepted-extras grid from the inventory.
- Fixed sets (15 and 10 pairs) match their derivation.

**Not checked**
- `bash reproduce.sh` and the skill's own unit tests (read-only run).
- `run_blind.sh`, `sandbox.sh` and `archive_run.sh` were not executed, and no agent was launched.
- The files in `mapping/versions/1.7.1/` beyond pairs and predicates.
- A8 (debatable reference predicates), beyond reading the accepted-predicates file.
- The iteration 4–6 sections have no committed baseline; the comparison rests on the (local temp file) copy.

Scratch files are in (local temp file) only; nothing in the repository was edited.
