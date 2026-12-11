# skill-eval/blind-test/final-mappings/

## What this folder is
One SSSOM mapping file per model from the blind benchmark's iteration 7 (Codex + gpt-6.2-sol, Claude Code + Sonnet 5.5, pi + DeepSeek v4.1 flash and
Claude Code + Opus 5.5; Qwen was not run in iteration 7; Codex + gpt-6.2-astra was added later with the same inputs), kept for a person to curate and to compare
with a human-curated sheet. Each file is an unchanged copy of one blind run: a draft made by the agent, not reviewed.
The benchmark itself is described in [../BENCHMARK.md](../BENCHMARK.md).

## Which attempt is chosen, and why
Each model ran three attempts. The file here is the attempt with the **median recall** against reference 1.7.1.
When two attempts have the median recall, the one with the **higher strict precision** wins; if they tie again, the
lower attempt number. Only `ok` attempts count; with two ok attempts, both are candidates and the tie rule decides.

Why this rule:
- The median attempt is the typical result. Picking the best attempt would flatter the model; the worst would
  understate it.
- Recall varies most between attempts, so it is the figure to centre on.
- On a tie, higher precision means fewer wrong pairs for the curator to remove.

The figures come from `../benchmark.json` and are not recomputed. `SELECTION.tsv` records the attempt chosen, its
figures, the source path and the sha256 of each copy. `SOURCES.tsv` holds the same choice with the recall of all
three attempts, so you can see where the chosen one sits.

## Files

| File | Model | Attempt | Source run | Recall | Strict precision |
|---|---|---|---|---|---|
| `codex.sssom.tsv` | Codex + gpt-6.2-sol | 2 | `../runs/iteration-7/attempt-2/codex/` | 92.3 % | 72.7 % |
| `sonnet.sssom.tsv` | Claude Code + Sonnet 5.5 | 1 | `../runs/iteration-7/attempt-1/sonnet/` | 69.2 % | 92.3 % |
| `pi-deepseek.sssom.tsv` | pi + DeepSeek v4.1 flash | 3 | `../runs/iteration-7/attempt-3/pi-deepseek/` | 40.4 % | 87.5 % |
| `opus.sssom.tsv` | Claude Code + Opus 5.5 (author model, not comparable) | 2 | `../runs/iteration-7/attempt-2/opus/` | 78.8 % | 80.4 % |
| `codex-astra.sssom.tsv` | Codex + gpt-6.2-astra (added after iteration 7, same inputs) | 3 | `../runs/iteration-7/attempt-3/codex-astra/` | 90.4 % | 60.3 % |
| `SELECTION.tsv` | how each file was chosen (one line per file), written by `../pick_final_mappings.py` | | | | |
| `SOURCES.tsv` | the same choice, with the recall of every attempt | | | | |

- Each `.sssom.tsv` is the run's ERC000053 file. A run that also built an ENA core-field set has a second copy,
  `<model>.core.sssom.tsv`. None of the five chosen runs built one, so there is no such copy here.
- Recall and strict precision are against reference 1.7.1 (52 pairs); what they mean:
  [../BENCHMARK.md](../BENCHMARK.md#how-to-read-this-table).
- The run's own notes, curation table and coverage report stay in the source run folder.

To check the choice from the repository root, without touching this folder (it writes into a new folder in `/tmp`;
`--dry-run` only prints the choice; without `--out` it writes here and refuses to overwrite unless `--force`):

```bash
python3 -I skill-eval/blind-test/pick_final_mappings.py --iteration 7 --ref 1.7.1 --out /tmp/final-mappings-check
```

The copies it writes are byte-identical to the files here (checked 2026-12-10; after Codex + gpt-6.2-astra was added, the
script was run once more into this folder with `--force`: the four earlier files and their `SELECTION.tsv` lines
came out unchanged). `SOURCES.tsv` is not written by the
script.

## How to compare a file
All commands run from the repository root. `M` is the model name and `K` its attempt (from `SELECTION.tsv`).
Output goes to `/tmp`, so nothing in the repository changes.

```bash
B=skill-eval/blind-test; S=.claude/skills/sssom-crosswalk-mapping; M=sonnet; K=1   # example values
R=$B/runs/iteration-7/attempt-$K/$M
```

**1. Compare with the curated sheet.** The curated sheet is a crosswalk ERC000053 → BioSample that other
curators made by hand (sheet 1, 32 pairs). **You need the sheet file, and it is not in this repository**: it stays
with the maintainers until its curators agree to publish it. The script is published:
[`../score_curated.py`](../score_curated.py). Give it the sheet (a TSV export of sheet 1) with `--sheet` or the
environment variable `CURATED_SHEET`; `--split` (or `CURATED_SPLIT`) adds the counts per half of the sheet.

```bash
python3 -I $B/score_curated.py --sheet /path/to/curated_sheet1.tsv \
  $B/final-mappings/codex.sssom.tsv $B/final-mappings/sonnet.sssom.tsv $B/final-mappings/pi-deepseek.sssom.tsv \
  $B/final-mappings/opus.sssom.tsv $B/final-mappings/codex-astra.sssom.tsv
```

It prints a TSV table to the screen, one line per file: `found` (the sheet's mapped pairs the file also has, of
32), `same_pred` (of those, how many have the sheet's predicate; the sheet's broadMatch and narrowMatch are swapped
first, because it reads field → property) and `not_in_sheet` (the file's pairs on the sheet's fields that the sheet
does not map; not an error count). Give it only checklist files, not `*.core.sssom.tsv`. Without a sheet it stops
with a usage error. The published scores are in [../curated-comparison.md](../curated-comparison.md).

**2. Check that the file is valid SSSOM** (format only, not whether the mapping is right):

```bash
python3 -I $S/scripts/validate_sssom.py $B/final-mappings/$M.sssom.tsv --schema $S/assets/sssom_schema_v1.0.0.yaml
```

**3. Compare with the reference set 1.7.1**, pair by pair (coverage, predicate counts, pairs only in one side,
predicate differences). `compare_blind.py` reads every `*.sssom.tsv` in the folder it is given, so give it the
source run folder, not this folder; the copy here is identical (sha256 in `SELECTION.tsv`). The same report is
already in `../reports/iteration-7/attempt-K/<model>.md`.

```bash
python3 -I $B/compare_blind.py $R "$M (iteration 7, attempt $K)" --ref 1.7.1 --out /tmp/$M-vs-1.7.1.md
```

**4. Row by row against 1.7.1** (decision columns only: predicate, confidence, disposition, combination; the
run's identifiers are rewritten to the reference's by name):

```bash
python3 -I $B/diff_runs.py reference@1.7.1 $R --set checklist --old-name reference-1.7.1 --new-name $M-it7 \
  --out /tmp/$M-vs-1.7.1.diff.md
```

**5. After curating, list your changes.** Edit a copy, never the file here, then:

```bash
python3 -I $S/scripts/diff_sssom.py $B/final-mappings/$M.sssom.tsv /path/to/your-copy.sssom.tsv \
  --ignore mapping_date --out /tmp/$M-curation-changes.tsv
```

One line per changed value, added or removed row (exit status 1 means there are differences). How to read it:
[docs/diff-tool.md](../../../docs/diff-tool.md).

## Checklist for the curator
For each file:
1. Validate it (step 2). A file with errors is reported as such, not fixed silently.
2. Read the run's `NOTES.md` in the source folder: what the agent did and what it left open.
3. Pairs only in the run (step 3, "Only in …"): is each one right? Note those that the reference should have.
   Pairs listed in `../accepted-extras-1.7.1.tsv` were already judged permissible by the skill's rules.
4. Pairs only in the reference: did the run miss them, or is the reference row doubtful? The four rows in
   `../doubtful-1.7.1.tsv` are known to be rarely found.
5. Pairs in both with another predicate (step 3 or 4): which one is right at strictness level 2
   ([protocol/conventions.md, P9](../../../protocol/conventions.md))?
6. For every positive row: does `value_transformation` say where the value comes from and under which condition,
   and does `comment` say why the match holds?
7. Compare with the curated sheet (step 1; needs the sheet file) and note where the sheet, the reference and the run disagree.
8. Record your corrections in a copy and list them with step 5. Record who checked what in
   `review/review_record.md`; do not change the provenance of these files (`semapv:UnspecifiedMatching`) until a
   person has checked every row.
