# How to make a new mapping with the skill

For anyone who wants to build their own crosswalk with the skill, or to update this one (section 4). The skill is
meant for any pair of field lists. So far it has been used only for BioSchemas → ENA (ERC000053 here, ERC000011 in
the test). Examples: another BioSchemas profile, MIxS, Darwin Core, another ENA checklist (`ERC0000xx`), or a
spreadsheet of fields. The steps below are the skill's workflow in plain words; the skill itself
([SKILL.md](../.claude/skills/sssom-crosswalk-mapping/SKILL.md) and `references/process.md`) has the exact commands.

## Quick start

1. **Copy the skill** into a new project folder (from the root of this repository):

   ```bash
   mkdir -p myproject/.claude/skills myproject/.agents/skills
   cp -r .claude/skills/sssom-crosswalk-mapping myproject/.claude/skills/   # Claude Code
   cp -r .claude/skills/sssom-crosswalk-mapping myproject/.agents/skills/   # Codex and pi
   ```

2. **Add the inputs** to `myproject/`: the GBH2026 workbook (`GBH2026-mapping-checklist.xlsx`), the narrative guide
   (`narrative_guide.txt`), and the source and target definitions if you have them.
3. **Start your agent in `myproject/`, call the skill** (`/sssom-crosswalk-mapping` in Claude Code,
   `$sssom-crosswalk-mapping` in Codex, `/skill:sssom-crosswalk-mapping` in pi) and give it a prompt like this
   (a template: fill in the `<…>` parts):

   > Build an SSSOM crosswalk from `<source schema or profile>` to `<target checklist or field list>`, following the
   > GBH2026 mapping checklist and narrative guide in this folder. Every source property and every target field
   > must end up either mapped or explicitly unmapped. My decisions: strictness level `<1, 2 or 3>`; conditional
   > rows `<yes or no>`; scope `<all properties, or a list>`; inherited properties `<weighted × 0.75, or not>`;
   > licence `<e.g. CC BY 4.0>`; curator `<name>`, reviewer `<name>`.

4. **Decide up front** what only you can decide (the skill's phase 1, "Pre-mapping"). If you don't, the agent makes
   the choice, marks it as its own call, and leaves it for you to confirm:
   - **strictness level**: how strict a predicate is. Level 1: name + definition; level 2: plus value types (an
     object → its name can still be `exactMatch`, with a note); level 3: plus event, purpose, units and patterns.
     With nobody to ask, the agent uses level 3. Starting loose and tightening later is fine: each change is a new
     version, and `mapping/comparison/<old>_vs_<new>/` shows what moved;
   - **conditional rows**: whether to assert rows that hold only when the record or the submitter confirms a kind,
     role or event (this project: yes);
   - **scope**: all source properties or a list, and whether target fields outside the field list (for ENA: the
     sample object, e.g. TAXON_ID) become a second set;
   - **weighting**: whether inherited properties get a lower confidence (here × 0.75);
   - **licence** of the mapping files, and **who curates and who reviews**;
   - whether to install the optional second validator, sssom-py ([checks.md](checks.md)), and whether the agent may
     download missing definitions.

The rules this project wrote for its own crosswalk are summarised in
[approach.md, "The protocol in short"](approach.md#the-protocol-in-short) (full text:
[protocol/conventions.md](../protocol/conventions.md)). They are examples, not rules of the skill.

## 0. Set up

- Install the skill for your agent (above, or the README, section "Use the skill").
- Make an empty project folder and copy in: the GBH2026 checklist workbook, the narrative guide, and, if you have
  them, the source and target files.
- Check Python: `python3 -I -c "import yaml, sys; print(sys.version)"` must print 3.10 or newer.

## 1. Ask

A shortened version of the prompt from the single test run (full text in
`skill-eval/sssom-crosswalk-mapping-workspace/evals/evals.json`):

> I need an SSSOM crosswalk from these BioSchemas BioSample properties to the ENA default sample checklist
> ERC000011, following our GBH2026 mapping checklist and narrative guide: scientificName, sex, … The source files,
> the checklist XML, the GBH2026 checklist xlsx and the narrative guide are in the inputs folder. Every property
> and every mandatory field must end up either mapped or explicitly unmapped.

Then give the decisions listed in the [quick start](#quick-start), step 4.

## 2. What the agent does, phase by phase

| Phase | What happens | Files | Gate (must pass before going on) |
|---|---|---|---|
| Pre-mapping | Download and pin sources (URL, date, sha256, licence); write the use case and prior art; answer the Pre-mapping sheet | `sources/`, `protocol/` | `fill_checklist.py --check-only` passes |
| Inventories | Extract both field lists | `inventory/` | Counts match the source documents |
| Mapping | Decide every pair in `curation.<set>.tsv`; build; validate; coverage report; worked example; test records (converter examples: invented records with the value a converter should write); snapshot | `mapping/` | Build and validation exit 0; snapshot rebuilds identically |
| Review | Independent reviewer reads the files; every finding triaged (accept or reject with a reason); fix round = new version | `review/` | Review record written; decision marked provisional until two reviewers |
| Hosting, maintenance | Record only what really happened; otherwise `deferred` with who decides | `protocol/` | Workbook regenerated and read back |

## 3. New kinds of sources and targets

- **BioSchemas or schema.org type:** `extract_bioschemas_type.py` reads the type page and its JSON-LD.
- **ENA checklist:** download `https://www.ebi.ac.uk/ena/browser/api/xml/ERC0000xx`, then run
  `extract_ena_checklist.py --xml <file> --prefix ERC0000xx --out inventory/target_fields.tsv`.
- **ENA sample fields outside any checklist** (taxon, title, alias): the skill ships
  `assets/ena_sample_core_fields.tsv`, which comes from the ENA sample XSDs at a pinned commit. Map to it in a
  separate set, because SSSOM gives one target source per file.
- **Anything else:** write the field list as a TSV with the columns described in
  `references/inventory_format.md` (`id, label, category, inherited, …`). The builder, validator and report work on
  any list in that format.

The ENA-specific conventions in this project's [protocol/conventions.md](../protocol/conventions.md) (collection
event, identifier evidence; summary in [approach.md](approach.md#the-protocol-in-short)) are examples, not rules of
the skill. A new target needs its own.

## Script reference

In `.claude/skills/sssom-crosswalk-mapping/scripts/`; run each Python script as `python3 -I <script>`, from the
project root. Taken from the "Layout and tools" table of `SKILL.md`; each script's own `--help` or docstring gives
its options.

| Script | What it does |
|---|---|
| `manifest.py` | Records each downloaded source with URL, date and sha256 (`add`), and checks them later (`check`, `hash`). |
| `extract_bioschemas_type.py` | BioSchemas or schema.org type page + JSON-LD → source inventory TSV. |
| `extract_ena_checklist.py` | ENA checklist XML (`ERC0000xx`) → target inventory TSV. |
| `xsd_paths.py` | Element and attribute paths, and which are required, from an XSD (e.g. the ENA sample XML). |
| `build_sssom.py` | Curation TSV + inventories + set config → SSSOM/TSV; refuses to finish while any entity is undecided. |
| `validate_sssom.py` | Checks SSSOM 1.0 conformance against the pinned schema, plus the project rules. |
| `coverage_report.py` | Markdown status of every target field (direct, conditional, lookup, external, gap). |
| `fill_checklist.py` | Writes the answers into the GBH2026 workbook and `protocol.md` (`--dump` lists the questions, `--check-only` validates the answers). |
| `snapshot.py` | Freezes a self-contained `mapping/versions/<v>/` (outputs and every input). |
| `compare_sets.py` | Markdown report of what changed between two versions of a set. |
| `diff_sssom.py` | Table of the differences between any two SSSOM files, one line per difference ([diff-tool.md](diff-tool.md)). |
| `setup_sssom_py.sh` | Installs the optional reference validator sssom-py into `.venv` (run with `bash`). |
| `sssom_io.py` | Helper module used by the other scripts (reads and writes SSSOM/TSV from the pinned schema); not run directly. |

## 4. Reproduce or update this project

- **Check it:** `bash reproduce.sh` (see [checks.md](checks.md)).
- **Change a mapping decision** (with `S=.claude/skills/sssom-crosswalk-mapping/scripts`; run every script as
  `python3 -I $S/<script>`):
  1. Raise `mapping_set_version` in `mapping/set_config.*.yaml` (and `protocol_version` in
     `protocol/checklist_answers.yaml` if a rule changes).
  2. If a rule changes, update `protocol/conventions.md` and `review/review_record.md` now, because the snapshot
     copies them.
  3. Edit `mapping/curation.*.tsv`.
  4. Rebuild with `build_sssom.py mapping/set_config.main.yaml` (and `.core.yaml`), validate with
     `validate_sssom.py <built file> --config <set config>`, and regenerate the report with
     `coverage_report.py --config mapping/set_config.main.yaml --config mapping/set_config.core.yaml --out mapping/coverage_report.md --example mapping/worked_example.md`.
     Update `mapping/worked_example.md` and `mapping/test_records.tsv` if the change affects them.
  5. Freeze the version with
     `snapshot.py --dest mapping/versions/<new version> --config mapping/set_config.main.yaml --config mapping/set_config.core.yaml --extra mapping/coverage_report.md --extra mapping/worked_example.md --extra mapping/test_records.tsv --extra protocol/checklist_answers.yaml --extra protocol/conventions.md --extra review/review_record.md --extra sources/manifest.tsv`.
  6. Keep the old and new files side by side, with a report of every changed row (`mapping/comparison/README.md`):

     ```bash
     OLD=1.7.2; NEW=<new version>; D=mapping/comparison/${OLD}_vs_${NEW}; mkdir -p $D
     for s in bioschemas-biosample-0.2-draft_to_ena-erc000053 bioschemas-biosample-0.2-draft_to_ena-sample-core; do
       cp mapping/versions/$OLD/$s.sssom.tsv $D/$s.v$OLD.sssom.tsv
       cp mapping/versions/$NEW/$s.sssom.tsv $D/$s.v$NEW.sssom.tsv
       (cd $D && python3 -I ../../../$S/compare_sets.py $s.v$OLD.sssom.tsv $s.v$NEW.sssom.tsv --out $s.diff.md)
     done
     ```
  7. Regenerate the workbook and `protocol/protocol.md` with
     `fill_checklist.py --template GBH2026-mapping-checklist.xlsx --answers protocol/checklist_answers.yaml --cells .claude/skills/sssom-crosswalk-mapping/assets/checklist_cells.yaml --xlsx-out protocol/GBH2026-mapping-checklist-filled.xlsx --md-out protocol/protocol.md`.
  8. Run `reproduce.sh` again. Check 11 confirms that the comparison matches the snapshots.
- **New BioSchemas or ENA release:** download the new files into `sources/`, add them to `sources/manifest.tsv`,
  re-extract the inventories (the exact commands are checks 3 and 4 in `reproduce.sh`), and run the build. The
  build refuses to finish while any new property or field is undecided, so it shows you exactly what changed.
- **After a human review:** record it in `review/review_record.md`, put the answers in the `Review` part of
  `protocol/checklist_answers.yaml`, and regenerate the workbook with `fill_checklist.py`. If a person checked
  and corrected every row (protocol P8, provenance):
  1. Put the curator's and the reviewer's ORCIDs (e.g. `orcid:0000-…`) in `promote.author_id` and
     `promote.reviewer_id` of each `set_config.*.yaml`.
  2. Name both people in `review/review_record.md`.
  3. Rebuild with `build_sssom.py <config> --promote`. This switches the provenance to manual curation.
