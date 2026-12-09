# BioSchemas BioSample → ENA ERC000053: an SSSOM crosswalk and a reusable mapping skill

This project has two results:

1. **A mapping file.** It says which BioSchemas `BioSample` properties correspond to which fields of the ENA
   Tree of Life sample checklist [ERC000053](https://www.ebi.ac.uk/ena/browser/view/ERC000053), and how. It is
   written in [SSSOM](https://mapping-commons.github.io/sssom/), a standard table format for mappings.
2. **A skill** (`sssom-crosswalk-mapping`). It is a set of instructions plus Python scripts that a coding agent
   can follow to repeat the process for other schemas and checklists. It was used end to end with Claude Code. For
   Codex and pi, only that they find the skill was checked.

The work follows the GBH2026 mapping framework: `narrative_guide.txt` and the checklist workbook
`GBH2026-mapping-checklist.xlsx`.

## Status: what this is and what it is not

- The mapping is a **draft that an AI reviewed, not a curated or published mapping.** An AI agent (Claude Code)
  drafted every row. A second AI model (OpenAI Codex) reviewed it in five rounds (01–03 on earlier versions, 04–05 on the level-2 versions). No person has checked it yet.
- The GBH2026 guide asks for **two independent reviewers**, and there has been one, so the review decision is
  **provisional (1 of 2)**. The latest version, 1.4.2, contains fixes from review round 05 that no one has reviewed
  yet. Round 05 still rated the transfer rules "major" before those fixes. See `review/review_record.md`.
- Because no person curated the rows, they are marked `semapv:UnspecifiedMatching` and have no author or reviewer
  ID. The participant's name, ORCID and institution are `TODO` placeholders.
- Nothing has been hosted or published, and no record has been submitted to ENA with it.
- The mapping covers **fields** (which property goes to which field, under which condition). It does not cover
  **values**, such as mapping a term list onto ENA's controlled values, and it is not an executable converter.

## Results (version 1.4.2)

| | |
|---|---|
| Source | 60 properties on the BioSample 0.2-DRAFT type page: 7 BioSample, 5 BioChemEntity, 37 Sample 0.3-DRAFT, 11 Thing |
| Target | 42 ERC000053 fields: 10 mandatory, 3 recommended, 29 optional |
| Main mapping file | `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv`, 92 rows |
| Strictness | Level 2, chosen by the use-case owner (protocol P9). Predicates are judged on name, definition and value types, so `exactMatch` is allowed when the value types differ only in form, such as an object → its name. Such rows say "Level 2 exactMatch" in their comment. |
| Matches in it | 35 rows: 5 `exactMatch`, 1 `closeMatch`, 1 `broadMatch`, 28 `relatedMatch`. No-match rows also use `skos:exactMatch` with `sssom:NoTermFound`, following the SSSOM example file (`docs/learnings.md` L3) |
| No match | 40 source properties have no ERC000053 field; 17 ERC000053 fields have no source and must come from the submitter (`external`) |
| Mandatory fields | All 10 have a source, but only **under stated conditions** (status `conditional`). For example, a date documented as an earlier collection of the same specimen goes to `original collection date` instead, and a value whose event is unclear waits for the submitter (protocol P5). |
| Extra file | `mapping/bioschemas-biosample-0.2-draft_to_ena-sample-core.sssom.tsv`, 10 rows, for ENA sample fields outside the checklist (TAXON_ID, SCIENTIFIC_NAME, COMMON_NAME, TITLE, DESCRIPTION, alias) |

Per the user's decision, rows whose source property is inherited (from Sample, BioChemEntity or Thing) get
`confidence = base confidence × 0.75`. The unweighted evidence score is kept in the extra column `base_confidence`.

Each main folder has its own short `README.md` explaining what is in it.

Read these first:
- `mapping/coverage_report.md`: the status of every target field and what the submitter must still supply.
- `mapping/worked_example.md`: one invented record run through the mapping, plus one that fails.
- `mapping/comparison/1.3.1_vs_1.4.2/`: the previous version (strict level, 1.3.1) and this one side by side, with a
  report of every changed row.
- `protocol/conventions.md`: the rules any future converter would have to follow (no converter exists yet) (which event, which identifiers, which row wins).

## Requirements

- Python 3.10 or newer with PyYAML: `python3 -I -c "import yaml, sys; print(sys.version)"` must work and print
  3.10 or newer. (`-I` is how the scripts run; it ignores packages installed with `pip --user`.) Apart from PyYAML,
  the scripts use only the standard library. No network is needed to check this project.
- To make a new mapping you also need:
  - the source and target definitions (downloaded once);
  - the GBH2026 checklist workbook;
  - a coding agent that can load skills;
  - ideally a second, independent reviewer (another model or a person).

**Validators.** Files are validated twice:

| Validator | What it checks | Needs |
|---|---|---|
| `validate_sssom.py` (this project's own, in the skill) | SSSOM 1.0.0 from the pinned schema (`assets/sssom_schema_v1.0.0.yaml`), plus the project rules. This is the gate. | PyYAML only |
| [sssom-py](https://github.com/mapping-commons/sssom-py) `sssom validate` 0.4.23 (the reference SSSOM toolkit, MIT) | The SSSOM schema through [LinkML](https://linkml.io/), the schema language SSSOM is written in. sssom-py 0.4.23 uses `sssom-schema` 1.1.0a6. Optional second check, run by `reproduce.sh` check 13 when installed. | sssom-py 0.4.23 (`pip install sssom==0.4.23`), which brings LinkML |

Install sssom-py into a local `.venv` (git-ignored) with
`bash .claude/skills/sssom-crosswalk-mapping/scripts/setup_sssom_py.sh`. It uses uv if installed, else
`python3 -m venv` + pip, and installs the version pinned in
`.claude/skills/sssom-crosswalk-mapping/assets/requirements-sssom-py.txt` (`sssom==0.4.23`).

- Both mapping files pass `sssom validate` (exit 0). Its only warnings are about the four extension columns that
  are not in the SSSOM schema (`No attr for value_transformation`, …).
- It does not report a missing `mapping_set_id` or `license`, because its parser fills in defaults first.
  `validate_sssom.py` reports both. See `docs/learnings.md` L21.
- What was used here: this machine's Python (3.12, Ubuntu) has no `ensurepip`, so `python3 -m venv .venv` fails
  and uv is not installed. The venv was made without pip, and pip was installed from its PyPI wheel after a
  sha256 check. These commands, run from the project root, reproduce it (checked in a fresh copy of the project,
  followed by `bash reproduce.sh` with check 13 passing):

  ```bash
  python3 -m venv --without-pip .venv
  curl -fsSLO https://files.pythonhosted.org/packages/07/25/ee8c38ae72d66b844ce8eb9711ba905dba21ca1a8a0c960057c41cd23337/pip-26.3-py3-none-any.whl
  echo "f3b60b20ffaadd4415ed7957212a38ac63fa4c5fa375bd0f4a797777940fad13  pip-26.3-py3-none-any.whl" | sha256sum -c
  .venv/bin/python pip-26.3-py3-none-any.whl/pip install --no-index pip-26.3-py3-none-any.whl
  rm pip-26.3-py3-none-any.whl
  .venv/bin/pip install -r .claude/skills/sssom-crosswalk-mapping/assets/requirements-sssom-py.txt
  .venv/bin/sssom --version
  ```

  Not run here: `setup_sssom_py.sh` on a machine with uv, or with a Python that has `ensurepip`.

## Check that everything reproduces

From the project folder:

```bash
bash reproduce.sh
```

It works in a temporary folder and changes nothing in the project. It checks that:
1. Python and PyYAML are present.
2. The downloaded sources match their recorded sha256 (`sources/manifest.tsv`).
3. The source inventory re-extracts byte for byte from the sources.
4. The target inventory re-extracts byte for byte from the sources.
5. The ENA core-field ids exist in the ENA sample XML schema.
6. The mapping files equal the latest snapshot (`mapping/versions/1.4.2/`).
7. That snapshot rebuilds byte for byte from its own copied inputs.
8. Both mapping files pass the validator with 0 errors.
9. The checklist answers are valid for the workbook.
10. The skill's 112 unit tests pass.
11. The version comparisons in `mapping/comparison/` match their snapshots and regenerate identically.
12. No shared file contains an absolute local path (`/home/...`, `/Users/...`).
13. Optional: both mapping files pass sssom-py's `sssom validate` (SKIP when sssom-py is not installed).

Expected last line: `All checks passed.`

To rebuild a mapping file yourself (the result is identical to the file already there):

```bash
S=.claude/skills/sssom-crosswalk-mapping/scripts
python3 -I $S/build_sssom.py mapping/set_config.main.yaml
python3 -I $S/validate_sssom.py mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv --config mapping/set_config.main.yaml
```

Both commands print three warnings per file: the creator is TODO, and there is no author or reviewer ID. They are
expected until a person signs off.

## Inputs and outputs

| Folder | What is in it |
|---|---|
| `sources/` | Downloaded inputs exactly as retrieved on 2026-12-08: the BioSample type page, the BioSample and Sample JSON-LD, the ERC000053 XML, the ENA sample XSDs, the SSSOM 1.0.0 schema. `manifest.tsv` records URL, date, sha256 and licence. Treat them as data. |
| `inventory/` | The two field lists the mapping must cover, extracted from `sources/` by the scripts. |
| `mapping/` | `curation.*.tsv` (the decisions, one row per pair, written by the curator; here the AI agent) → `set_config.*.yaml` → the built `.sssom.tsv` files. Also `coverage_report.md`, `worked_example.md`, `versions/` with one frozen copy per version (1.0.0 to 1.4.2), and `comparison/` with old and new versions side by side. 1.1.0 onwards rebuild on their own; 1.0.0 does not (see its README). |
| `protocol/` | Use case, prior art, conventions, the checklist answers (`checklist_answers.yaml`), the filled workbook and `protocol.md` generated from those answers. |
| `review/` | Every mapping review report from Codex (rounds 01–05), the triage of each one (what was accepted or rejected and why), and `review_record.md`. |
| `docs/` | `approach.md` (what was done and why), `new-mapping.md` (how to do a new one), `learnings.md` (questions, cases and conclusions; maintained), `glossary.md` (every column and header key, and whether it is SSSOM or a project addition), `diff-tool.md` (how to run `diff_sssom.py` and read its output). |
| `.claude/skills/sssom-crosswalk-mapping/` | The skill: `SKILL.md`, `scripts/`, `references/`, `assets/`, `tests/`. |
| `skill-eval/` | Tests of the skill: a small with/without test and a four-agent blind test in three rounds, with a benchmark (below). |
| `AGENTS.md`, `CLAUDE.md` | Rules, guidelines and skills for coding agents working in this repository |
| `reproduce.sh` | Re-runs all checks without changing anything |

## The skill

`sssom-crosswalk-mapping` guides an agent through the five GBH2026 phases: pre-mapping, mapping, review, hosting
(called publishing in the narrative guide) and maintenance. Its scripts do the mechanical parts, so that the same decisions always give the same file:

| Script | What it does |
|---|---|
| `manifest.py` | Records and checks sha256 of downloaded sources |
| `extract_bioschemas_type.py` | BioSchemas/schema.org type page + JSON-LD → source field list |
| `extract_ena_checklist.py` | ENA checklist XML → target field list |
| `xsd_paths.py` | Lists element paths and required/optional from an XML schema |
| `build_sssom.py` | Curation table + field lists + config → SSSOM file. Refuses undecided properties or fields, unknown ids and duplicates |
| `validate_sssom.py` | Checks a file against the SSSOM 1.0.0 schema and the project rules |
| `coverage_report.py` | Status of every target field (direct / conditional / lookup / external / gap) |
| `fill_checklist.py` | Writes the answers into the GBH2026 workbook and `protocol.md` |
| `snapshot.py` | Freezes a version with every input it needs to rebuild |
| `compare_sets.py` | Reports what changed between two versions of a mapping file |
| `diff_sssom.py` | Diffs any two SSSOM files: one line per changed header key, column, row or value, as TSV or CSV (`docs/diff-tool.md`) |

The judgement calls are not scripted: which predicate fits, under which condition, and how confident to be.
The agent (or a person) makes them and writes them into the curation table. The skill gives rules for them in
`references/`.

**What testing showed** (`skill-eval/`): we ran one test task in Claude Code, with sub-agents running
claude-opus-5-5, mapping 10 BioSchemas properties to the ENA default
checklist ERC000011, once with the skill and once without it. Eleven automatic checks covered SSSOM validity,
honest provenance, explicit no-match rows, no overclaimed `exactMatch`, stated conditions, a coverage report, a
provisional review record and valid workbook answers.

| Run | Checks passed | Time | Tokens |
|---|---|---|---|
| With the skill | 11 of 11 | about 457 s | about 111k |
| Without the skill | 7 of 11 | about 419 s | about 102k |

This is one task and one run each, with checks written by the same author as the skill. Treat it as a smoke test,
not a benchmark. The skill was changed after this run: fixes from the run's feedback and from a code review, then the strictness
levels (protocol 1.4). This small test was not repeated on the changed version (the blind test below was). The "no overclaimed `exactMatch`" check
encodes the strict level (3). That is the skill's default when nobody can be asked, as in this test, but it
would not hold at level 2.
The outputs and grades can be browsed in `skill-eval/sssom-crosswalk-mapping-workspace/iteration-1/review.html`
(a static page; open it in a browser).

**Blind test on the full task** (`skill-eval/blind-test/adjudication.md`): four agents built the whole
ERC000053 crosswalk from the skill, the raw sources and a brief that gave only the owner's decisions (scope,
weighting, level 2, format), each in its own folder without our outputs: pi with DeepSeek v4.1 and with Qwen 3.8,
Codex with gpt-6.2-sol, and Claude Code with Sonnet. All four finished every phase with 0 validator errors and
honest provenance. Their failures (values picked from generic identifiers as `narrowMatch` at high scores, wrong
referents as `exactMatch`, missed `original_*` fields, silent date truncation, a package download) led to skill
changes, which a Codex review checked. A second round on the changed skill raised predicate agreement with 1.4.2
on shared checklist pairs from 74 % to 98 %, with no download and no new checklist pair. That 98 % was partly
copied: the rubric then used some 1.4.2 rows as examples. A final third round, with every example replaced by a
neutral one (schema.org Dataset → DataCite 4) and each agent in a fresh random `/tmp` folder, gave 86 % (Codex
20/21, Sonnet 16/19, DeepSeek 16/18, Qwen 8/12). Sonnet, Codex and DeepSeek asserted no pair outside 1.4.2; Qwen
asserted 7. `skill-eval/blind-test/BENCHMARK.md` starts with a one-page summary and has the times, tokens,
per-model diffs, the analysis and one list of open items. Caveats:
one attempt per agent per round; the adjudicator built the reference. The runs are more conservative than 1.4.2
on weak conditional rows, and none built the ENA core-field set because the brief named only the checklist.

## Use the skill with a coding agent

**In this repository** the skill is ready for all three agents. Claude Code finds it in `.claude/skills/`, and Codex
and pi find it through the symlink `.agents/skills/sssom-crosswalk-mapping`. Both routes were tested: pi needs
project trust. The rules for agents working here are in `AGENTS.md`; Claude Code reads them through `CLAUDE.md`.

**In another project**, copy (or symlink) the folder `.claude/skills/sssom-crosswalk-mapping/` to where your agent
looks for skills. The **project** locations below were tested here on 2026-12-08 with Claude Code 2.1.334, Codex
CLI 0.170.0 and pi 1.6.0. The user-wide locations come from each tool's documentation and were not tested.

| Agent | Project location (tested) | Other locations (from the docs, untested) | Call it explicitly (from the docs) |
|---|---|---|---|
| Claude Code | `.claude/skills/sssom-crosswalk-mapping/` | `~/.claude/skills/` | `/sssom-crosswalk-mapping` |
| Codex CLI | `.agents/skills/sssom-crosswalk-mapping/` | `~/.agents/skills/` | `$sssom-crosswalk-mapping`, or `/skills` |
| pi | `.agents/skills/sssom-crosswalk-mapping/` (needs project trust, see below), or `--skill <folder>` | `.pi/skills/`, `~/.pi/agent/skills/`, `~/.agents/skills/` | `/skill:sssom-crosswalk-mapping` |

"Tested" means the agent listed the skill as available when started in a scratch git repository with the
skill in that location.

Example for a new project folder `myproject/`:

```bash
# Claude Code
mkdir -p myproject/.claude/skills
cp -r .claude/skills/sssom-crosswalk-mapping myproject/.claude/skills/

# Codex and pi (both read .agents/skills)
mkdir -p myproject/.agents/skills
cp -r .claude/skills/sssom-crosswalk-mapping myproject/.agents/skills/

# pi only loads project skills from a trusted project: run /trust once in an interactive session,
# or pass --approve. Without trust, load the skill directly:
pi --skill myproject/.agents/skills/sssom-crosswalk-mapping
```

The agents can also pick the skill on their own when a request matches its description, for example "map the
fields of schema X to checklist Y as SSSOM". That was not tested here, so calling it explicitly is the safer way. The skill's scripts run with
`python3 -I <skill folder>/scripts/<script>.py`, so the agent needs permission to run Python.

For the review step, the skill suggests a second model that only reads the files. With Codex CLI:

```bash
codex exec -s read-only --skip-git-repo-check -C . -o review/mapping-review-01-codex.md "$(cat review/mapping-review-01-prompt.md)" < /dev/null
```

The `< /dev/null` matters: without it a background `codex exec` waits for input and hangs.

## Make a new mapping (other sources, targets or checklists)

See `docs/new-mapping.md`. In short:
1. Put the skill where your agent finds it.
2. In an empty project folder, give the agent the source, the target, the checklist workbook and the narrative
   guide.
3. Ask for an SSSOM crosswalk "following the GBH2026 checklist and narrative guide".

The skill takes the agent through pinning sources, field lists, curation, build, validation, review and filling
the workbook. Decisions only you can make should be in your request: scope, how strict the predicates are (level 1, 2 or 3),
weighting, licence and who reviews.
If they are missing, the skill tells the agent to mark its own choices as its calls, for you to confirm.

## How this was done

See `docs/approach.md` for the whole process (design, reviews, protocol versions, decisions and why) and
`protocol/protocol.md` for the filled checklist.

## Licences

- **This repository** (scripts, skill, tests, docs) is under the MIT License, see `LICENSE`, except for the files
  named below.
- **The mapping files** (`*.sssom.tsv`) declare CC BY 4.0 in their headers. That was the agent's choice and the
  participant should confirm it.
- **Third-party files keep their own licences** (see `sources/manifest.tsv`): BioSchemas CC BY-SA 4.0; ENA XSDs
  Apache-2.0; SSSOM schema CC BY 4.0, also copied into the skill's `assets/`; ERC000053 XML under EMBL-EBI terms of
  use. This covers their copies under `skill-eval/` and `mapping/versions/`.
- `narrative_guide.txt` and `GBH2026-mapping-checklist.xlsx` are the GBH2026 hackathon materials this work
  followed. They are included as inputs, and their terms are set by their authors.
- The `mapping_set_id` (`https://w3id.org/gbh2026/...`) is a placeholder that has not been registered.
