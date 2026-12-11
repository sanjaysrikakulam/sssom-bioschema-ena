# Iteration 7 against the human-curated sheet

The second view of the blind benchmark (view B in [BENCHMARK.md](BENCHMARK.md#what-the-runs-are-compared-with)).
The main scores, against this project's reference 1.7.1, are in [BENCHMARK.md](BENCHMARK.md).

## What is compared

- **The sheet.** Sheet 1 of a crosswalk that other curators made by hand: ERC000053 field → BioSample 0.2-DRAFT
  property, 42 fields, 32 of them mapped and 10 marked "no mapping". The file is not in this repository; it stays
  with the maintainers until its curators agree to publish it. Until then the numbers below cannot be re-run from
  the repository alone.
- **The script.** [`score_curated.py`](score_curated.py) (published). It swaps the sheet's broadMatch and
  narrowMatch, because the sheet reads field → property and the runs read property → field.
- **The halves.** The per-half columns use a seeded split of the sheet's pairs (19 "train", 13 "held-out", seed
  20261209), made for an earlier test in which half of the sheet was shown to a model. Here they only split the
  count; the split file is local like the sheet.
- **The runs.** All 12 iteration-7 runs (3 each of Codex + gpt-6.2-sol, Claude Code + Sonnet 5.5, pi + DeepSeek v4.1
  flash and Claude Code + Opus 5.5; Qwen was not run), the 3 Codex + gpt-6.2-astra runs added later with the same inputs, and the one final file per model in
  [final-mappings/](final-mappings/README.md). Reference 1.7.1 is scored too, for scale.

## How it was run

Run on 2026-12-10 (the gpt-6.2-astra lines later the same day; the 12 earlier lines came out unchanged), skill
version 7.0, from the repository root, with the sheet and split as local
files (paths not shown; set them for your machine):

```bash
export CURATED_SHEET=/path/to/curated_sheet1.tsv CURATED_SPLIT=/path/to/curated_split.tsv
B=skill-eval/blind-test
find $B/runs/iteration-7 -name '*.sssom.tsv' ! -iname '*core*' | sort \
  | xargs python3 -I $B/score_curated.py                                  # every attempt: 15 lines + header
python3 -I $B/score_curated.py $B/final-mappings/{codex,sonnet,pi-deepseek,opus,codex-astra}.sssom.tsv
python3 -I $B/score_curated.py mapping/versions/1.7.1/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv
```

## How to read the tables

- *Found*: the sheet's mapped pairs that the run also has, with any predicate, of 32 (per half: of 19 and of 13).
- *Same predicate*: of the found pairs, those with the sheet's predicate after the swap. Low for everyone: the sheet
  mostly uses closeMatch, this project picks predicates by ordered tests and rarely uses closeMatch.
- *Not in sheet*: the run's pairs on the sheet's fields that the sheet does not map, including pairs on its "no
  mapping" fields. Not an error count: the sheet keeps only pairs with a clear justification, while the reference
  and the skill also allow conditional rows.
- Example: found 11 of 19 and 9 of 13, so 20 of 32 (62.5 %); same predicate 7 of those 20; the run has 36 pairs on
  the sheet's fields, so 16 are not in the sheet.

## Final mapping files (one per model)

| Model | Attempt | Found (of 32) | Found, train (of 19) | Found, held-out (of 13) | Same predicate (of found) | Not in sheet |
|---|---|---|---|---|---|---|
| Codex + gpt-6.2-sol | 2 | 22/32 | 12/19 | 10/13 | 6/22 | 44 |
| Claude Code + Sonnet 5.5 | 1 | 19/32 | 11/19 | 8/13 | 8/19 | 20 |
| pi + DeepSeek v4.1 flash | 3 | 16/32 | 10/19 | 6/13 | 8/16 | 8 |
| Codex + gpt-6.2-astra (added after iteration 7) | 3 | 22/32 | 13/19 | 9/13 | 8/22 | 56 |
| *Claude Code + Opus 5.5 (author model, not comparable)* | 2 | 21/32 | 12/19 | 9/13 | 7/21 | 30 |
| *Reference 1.7.1 (for scale)* | – | 22/32 | 12/19 | 10/13 | 8/22 | 30 |

## All attempts

| Model | Found (of 32): attempts 1 / 2 / 3 | Same predicate: attempts 1 / 2 / 3 | Not in sheet: attempts 1 / 2 / 3 |
|---|---|---|---|
| Codex + gpt-6.2-sol | 23/32 / 22/32 / 21/32 | 5/23 / 6/22 / 7/21 | 53 / 44 / 36 |
| Claude Code + Sonnet 5.5 | 19/32 / 20/32 / 20/32 | 8/19 / 8/20 / 7/20 | 20 / 23 / 19 |
| pi + DeepSeek v4.1 flash | 14/32 / 19/32 / 16/32 | 6/14 / 7/19 / 8/16 | 7 / 11 / 8 |
| Codex + gpt-6.2-astra (added after iteration 7) | 23/32 / 22/32 / 22/32 | 7/23 / 7/22 / 8/22 | 69 / 32 / 56 |
| *Claude Code + Opus 5.5 (author model, not comparable)* | 22/32 / 21/32 / 18/32 | 7/22 / 7/21 / 7/18 | 34 / 30 / 29 |

The means and ranges of these lines are the (B) table in [BENCHMARK.md](BENCHMARK.md).

## Where the sheet, the reference and the runs disagree

Counts only; the sheet's rows are not quoted here. Counted with `score_curated.py`'s reading functions over the 12
iteration-7 runs and reference 1.7.1.

- **Sheet pairs nobody has.** 9 of the sheet's 32 pairs are in no iteration-7 run and not in the reference. One more
  is in some run but not in the reference. 10 sheet pairs are found by all 12 runs.
- **Pairs the runs have and the sheet does not.** Over the 12 runs, 74 different pairs on the sheet's fields are not
  in the sheet; 20 of them are in at least 7 of the 12 runs, and 16 of those 20 are reference pairs. The reference
  has 30 pairs on the sheet's fields that the sheet does not map, 11 of them on the 10 fields the sheet marks
  "no mapping".
- **Predicates.** Of the 235 found pairs, counted over the 12 runs, the most common difference is sheet closeMatch
  against run narrowMatch (101), then sheet exactMatch against run narrowMatch (19) and sheet closeMatch against run
  exactMatch (18). The reference has the sheet's predicate on 8 of its 22 shared pairs; 10 of the 14 differences are
  closeMatch against narrowMatch.
- **Codex + gpt-6.2-astra.** The counts above are over the 12 runs. With its 3 runs added, the first two figures
  stay the same: 9 sheet pairs are in no run and not in the reference, and 10 are found by all 15 runs.
## Limits

- One sheet, made by other curators for their own purpose; 32 pairs against the reference's 52, so "not in sheet"
  is not the same as wrong.
- The project has not followed some sheet rows (e.g. `itemLocation` → geographic location fields: the sheet reads it
  as the collection place, the project as the current location; [learnings L22](../../docs/learnings.md)).
- The sheet is not public yet, so these numbers can be checked only by someone who has it.
- Three attempts per model; the final file is the median-recall attempt against 1.7.1, not against the sheet.
- Counted by script; no person has checked the counts.

