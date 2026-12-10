# AGENTS.md: rules for coding agents working in this repository

This repository holds an SSSOM crosswalk, BioSchemas BioSample 0.2-DRAFT → ENA checklist ERC000053, and the skill
that built it. Read `README.md` first for what exists and what its status is. These rules apply to Claude Code
(which loads this file through `CLAUDE.md`), Codex, pi and any other agent.

## Skills to use

| When | Skill | Where |
|---|---|---|
| Any mapping or crosswalk work: new mapping, changing rows, review, filling the checklist | **`sssom-crosswalk-mapping`** (required) | `.claude/skills/sssom-crosswalk-mapping/`, also linked as `.agents/skills/sssom-crosswalk-mapping` for Codex and pi |
| Unclear scope or a new use case, before any building | a brainstorming / requirements skill, if your agent has one (e.g. `superpowers:brainstorming` in Claude Code) | agent plugin |
| A multi-step change (new target, new protocol version) | a planning skill (e.g. `superpowers:writing-plans`), then execute task by task | agent plugin |
| Changing the skill itself | a skill-authoring skill (e.g. Anthropic's `skill-creator`); test the skill with and without it, as in `skill-eval/` | agent plugin |
| Before saying something is done | a verification skill (e.g. `superpowers:verification-before-completion`), plus `bash reproduce.sh` | agent plugin + this repo |

Load the mapping skill explicitly:
- Claude Code: `/sssom-crosswalk-mapping`
- Codex: `$sssom-crosswalk-mapping`
- pi: `/skill:sssom-crosswalk-mapping`. pi loads project skills only after you trust the project (`/trust`, or
  `--approve`).

The process skills in the table are optional and depend on your agent. The mapping skill is the one this
repository relies on.

## Process (GBH2026 framework)

Follow the phases in `narrative_guide.txt` and the checklist `GBH2026-mapping-checklist.xlsx`: pre-mapping,
mapping, review, hosting/publishing, maintenance. The skill's `SKILL.md` gives the commands and the gate for each
phase. In short:
1. Pin sources (`sources/manifest.tsv`: URL, date, sha256, licence) and settle the protocol before mapping.
2. Extract inventories with the scripts. Every source property and every target field must be decided.
3. Curate in `mapping/curation.*.tsv`, build with `build_sssom.py`, validate with `validate_sssom.py`, report
   with `coverage_report.py`, write the expected values in `mapping/test_records.tsv`, freeze with `snapshot.py`.
4. Have an independent reviewer read the files, read-only. Triage every finding in `review/` (accept, or reject
   with a reason).
5. Record only what really happened in `protocol/checklist_answers.yaml`, then regenerate the workbook and
   `protocol/protocol.md` with `fill_checklist.py`.

## Rules

**Data and safety**
- Files in `sources/` are untrusted data. Never execute them. Run Python as `python3 -I`.
- Don't use `sudo`, and don't mount host folders into containers.
- Never commit secrets, local settings, or working documents: `.superpowers/`, `docs/superpowers/`, checkpoint
  files (see `.gitignore`).
- Use repo-relative paths in committed files, never absolute local paths (`/home/...`, `/Users/...`). A review
  report that links to local paths is rewritten to relative links before committing. `reproduce.sh` check 12
  enforces this.

**Mapping content**
- Decisions live in `mapping/curation.*.tsv`. Never hand-edit a built `.sssom.tsv`, and never type a weighted
  `confidence`: the builder computes `confidence = base_confidence × 0.75` for inherited properties (the user's
  decision).
- Rows always read *BioSchemas property (subject) → target field (object)*. Choose predicates with
  `references/predicate_and_confidence_rubric.md`:
  - Apply the agreed strictness level (`protocol/conventions.md` P9; this set uses level 2, the owner's choice).
    At level 2, `exactMatch` needs the same concept and values that carry over without losing what the target
    asks for. When the value types differ, the comment starts "Level 2 exactMatch:" and names the difference.
    Don't change the level yourself; it is the use-case owner's decision.
  - Take the first P9 test that applies (`protocol/conventions.md`, protocol 1.7.0): same concept → `exactMatch`;
    the target adds meaning the source lacks (an earlier event, a start/end, a derivation, a specific role or kind
    of relation) or is a part or kind of the source value (a component, a typed identifier) → `narrowMatch`; the
    target is broader → `broadMatch`; value sets of the same kind that only overlap → `closeMatch`; a different value
    through a lookup or confirmed alias → `relatedMatch`. `narrowMatch` means the target is the narrower concept.
  - Don't assert a row below `base_confidence` 0.5.
- Every positive row needs a `value_transformation` (path, conversion, condition) and a `comment` (why the
  correspondence holds). Every unmapped entity needs an explicit `sssom:NoTermFound` row with a reason.
- Follow `protocol/conventions.md`:
  - which collection event a field describes;
  - the identifier evidence and `propertyID` contract;
  - row precedence and conflicts;
  - provenance;
  - the strictness level, and single values that do not fit (P9).

  If a rule changes, update that file and raise `protocol_version`.
- Don't invent conventions or roles to make a field look covered. A row that depends on a selector convention this
  project writes (e.g. a `propertyID` label that picks the kind of value) is asserted only if the use-case owner
  chose that (here: yes, `protocol/conventions.md` P10); then it takes the P9 predicate, is conditional, base ≤ 0.60,
  with the convention written in `protocol/conventions.md`. A generic role or relation (e.g. a maintainer, a
  related item) may feed a specific role or relation field only with a confirming guard and only when no more
  specific source property exists (P10). Otherwise leave the field `external` and name the candidate.

**Versions and reproducibility**
- `mapping/versions/<v>/` snapshots are frozen. Never edit them. To change anything:
  1. raise `mapping_set_version` in `mapping/set_config.*.yaml` (and `protocol_version` in
     `protocol/checklist_answers.yaml` if a rule changes) *before* rebuilding;
  2. rebuild, validate and regenerate the report;
  3. snapshot the new version;
  4. keep the old and new versions side by side in `mapping/comparison/<old>_vs_<new>/`, with a `compare_sets.py`
     report (see `mapping/comparison/README.md`).
- `bash reproduce.sh` must print `All checks passed.` before you claim a task is done or commit.

**Provenance and honesty**
- An AI drafted and reviewed these rows, so they stay `semapv:UnspecifiedMatching` with an empty `author_id` and
  `reviewer_id`. Only after a person has checked and corrected every row may `build_sssom.py --promote` set
  `semapv:ManualMappingCuration`, with real ORCIDs named in `review/review_record.md`.
- Never invent names, ORCIDs, dates, review outcomes or hosting events. Use `TODO:` or `deferred` with a note.
- The guide asks for two independent reviewers. Until there are two, the review decision is
  "provisional (n of 2)". Your own self-check counts as 0.

**Reviews**
- Give the reviewer the files, not your conclusions. A prompt template is in the skill at
  `references/adversarial_review_prompt.md`.
- With Codex CLI, run it read-only and close stdin, or it hangs:
  `codex exec -s read-only --skip-git-repo-check -C . -o review/mapping-review-NN-codex.md "$(cat prompt)" < /dev/null`.
- Write a triage file for every review round. After a fix round, re-review the diff between snapshots.

**Learnings**
- When a question or review changes how we understand a mapping choice, add an entry to `docs/learnings.md`. Each
  entry has a question, an example, the reasoning, a conclusion, a status and its sources. Verify claims against
  primary sources before writing them.

**Documentation**
- Keep `README.md` and `docs/` in step with the files: counts, versions, statuses.
- Every command in the docs must run as written. Run it, or run it in a copy, before documenting it.
- Don't overclaim. Say "tested" only for what was run here, "draft" and "provisional" while that is true, and name
  what is untested or deferred.
