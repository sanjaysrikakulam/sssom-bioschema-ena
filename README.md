# SSSOM crosswalk mapping: a reusable skill, and a first crosswalk (BioSchemas BioSample → ENA ERC000053)

## Start here

| You want to… | Start with |
|---|---|
| **use the crosswalk** | [mapping/coverage_report.md](mapping/coverage_report.md) (every ENA field and which source property feeds it), then [mapping/worked_example.md](mapping/worked_example.md) (which field each value of one record feeds) |
| **build your own mapping** | [docs/new-mapping.md](docs/new-mapping.md) (quick start), then the skill's [SKILL.md](.claude/skills/sssom-crosswalk-mapping/SKILL.md) |
| **review or curate this mapping** | [review/review_record.md](review/review_record.md) (decision, rounds, what the human reviewer should do), then [protocol/conventions.md](protocol/conventions.md) (the rules the rows follow) |
| **look at the benchmark** | [skill-eval/README.md](skill-eval/README.md) |

Short answers to common questions: [docs/faq.md](docs/faq.md). How the pieces fit together:
[docs/approach.md, "Pipeline"](docs/approach.md#pipeline).

## What this is

- **A skill** (`sssom-crosswalk-mapping`) for building crosswalks between metadata schemas.
  - Any source schema → any target schema or field list (e.g. a BioSchemas profile, MIxS, Darwin Core, an ENA
    checklist).
  - It is a set of instructions plus Python scripts that a coding agent (Claude Code, Codex, pi) follows.
  - The output is an [SSSOM](https://mapping-commons.github.io/sssom/) file: a standard table format with one
    mapping per row.
- **The first crosswalk built with it**: BioSchemas
  [BioSample 0.2-DRAFT](https://bioschemas.org/types/BioSample/0.2-DRAFT) → ENA Tree of Life sample checklist
  [ERC000053](https://www.ebi.ac.uk/ena/browser/view/ERC000053), plus a small second set for ENA sample core fields.
- **A blind benchmark of the skill** (`skill-eval/`): up to four agents (three in the latest iteration), plus the
  author model in its own row, rebuilt the crosswalk from the skill alone.

## Why

- Mapping one metadata schema onto another is mostly careful judgement: which field means what, and under which
  condition a property feeds a field.
- The skill makes that process repeatable and checkable:
  - the sources are pinned (URL, date, sha256);
  - every source property and target field gets an explicit decision;
  - the build, validation and coverage report are scripted, so the same decisions always give the same file;
  - an independent review is part of the process.
- It follows the GBH2026 mapping framework: `narrative_guide.txt` and the checklist workbook
  `GBH2026-mapping-checklist.xlsx`.

## Status

- Mapping set **1.7.2**, protocol **1.8.1**: a **draft**. 1.7.0 shortened each row's `value_transformation` and
  changed no pair, predicate or score: rows now say which property feeds which field, and value handling moved to the
  converter notes. 1.7.1 removes the row `identifier → tolid`: `tolid` now comes only from `alternateIdentifier`. 1.7.2 sets that row's `combination` to `alone`, as
  it is now the only `tolid` row. All three are unreviewed.
- Review: **provisional (1 of 2 independent reviews)**. Codex reviewed rounds 01–14 (round 14 was the last Codex round); the human review is pending
  ([review/review_record.md](review/review_record.md)).
- The rows were drafted and reviewed with AI tools. Their SSSOM provenance stays `semapv:UnspecifiedMatching`, with
  an empty author and reviewer ID, until a person has checked every row. Creator name and ORCID are `TODO`.
- Not hosted or published; no record has been submitted to ENA with it.
- Field level only: no value-level mapping (e.g. onto ENA's controlled values) and no executable converter. Rows
  say which property feeds which field and under which condition
  ([protocol/conventions.md, "Scope"](protocol/conventions.md#scope-keys-not-values-protocol-180-owner-decision-b-2026-12-10)); value
  conversion rules are in [docs/converter-notes.md](docs/converter-notes.md) (not reviewed).

## Results

### The ERC000053 crosswalk (set 1.7.2)

| | |
|---|---|
| Source | 60 BioSample 0.2-DRAFT properties: 7 BioSample, 5 BioChemEntity, 37 Sample 0.3-DRAFT, 11 Thing |
| Target | 42 ERC000053 fields: 10 mandatory, 3 recommended, 29 optional |
| Main file | [`mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv`](mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv), 90 rows |
| Matches | 52 rows: 6 `exactMatch`, 38 `narrowMatch`, 4 `broadMatch`, 2 `closeMatch`, 2 `relatedMatch` |
| No match | 37 source properties have no field; 1 field (`depth`) must come from the submitter |
| Mandatory fields | All 10 have a source, each only under a stated condition (status `conditional`) |
| Core-field file | [`mapping/bioschemas-biosample-0.2-draft_to_ena-sample-core.sssom.tsv`](mapping/bioschemas-biosample-0.2-draft_to_ena-sample-core.sssom.tsv), 10 rows (TAXON_ID, SCIENTIFIC_NAME, alias, …) |
| Test records | Converter examples: 223 expected values from 36 invented records ([`mapping/test_records.tsv`](mapping/test_records.tsv)); checked by hand, no script runs them yet |

- Strictness level 2 (how strict a predicate is; levels 1–3), chosen by the project: `exactMatch` is allowed
  when value types differ only in form (e.g. an object → its name). See
  [protocol/conventions.md, P9 (strictness level)](protocol/conventions.md#p9-strictness-level-from-protocol-14).
- Inherited properties get `confidence = base_confidence × 0.75` (a project decision).

### The blind benchmark (iteration 7, the latest)

**Latest skill version: 7.0** (`metadata.version` in
[SKILL.md](.claude/skills/sssom-crosswalk-mapping/SKILL.md); content hash `c7419bf19d2918dcd27495286604da4e1edd2a282d8a444bcd734b2753234ee2`, recorded in
`skill-eval/blind-test/runs/iteration-7/FROZEN.tsv`). Iteration 7 ran this version unchanged.

Three agents (Codex, Sonnet, DeepSeek) each built the whole ERC000053 crosswalk from the skill, the raw sources and
a brief, without seeing this project's mapping, three times each (2026-12-10). Opus, the model that wrote the skill,
ran too and is shown apart. Qwen, in iterations 1–6, was not run in iteration 7 (a project decision). Codex with the
model `gpt-6.2-astra` was added later the same day, with the same inputs and three attempts. Every score is
against this project's own reference set 1.7.1 (52 pairs; the same pairs and predicates as 1.7.2), a draft set
that no person has reviewed yet: the scores show how well a model reproduces it, not expert
judgement. As a second view, the runs are also scored against a human-curated sheet by other
curators (32 pairs; the sheet file is not public yet, the script and scores are).

**How to read this table.** A *pair* is one source property with one ENA field, e.g. `sex → sex`. Each figure adds
up the three attempts first, then divides (pooled).
- *Recall*: the share of the reference's 52 pairs the runs found. Example: 110 of 156 (3 × 52) found = 70.5 %.
- *Strict precision*: the share of the runs' pairs that the reference also has; any other pair counts as wrong.
  Example: 126 pairs asserted, 108 in the reference = 85.7 %.
- *Precision with accepted extras*: the same, but 17 listed pairs that the skill's rules permit and the reference
  lacks are left out of the count (neither right nor wrong). Example: 6 of the 18 other pairs are listed:
  108 / (126 − 6) = 90.0 %.
- *Predicate agreement*: on the pairs both have, the share with the same predicate (for 4 debatable pairs a listed
  second predicate also counts). Example: 100 of 108 shared pairs = 92.6 %.
- *Pass bar*: whether the agent is at least as good as in iteration 5, allowing for its run-to-run spread
  ([the rule](skill-eval/blind-test/BENCHMARK.md#pass-bar)).

| Agent | Recall | Strict precision | Precision with accepted extras | Predicate agreement | Pass bar | Recall in iterations 5 / 6 |
|---|---|---|---|---|---|---|
| Codex + gpt-6.2-sol | 91.7 % | 71.9 % | 79.4 % | 91.6 % | no (strict precision 71.9 % < 75.8 %; precision with accepted extras 79.4 % < 91.3 %) | 84 % / 83 % |
| Claude Code + Sonnet 5.5 | 68.6 % | 88.4 % | 93.9 % | 99.1 % | yes | 68 % / 54 % |
| pi + DeepSeek v4.1 flash | 44.2 % | 92.0 % | 95.8 % | 88.4 % | no (recall 44.2 % < 47.4 %) | 51 % / 33 % |
| Codex + gpt-6.2-astra (added after iteration 7, same inputs) | 91.0 % | 63.4 % | 76.3 % | 97.9 % | no, against Codex's bar (it has no iteration-5 run): strict precision 63.4 % < 75.8 %; precision with accepted extras 76.3 % < 91.3 % | – / – |
| *Claude Code + Opus 5.5 (author model, not comparable)* | 79.5 % | 80.5 % | 85.5 % | 94.4 % | not judged | – / 77 % |

- Iterations 5 and 6 are read against 1.7.1 too, so the last column uses the same yardstick.

Against the human-curated sheet (mean of 3 attempts): *found* = the sheet's 32 pairs the runs also have;
*not in sheet* = run pairs on the sheet's fields that it does not map (the sheet keeps only clearly justified
pairs, so this is not an error count). Example: 20 of 32 found, 16 not in the sheet.

| Agent | Curated pairs found (of 32) | Not in the sheet |
|---|---|---|
| Codex + gpt-6.2-sol | 22.0 (21–23) | 44.3 (36–53) |
| Claude Code + Sonnet 5.5 | 19.7 (19–20) | 20.7 (19–23) |
| pi + DeepSeek v4.1 flash | 16.3 (14–19) | 8.7 (7–11) |
| Codex + gpt-6.2-astra (added after iteration 7) | 22.3 (22–23) | 52.3 (32–69) |
| *Claude Code + Opus 5.5 (author model, not comparable)* | 20.3 (18–22) | 31.0 (29–34) |
| *Reference 1.7.1, for scale* | 22 | 30 |

Details: [skill-eval/blind-test/curated-comparison.md](skill-eval/blind-test/curated-comparison.md).
- Caveats:
  - the reference is this project's own draft, not a gold standard, and no person has reviewed it yet;
  - part of the agreement is the skill teaching the rules the reference follows;
  - three attempts per agent, so differences within an agent's range are noise;
  - the pass bar was fixed before the run; Sonnet meets it, Codex misses it on both precision figures and DeepSeek
    on recall. Codex + gpt-6.2-astra, added later, misses Codex + gpt-6.2-sol's bar on both precision figures. No fix to the skill followed.
- One file per model, picked for human curation (the median-recall attempt):
  [skill-eval/blind-test/final-mappings/](skill-eval/blind-test/final-mappings/README.md).
- Generalisation to other ENA checklists (a separate, unscored test): [GENERALISATION.md](skill-eval/blind-test/GENERALISATION.md).
- What each figure means, ranges per attempt, earlier iterations and all caveats:
  [skill-eval/blind-test/BENCHMARK.md](skill-eval/blind-test/BENCHMARK.md).

## Requirements

| To do this | You need |
|---|---|
| Check this project (`bash reproduce.sh`) | Python 3.10+ with PyYAML; no network |
| Use the skill for a new mapping | the above, plus a coding agent that loads skills; the source and target definitions; the GBH2026 workbook |
| Review a mapping | ideally a second, independent reviewer (another model or a person) |
| Optional second validator | [sssom-py](https://github.com/mapping-commons/sssom-py) 0.4.23 ([docs/checks.md](docs/checks.md)) |

Check Python with `python3 -I -c "import yaml, sys; print(sys.version)"`. The scripts run with `python3 -I`, which
ignores packages installed with `pip --user`.

## Quick start

Check that everything reproduces (works in a temporary folder, changes nothing):

```bash
bash reproduce.sh
```

Expected last line: `All checks passed.` What each check does, how to rebuild a file, and the validators:
[docs/checks.md](docs/checks.md).

## Use the skill

**In this repository** the skill is ready for Claude Code (`.claude/skills/`), Codex and pi (through the symlink
`.agents/skills/sssom-crosswalk-mapping`). Rules for agents working here: [AGENTS.md](AGENTS.md).

**In another project**, copy the folder `.claude/skills/sssom-crosswalk-mapping/` to where your agent looks for
skills:

| Agent | Project location (tested) | Call it |
|---|---|---|
| Claude Code | `.claude/skills/sssom-crosswalk-mapping/` | `/sssom-crosswalk-mapping` |
| Codex CLI | `.agents/skills/sssom-crosswalk-mapping/` | `$sssom-crosswalk-mapping` |
| pi | `.agents/skills/sssom-crosswalk-mapping/` (needs project trust: `/trust` or `--approve`) | `/skill:sssom-crosswalk-mapping` |

- "Tested" means the agent listed the skill when started in a scratch repository (2026-12-08, Claude Code 2.1.334,
  Codex CLI 0.170.0, pi 1.6.0). User-wide locations (e.g. `~/.claude/skills/`) come from each tool's docs and
  were not tested.
- Calling the skill explicitly is safer; automatic selection was not tested.

```bash
mkdir -p myproject/.claude/skills myproject/.agents/skills
cp -r .claude/skills/sssom-crosswalk-mapping myproject/.claude/skills/   # Claude Code
cp -r .claude/skills/sssom-crosswalk-mapping myproject/.agents/skills/   # Codex and pi
```

Then, in the new project folder:
1. Add the source, the target, the GBH2026 workbook and the narrative guide.
2. Ask for an SSSOM crosswalk "following the GBH2026 checklist and narrative guide".
3. Say up front what only you can decide: scope, strictness level (1, 2 or 3), weighting, licence, reviewer.

Step-by-step guide: [docs/new-mapping.md](docs/new-mapping.md).

## Where to go next

| If you want to… | Read |
|---|---|
| see the status of every target field | [mapping/coverage_report.md](mapping/coverage_report.md) |
| see which field each value of one record feeds | [mapping/worked_example.md](mapping/worked_example.md) |
| understand a column or header key | [docs/glossary.md](docs/glossary.md) |
| know why a row is the way it is | [docs/learnings.md](docs/learnings.md), then the row's `comment` in `mapping/curation.main.tsv` |
| read the mapping rules (P5–P12) | [protocol/conventions.md](protocol/conventions.md) |
| write a converter | [docs/converter-notes.md](docs/converter-notes.md) |
| follow how the mapping came about, or see the pipeline | [docs/approach.md](docs/approach.md) |
| find a quick answer | [docs/faq.md](docs/faq.md) |
| read the reviews and their triage | [review/README.md](review/README.md) |
| see what changed between versions | [mapping/comparison/README.md](mapping/comparison/README.md) |
| make your own mapping | [docs/new-mapping.md](docs/new-mapping.md) |
| look at the benchmark | [skill-eval/README.md](skill-eval/README.md) |

## Repository layout

| Folder | What is in it |
|---|---|
| `sources/` | Pinned inputs exactly as downloaded, with `manifest.tsv` (URL, date, sha256, licence). Data only, never executed. |
| `inventory/` | The source and target field lists, extracted from `sources/` by the scripts. |
| `mapping/` | Curation tables (the decisions), set configs, the built SSSOM files, coverage report, worked example, test records, frozen `versions/` and `comparison/`. |
| `protocol/` | Use case, prior art, conventions, checklist answers, the filled workbook and `protocol.md`. |
| `review/` | Every mapping review round: prompt, report, triage; `review_record.md`. |
| `docs/` | FAQ, approach (with the pipeline diagram), how-to, glossary, learnings, checks, diff tool. |
| `.claude/skills/sssom-crosswalk-mapping/` | The skill: `SKILL.md`, `scripts/`, `references/`, `assets/`, `tests/`. |
| `skill-eval/` | Tests of the skill: an early with/without smoke test and the blind benchmark. |
| `AGENTS.md`, `CLAUDE.md` | Rules for coding agents working in this repository. |
| `reproduce.sh` | Re-runs all checks without changing anything. |

Each folder has its own `README.md`.

## Licences

- **Mapping files** (`*.sssom.tsv`): CC BY 4.0, declared in their headers and confirmed by the project.
- **Code, skill, tests and docs**: MIT License ([LICENSE](LICENSE)), except the files below.
- **Source definitions keep their own terms** (see [sources/manifest.tsv](sources/manifest.tsv)), also where they
  are copied under `skill-eval/` and `mapping/versions/`:
  - BioSchemas is published under CC BY-SA 4.0;
  - schema.org type pages: CC BY-SA 3.0;
  - ENA XSDs: Apache-2.0; the ERC000053 XML: EMBL-EBI terms of use;
  - SSSOM schema: CC BY 4.0 (also copied into the skill's `assets/`);
  - the three lookup-evidence files: the ENVO term record is CC0 1.0 (served by EMBL-EBI OLS, whose terms add no
    restriction); the NCBI BioCollections code lists carry no NCBI restriction (credit NCBI BioCollections). Details
    in [sources/manifest.tsv](sources/manifest.tsv).
- `narrative_guide.txt` and `GBH2026-mapping-checklist.xlsx` are the GBH2026 hackathon materials; their authors set
  their terms.
- The `mapping_set_id` (`https://w3id.org/gbh2026/...`) is a placeholder and has not been registered.

## Contributors

TODO: add contributors.

To cite this repository, use [CITATION.cff](CITATION.cff) (its author list is also a `TODO`).
