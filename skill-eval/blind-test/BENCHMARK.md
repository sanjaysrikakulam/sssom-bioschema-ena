# Blind benchmark: can an agent rebuild the crosswalk from the skill alone?

This page is the short version for newcomers. Setup, every iteration's numbers, the probes and how to reproduce
them are in [BENCHMARK-details.md](BENCHMARK-details.md); all per-attempt numbers are in
[benchmark_tables.md](benchmark_tables.md). Mapping terms (pair, predicate, no-match row) are in
[docs/glossary.md](../../docs/glossary.md).

**Status.** Iteration 7 ran on 2026-12-10 with the frozen skill, version 7.0 (skill hash
`c7419bf19d2918dcd27495286604da4e1edd2a282d8a444bcd734b2753234ee2`). It is scored against this project's reference set 1.7.1 (a draft that no person has
reviewed yet) and, as a second view, against a human-curated sheet that is not yet public.
Against the pass bar fixed before the run, Sonnet meets it; Codex misses it on precision and DeepSeek on recall.
Qwen was not run in iteration 7 (a project decision). Codex + gpt-6.2-astra (Codex CLI with the model `gpt-6.2-astra`) was added
after iteration 7, later the same day, with the same frozen inputs (3 attempts). It has no iteration-5 run, so no bar
of its own; against Codex's bar it misses on both precision figures.

**Names.** Tables name each agent as coding agent + model: Codex + gpt-6.2-sol, Codex + gpt-6.2-astra,
Claude Code + Sonnet 5.5, Claude Code + Opus 5.5, pi + DeepSeek v4.1 flash, pi + Qwen 3.8 27B. Prose shortens the
first to Codex and the others to Sonnet, Opus, DeepSeek and Qwen; versions and settings are under
[The agents and their settings](#the-agents-and-their-settings).

## What the blind test is

- A coding agent gets the skill `sssom-crosswalk-mapping`, the raw source files and a short task description
  (`BRIEF.md`). It builds the whole crosswalk BioSchemas BioSample 0.2-DRAFT → ENA checklist ERC000053 on its own.
- It never sees this project's mapping. Its output is then compared with this project's mapping set 1.7.1, the
  **reference**, and with a human-curated sheet (see the next section).
- The question: how close does an agent get with only the skill? The reference is a yardstick, not a gold standard
  (see [Limits](#limits)).

## What the runs are compared with

Every run is scored twice, against two different yardsticks. Both sets of scores are published here.

| | (A) Reference set 1.7.1 — the main scores | (B) Human-curated sheet — a second view |
|---|---|---|
| What it is | This project's own mapping set | A crosswalk made by hand by other curators (sheet 1 of their workbook) |
| Made by | AI agents; an AI reviewer (Codex) checked it in 14 rounds, the last on set 1.6.5 (the later changes up to 1.7.1, shorter value texts and one row removed, are not reviewed); the open calls were decided by the project | People, for their own purpose; "only mappings with a clear semantic justification are included" (its header) |
| Reviewed by a person | Not yet: provisional, 1 of 2 independent reviews (Codex), 0 human reviews | It is itself the curators' work; not checked against this project's rules |
| Pairs | 52 | 32 (42 ERC000053 fields: 32 mapped, 10 marked "no mapping") |
| Direction | property → field, like the runs | field → property (the reverse); turned round before scoring |
| Scores | precision (strict, with accepted extras), recall (all, without doubtful rows), fixed held-out recall, predicate agreement | curated pairs found, same predicate on those, run pairs not in the sheet |
| Script | `benchmark.py` | `score_curated.py` |
| Can you re-run it from the public repository? | Yes | Not yet: the sheet file stays local until its curators agree to publish it; the script is published |

**What (A) shows.** How well a model reproduces this project's reference, not what an expert would judge right.
If a reference pair is wrong, a run that copies it scores higher and a run that avoids it scores lower.

**Why (A) and (B) differ.**
- *Scope.* Both cover the same 42 ERC000053 fields, but the reference also asserts conditional rows: a property
  that feeds a field only when the record says so (for example a generic contributor feeding a named role), down to
  a base confidence of 0.5. The sheet keeps only pairs with a clear justification. So the reference has 52 pairs,
  the sheet 32.
- *Direction.* The sheet reads ENA field → BioSchemas property; SSSOM rows here read property → field. Before
  comparing, the sheet's broadMatch and narrowMatch are swapped (a broader field is a narrower property, read the
  other way); exactMatch, closeMatch and relatedMatch stay.
- *Predicate style.* The sheet uses closeMatch for most pairs; this project picks the predicate by ordered tests
  (strictness level 2) and rarely uses closeMatch. "Same predicate" against the sheet is low for that reason, for
  every model and for the reference itself.

**Why "pairs not in the sheet" is not simply "wrong".** The sheet is a narrower, cautious selection. A run pair it
lacks may be a valid conditional row that the sheet chose to leave out, a pair the reference also has, or a pair on
a field the sheet marks "no mapping". Some sheet rows the project did not follow either (e.g. `itemLocation` read as
the collection place; the project reads it as the current location, learnings L22). The count says how far a run
goes beyond the curators' selection, not how many errors it makes. The reference 1.7.1 is scored against the sheet
too, for scale.

**An earlier use of the sheet.** In one test after iteration 4 (the "curated-derived" test; its files are not published), a model wrote general lessons
from half of the sheet into a copy of the skill, and four agents ran with that copy. The derived skill did not help,
and it was not adopted.

## What each run gets

- **Brief:** `BRIEF.md` (task, inputs, the project's answers to the skill's questions, how to work, outputs). It gives
  no mapping rule and no pair.
- **Skill:** a copy of `.claude/skills/sssom-crosswalk-mapping/`, version 7.0.
- **Sources:** the pinned source files the mapping needs (`sources/`, a fixed list in `run_blind.sh`) and the GBH2026
  workbook. No manifest notes, no README, nothing from `mapping/`, `review/`, `docs/` or earlier runs.
- **Sandbox:** each run starts in a fresh, randomly named folder and runs inside `sandbox.sh` (bubblewrap), which
  sees only that folder. Logs are written outside it.
- **No shared state:** no memory, session or output is carried from one run to the next. Only each tool's login
  files (for pi also its model and settings files) are copied in.
- **One prompt, no help:** the agent gets one line (call the skill, then "Read BRIEF.md … end to end"), no system
  prompt and no follow-up message. Each run has a 4-hour limit.
- **Frozen inputs:** the sha256 of the skill, brief, sources list, reference and scoring lists is in
  `runs/iteration-7/FROZEN.tsv`; every run records the hash it started with.

## The agents and their settings

| Row | Harness | Model | Served by | Reasoning setting | Context |
|---|---|---|---|---|---|
| Codex + gpt-6.2-sol | Codex CLI 0.170.0 | `gpt-6.2-sol` | OpenAI | not set (model default) | as in [Agents](BENCHMARK-details.md#agents) |
| Claude Code + Sonnet 5.5 | Claude Code 2.1.334 | `claude-sonnet-5-5` | Anthropic API | no flag set | as in [Agents](BENCHMARK-details.md#agents) |
| pi + DeepSeek v4.1 flash | pi 1.6.0 | `blablador/deepseek-v4.1-flash-at-hzdr` | Helmholtz Blablador (HZDR) | `--thinking high` | as in [Agents](BENCHMARK-details.md#agents) |
| Claude Code + Opus 5.5 (author model, not comparable) | Claude Code 2.1.334 | `claude-opus-5-5` | Anthropic API | no flag set | as in [Agents](BENCHMARK-details.md#agents) |
| Codex + gpt-6.2-astra (added after iteration 7) | Codex CLI 0.170.0 | `gpt-6.2-astra` (from Codex's session file) | OpenAI | not set (model default) | as Codex |

- Three attempts per agent; no temperature or seed is set.
- Codex + gpt-6.2-astra was added after the 12 iteration-7 runs (2026-12-10, the same day): the same skill, brief, sources,
  sandbox and run command except `-m gpt-6.2-astra`; every attempt started from the same inputs hash as the 12 runs
  (`runs/iteration-7/FROZEN.tsv`). Its three attempts ran one after another, not in a wave with the others.
- Opus is the model that wrote the skill and the reference. Its row is shown for interest and is left out of every
  comparison and the pass bar.
- Qwen (pi + Qwen 3.8 27B) ran in iterations 1–6 and in probes 1–3, but not in iteration 7: after probe 3 the project
  dropped it. Its earlier rows are in [BENCHMARK-details.md](BENCHMARK-details.md).

## Results (A): iteration 7 against reference 1.7.1

12 of 12 runs finished `ok`; none were retried. The 3 Codex + gpt-6.2-astra runs added later also finished `ok`. Scored
against reference 1.7.1 (52 checklist pairs). Per-attempt numbers: [benchmark_tables.md](benchmark_tables.md).

### How to read this table

Each cell is the **mean of the 3 attempts**, with the **lowest and highest attempt** in brackets. Example:
"85.7 % (80.0–90.5)" means the three attempts averaged 85.7 %; the weakest had 80.0 %, the best 90.5 %.

All figures except agreement and time are at the **pair** level. A pair is one source property with one ENA field,
for example `sex → sex`. Only match rows to ERC000053 fields count; no-match rows and the ENA core-field set do not,
and two rows for the same pair count once. Whether the predicate also matches is a separate column.

| Column | What it means | Worked example |
|---|---|---|
| Pairs | How many pairs the run asserts as a match. | A run with 42 match rows on 42 different pairs: 42. |
| Strict precision | Of the run's pairs, the share that the reference also has. Every pair the reference lacks counts as wrong, even a defensible one. | 42 pairs, 36 in the reference: 36/42 = 85.7 %. |
| Precision with accepted extras | The same, but pairs listed in `accepted-extras-1.7.1.tsv` are left out of the count: they are neither right nor wrong. The list holds 17 pairs the skill's rules permit but the reference lacks (generic agent → role fields such as `contributor → sample coordinator`, and `identifier → tolid`); it was derived from the skill's rules before the run and approved by the project; no person has reviewed it. | The run above has 6 pairs outside the reference; 3 of them are on the list. 36/(42 − 3) = 36/39 = 92.3 %. (Counting them as right would give 39/42 = 92.9 %; that is not what is computed.) |
| Recall | Of the 52 reference pairs, the share the run found. Low recall can mean caution: the reference asserts weak conditional rows that a careful run may leave out. | 39 of 52 found: 75.0 %. |
| Recall without doubtful rows | Recall with the 4 pairs of `doubtful-1.7.1.tsv` left out (reference pairs found in at most 1 of 24 earlier runs, e.g. `cellType → culture or strain id`). The human reviewer is asked to check them. | The same run found none of the 4: 39/48 = 81.3 %. |
| Fixed held-out | Recall on 15 fixed reference pairs that neither the brief nor the skill text gives away (`fixed-heldout-1.7.1.tsv`, e.g. `dateCollected → original collection date`). The same 15 pairs are used for iterations 5–7, so the column compares across iterations. | 13 of 15 found: 86.7 %. |
| Fixed held-out, strict | The same on the 4 pairs left after a stricter reading of what the skill gives away by shape (`fixed-heldout-1.7.1-strict.tsv`). Reported only: in iteration 5 every agent found 2 of 4 in every attempt, so it barely tells agents apart. | 2 of 4 found: 50 %. |
| Predicate agreement | Of the pairs both have, the share with the same predicate. For 4 debatable pairs a second predicate also counts (`accepted-predicates-1.7.1.tsv`). | 36 shared pairs, 33 with the same or the accepted predicate: 91.7 %. `hasPart → relationship` as narrowMatch counts (accepted alternative to broadMatch); `project → project name` as narrowMatch does not (reference exactMatch, a project ruling). |
| Wall time | Minutes from start to end of the run, as recorded by `run_blind.sh`. Includes waiting for the model server, so it depends on the provider's load. | Codex averaged 7.9 min in iteration 6. |

| Agent | Pairs | Strict precision | Precision with accepted extras | Recall | Recall without doubtful rows | Fixed held-out (15) | Fixed held-out, strict (4) | Predicate agreement | Wall time |
|---|---|---|---|---|---|---|---|---|---|
| Codex + gpt-6.2-sol | 66.3 (57–76) | 72.6 % (64.5–80.7) | 80.7 % (68.1–87.3) | 91.7 % (88.5–94.2) | 98.6 % (95.8–100.0) | 86.7 % (86.7–86.7) | 50.0 % (50.0–50.0) | 91.6 % (89.8–93.5) | 8.4 min (8.2–8.5) |
| Claude Code + Sonnet 5.5 | 40.3 (39–43) | 88.5 % (86.0–92.3) | 93.9 % (92.5–94.7) | 68.6 % (65.4–71.2) | 74.3 % (70.8–77.1) | 73.3 % (60.0–86.7) | 50.0 % (50.0–50.0) | 99.0 % (97.1–100.0) | 5.1 min (4.5–5.6) |
| pi + DeepSeek v4.1 flash | 25.0 (21–30) | 91.5 % (87.5–96.7) | 96.0 % (91.3–100.0) | 44.2 % (36.5–55.8) | 47.9 % (39.6–60.4) | 51.1 % (40.0–66.7) | 50.0 % (50.0–50.0) | 88.4 % (81.0–94.7) | 6.6 min (6.0–7.7) |
| Codex + gpt-6.2-astra (added after iteration 7) | 74.7 (54–92) | 66.2 % (53.3–85.2) | 78.1 % (65.3–92.0) | 91.0 % (88.5–94.2) | 97.2 % (93.8–100.0) | 86.7 % (86.7–86.7) | 50.0 % (50.0–50.0) | 97.9 % (95.9–100.0) | 3.9 min (3.7–4.0) |
| *Claude Code + Opus 5.5 (author model, not comparable)* | 51.3 (47–56) | 80.6 % (78.6–83.0) | 85.7 % (83.0–88.6) | 79.5 % (75.0–84.6) | 81.2 % (77.1–87.5) | 86.7 % (80.0–93.3) | 91.7 % (75.0–100.0) | 94.4 % (92.7–97.4) | 10.2 min (8.5–12.6) |

**In plain words.**

- **Codex** finds the most reference pairs (91.7 % pooled recall) but asserts far more pairs than the reference has
  (66 per attempt on average, against 52). 56 of its 199 pairs over the three attempts are not in the reference, and
  only 19 of those are accepted extras. Its strict precision fell from 81 % in iteration 5 to 71.9 %, and it misses
  the pass bar on both precision figures.
- **Sonnet** is back from its iteration-6 drop (54 % recall) to its iteration-5 level (68.6 %, iteration 5: 68.0 %),
  with 88.4 % strict precision and 99 % predicate agreement. It is the only compared agent that meets the pass bar.
- **DeepSeek** is precise (92.0 % strict) but cautious: 44.2 % recall, up from 33 % in iteration 6 but below its bar
  of 47.4 %. Its attempts range from 36.5 % to 55.8 %, so one attempt more or less moves the pooled figure a lot.
- **Codex + gpt-6.2-astra** (added later) has Codex + gpt-6.2-sol's recall (91.0 % pooled) with the widest spread in pairs: 54, 92 and 78
  pairs in its three attempts. Its strict precision is the lowest (63.4 % pooled, 142/224); attempts 1 and 3 assert
  all 17 accepted extras, attempt 2 only 4. On shared pairs it agrees with the reference's predicate more often than
  Codex (97.9 % against 91.6 %), and it is the fastest (3.9 min on average). Against Codex's bar it misses on both
  precision figures.
- **Opus**, the author model, reaches 79.5 % recall and 80.5 % strict precision; it is not compared.
- On the strict fixed set (4 pairs) every compared agent found 2 of 4 in every attempt, as in iteration 5.

## Results (B): iteration 7 against the human-curated sheet

The same 12 runs and the 3 Codex + gpt-6.2-astra runs, scored with `score_curated.py` against the 32 mapped pairs of the curated sheet.

### How to read this table

Each cell is the mean of the 3 attempts, with the lowest and highest attempt in brackets. The pairs are compared
as in (A): one source property with one ERC000053 field, match rows only, the sheet's pairs turned round to
property → field.

| Column | What it means | Worked example |
|---|---|---|
| Curated pairs found | Of the sheet's 32 mapped pairs, how many the run also has (any predicate). | 20 of 32 found: 62.5 %. |
| Same predicate | Of the curated pairs found, how many have the sheet's predicate (after swapping broad and narrow). Low for everyone, because the sheet mostly uses closeMatch. | Of those 20, 7 with the same predicate: 35 %. |
| Pairs not in the sheet | The run's pairs on the sheet's fields that the sheet does not map, including pairs on fields it marks "no mapping". A count, not an error count (see above). | The run asserts 36 pairs on those fields; 20 are curated pairs, so 16 are not in the sheet. |

| Agent | Curated pairs found (of 32) | Same predicate (of found) | Pairs not in the sheet |
|---|---|---|---|
| Codex + gpt-6.2-sol | 22.0 (21–23) | 27.4 % (21.7–33.3) | 44.3 (36–53) |
| Claude Code + Sonnet 5.5 | 19.7 (19–20) | 39.0 % (35.0–42.1) | 20.7 (19–23) |
| pi + DeepSeek v4.1 flash | 16.3 (14–19) | 43.2 % (36.8–50.0) | 8.7 (7–11) |
| Codex + gpt-6.2-astra (added after iteration 7) | 22.3 (22–23) | 32.9 % (30.4–36.4) | 52.3 (32–69) |
| *Claude Code + Opus 5.5 (author model, not comparable)* | 20.3 (18–22) | 34.7 % (31.8–38.9) | 31.0 (29–34) |
| *Reference 1.7.1, for scale (one file)* | 22 | 8 of 22 (36.4 %) | 30 |

Per attempt, per half of the sheet and the disagreements: [curated-comparison.md](curated-comparison.md). The
sheet itself is not in the repository, so these numbers cannot be re-run from it yet; the command is in that file.

**In plain words.**

- On average the agents find 16 to 22 of the sheet's 32 pairs; the reference itself has 22. Codex matches the
  reference's count (22.0), Codex + gpt-6.2-astra 22.3, Opus 20.3, Sonnet 19.7, DeepSeek 16.3.
- 9 of the sheet's 32 pairs are in neither the reference nor any iteration-7 run (Codex + gpt-6.2-astra's included). Part of the gap is between the two
  yardsticks, not between the runs and the sheet.
- "Not in the sheet" follows how many pairs a run asserts: Codex + gpt-6.2-astra 52.3 on average, Codex + gpt-6.2-sol 44.3, DeepSeek 8.7,
  the reference 30.
- Same predicate is low for everyone (27–43 % of found pairs; the reference 8 of 22): the sheet uses closeMatch for
  19 of its 32 pairs, the runs and the reference mostly narrowMatch.

## How attempts are combined

- **In the results table:** the mean of the attempts, with the range (lowest–highest attempt). The range shows how
  much one agent varies from run to run.
- **For the pass bar:** pooled figures. Counts are added up over the attempts first, then divided. Example: three
  attempts that find 37, 36 and 33 of the 52 reference pairs give 106/156 = 68.0 % (Sonnet, iteration 5). Pooling
  weights each pair equally; the mean weights each attempt equally. With unequal pair counts the two can differ by
  a point or two.
- Only `ok` attempts count. A failed or timed-out attempt is listed in `benchmark_tables.md` and left out of both.

## Pass bar

Fixed before the run (2026-12-10). It asks: is each agent at least as good as in iteration 5,
allowing for the run-to-run spread seen then? Opus is not judged.

- Recall (all 52 pairs) and fixed held-out recall (15 pairs) each reach the agent's iteration-5 pooled figure minus
  half its iteration-5 attempt range.
- Strict precision and precision with accepted extras are each not below the agent's lowest iteration-5 attempt.
- The strict fixed set is reported only. Generalisation to other ENA checklists is a separate gate, outside the bar (see [Generalisation test](#generalisation-test-separate-from-iteration-7)).

### How to read this table

Each cell is "pooled iteration-7 figure / the bar it must reach". "Met" means all four figures reach their bar.
The bars come from iteration 5, read against 1.7.1 (derivation in
[BENCHMARK-details.md](BENCHMARK-details.md#pass-bar-thresholds)).

| Column | What it means | Worked example |
|---|---|---|
| Recall | Pooled recall over all 52 pairs, against iteration-5 pooled recall minus half the iteration-5 range. | Sonnet's bar: 68.0 % − 7.7/2 = 64.1 %. 110 of 156 pairs found (70.5 %) would meet it. |
| Fixed held-out | Pooled recall on the 15 fixed pairs, against the same kind of bar. | Codex's bar is 86.7 %: its iteration-5 attempts all found 13 of 15, so the range is 0. |
| Strict precision, precision with accepted extras | Pooled precision, against the agent's lowest iteration-5 attempt. | DeepSeek's strict bar: 83.3 % (25 of 30 pairs in its weakest iteration-5 attempt). |
| Met | yes if all four reach their bar, else no, naming the figure that missed. | |

| Agent | Recall | Fixed held-out | Strict precision | Precision with accepted extras | Met |
|---|---|---|---|---|---|
| Codex + gpt-6.2-sol | 91.7 % / 79.2 % | 86.7 % / 86.7 % | 71.9 % / 75.8 % | 79.4 % / 91.3 % | no (strict precision 71.9 % < 75.8 %; precision with accepted extras 79.4 % < 91.3 %) |
| Claude Code + Sonnet 5.5 | 68.6 % / 64.1 % | 73.3 % / 55.6 % | 88.4 % / 84.1 % | 93.9 % / 92.5 % | yes |
| pi + DeepSeek v4.1 flash | 44.2 % / 47.4 % | 51.1 % / 40.0 % | 92.0 % / 83.3 % | 95.8 % / 89.7 % | no (recall 44.2 % < 47.4 %) |
| Codex + gpt-6.2-astra (added after iteration 7; Codex's bar) | 91.0 % / 79.2 % | 86.7 % / 86.7 % | 63.4 % / 75.8 % | 76.3 % / 91.3 % | no (strict precision 63.4 % < 75.8 %; precision with accepted extras 76.3 % < 91.3 %) |

Codex + gpt-6.2-astra has no iteration-5 run, so the rule gives it no bar of its own. Its row borrows Codex + gpt-6.2-sol's bar (same
harness, another model); that bar was fixed before the iteration-7 runs, not for gpt-6.2-astra.

Compare unrounded figures. Iteration 5 ran with a longer brief that still carried some rulings; iteration 7 uses
the short brief, so meeting the bar means "no worse with less help".

## History in brief

- **Iterations 1–5** (2026-12-08/09): the skill was revised after each round. Iteration 5 had the highest recall so far.
- **Iteration 6** (2026-12-10): recall fell for every agent except Codex. The root-cause analysis traced it to
  contradicting rules in the skill; the brief had been cut at the same time. Skill reviews 09 and 10 fixed the rules.
- **Probes 1–3** (2026-12-10): one attempt each of Sonnet, DeepSeek and Qwen (remote, as in iterations 1–6), judged by a rule written before they
  ran. Probes 1 and 2 missed it (probe 1: Sonnet's precision and Qwen's recall; probe 2: Qwen's precision); small
  skill edits followed each.
  Probe 3: on track (recall / strict precision: Sonnet 75.0 / 92.9 %, DeepSeek 48.1 / 92.6 %, Qwen 42.3 / 78.6 %; DeepSeek's and Qwen's recall exactly at their floors). After it the project dropped Qwen from iteration 7 and the skill was frozen as version 7.0 (only `metadata.version` added).
- **Iteration 7** (2026-12-10): the skill frozen as version 7.0; 3 attempts each of Codex, Sonnet, DeepSeek and
  Opus (apart); Qwen not run. Sonnet meets the pass bar; Codex (precision) and DeepSeek (recall) miss it.
  Codex + gpt-6.2-astra was added later the same day with the same inputs; against the bar of Codex + gpt-6.2-sol it misses on
  precision.

### How to read this table

Pooled recall (all 52 pairs of reference 1.7.1) per iteration. Iterations 5 and 6 were scored against older
references and are read again against 1.7.1 here, so all three columns use one yardstick. Example: Sonnet 68 %
in iteration 5 means its three attempts together found 106 of 156 reference pairs.

| Agent | Iteration 5 | Iteration 6 | Iteration 7 |
|---|---|---|---|
| Codex + gpt-6.2-sol | 84 % | 83 % | 91.7 % |
| Claude Code + Sonnet 5.5 | 68 % | 54 % | 68.6 % |
| pi + DeepSeek v4.1 flash | 51 % | 33 % | 44.2 % |
| pi + Qwen 3.8 27B | 51 % | 35 % | not run (a project decision) |
| Codex + gpt-6.2-astra (added after iteration 7) | – | – | 91.0 % |
| *Claude Code + Opus 5.5 (author model, not comparable)* | – | 77 % | 79.5 % |

## Generalisation test (separate from iteration 7)

A separate test ran the same skill blind with other ENA sample checklists as the target, to see whether it works
beyond ERC000053. No reference set exists for those targets, so the runs are not scored and are not part of the
iteration-7 results or the pass bar on this page. Method, runs and findings: [GENERALISATION.md](GENERALISATION.md).

## Limits

- **Two yardsticks, neither a gold standard.** The main figures are agreement with one unreviewed draft set; the curated
  sheet is one group's cautious selection, made for another purpose, and is not public yet. Every (A) figure is
  agreement with one mapping set. A run can be right where the reference is not;
  the accepted extras and accepted predicates soften this only for pairs listed before the run.
- **The reference is an AI draft.** Set 1.7.1 was drafted and reviewed with AI agents. The runs are scored in the
  same project that built the reference, and part of the agreement is the skill teaching the rules the reference follows.
- **Review is provisional (1 of 2; 0 human reviews).** No person has checked the reference yet ([review/review_record.md](../../review/review_record.md)).
- **Three attempts are few.** The ranges show how far one agent moves between runs; a difference smaller than the
  range is noise.
- **Two of three compared agents miss the pass bar.** Codex misses it on both precision figures, DeepSeek on recall
  (see [Pass bar](#pass-bar)). Only Sonnet meets it. Codex + gpt-6.2-astra, added later, has no bar of its own and misses
  Codex's bar on precision. The skill was frozen as it was; no fix was made after the run.
- **Qwen was not run in iteration 7** (a project decision), so the benchmark has no iteration-7 result for an open-weight
  model served on its own hardware.
- **Held-out is no longer clean.** The skill's author looked at the held-out pairs during the iteration-6 analysis.
  The fixed set still compares iterations; it no longer shows transfer to pairs the author never saw.
- **Settings differ by agent** (reasoning effort, context, provider), and hosted models change over time. Re-running
  will not give the same rows.
- **Values are not scored.** The benchmark scores pairs and predicates, not whether a converter would move the
  right value ([converter notes](../../docs/converter-notes.md)).

## One mapping file per model

For human curation, one iteration-7 file per model is kept in [final-mappings/](final-mappings/README.md): the
attempt with the median recall. That folder says how it was chosen and how to compare it with the reference and the
curated sheet.

## More detail

[BENCHMARK-details.md](BENCHMARK-details.md): agents and setup, iterations 1–6, the probes, the pass-bar
derivation, open items, caveats, how to reproduce, tests and reviews. Hand-checked differences:
[adjudication.md](adjudication.md).

