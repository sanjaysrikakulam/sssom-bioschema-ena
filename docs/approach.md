# Approach: what was done and why

## The task

The task was to build an SSSOM mapping from the BioSchemas type
[BioSample 0.2-DRAFT](https://bioschemas.org/types/BioSample/0.2-DRAFT) to the ENA sample checklist
[ERC000053](https://www.ebi.ac.uk/ena/browser/view/ERC000053), following the GBH2026 narrative guide and checklist.
A second deliverable was a skill that makes the process repeatable. The user's use case is a hackathon
deliverable that may later help turn BioSchemas markup into ENA submissions.

## Decisions made with the user

- **Scope:** BioSample's own properties and the inherited Sample, BioChemEntity and Thing properties.
- **Weighting:** inherited properties get `confidence = base × 0.75`. The script applies it; it is never typed by
  hand.
- **Format:** SKOS predicates, always read *BioSchemas property → ENA field*; one row per pair; explicit
  `sssom:NoTermFound` rows for anything unmapped; SSSOM output.
- **Review:** GPT Codex acts as the independent, adversarial reviewer.
- **Strictness level 2** (protocol 1.4, P9): predicates are judged on name, definition and value types. An
  `exactMatch` whose value types differ only in form carries a note in the comment.
- **Five rulings at level 2** (exactMatch):
  - `sex → sex`: Text is shared; a DefinedTerm or URL converts to its label;
  - `environmentalSystem → habitat`: Text is shared; ENVO terms convert to their labels;
  - `collector → collected_by`: a Person or Organization converts to its name, which counts as a change of form
    only;
  - `dateCollected → collection date`: the same date (see the intent rule);
  - `collectionMethod → sample collection method`: "conditions and methods" and "method" are the same concept.
- **Intent rule** (P5): ENA's "with the intention of sequencing" states a purpose and does not change the concept.
- **Version handling:** keep the old and new output files side by side for comparison (`mapping/comparison/`).

## Calls the agent made while the user was away (please check)

- **Licence:** CC BY 4.0 for the mapping.
- **Identifiers:** keep each property IRI exactly as the BioSchemas JSON-LD declares it. That needs two prefixes,
  because the BioSample file uses `https://` and the Sample file `http://`. ENA fields get project-minted ids
  (`ERC000053:<field name>`), because ENA publishes none.
- **ENA fields outside the checklist** (TAXON_ID, alias, …) go in a separate, second mapping file.
- **Confidence** is an evidence score for the chosen predicate, using a rubric in the skill. Values below 0.5 are
  not asserted.
- **Provenance:** an AI drafted the rows, so they are marked `semapv:UnspecifiedMatching` with no author. They are
  not marked "manual curation".
- **Rejected suggestions:** some reviewer suggestions were rejected with reasons. See the triage files.

## Steps

1. **Design.** The agent wrote a design, Codex reviewed it, and the agent fixed it.
2. **Plan.** The agent wrote an implementation plan, Codex reviewed it, and the agent
   fixed it. The design, the plan and their reviews are working documents and are not part of this repository.
   The decisions they recorded are listed above and in `protocol/`.
3. **Pin the sources.** Every input was downloaded once, with URL, date, sha256 and licence recorded
   (`sources/manifest.tsv`, quirks in `sources/README.md`).
4. **Field lists.** Scripts extracted 60 source properties and 42 target fields (`inventory/`). Where the page,
   the JSON-LD and real-world markup disagree (http vs https, draft namespace vs schema.org), all forms are kept.
5. **Curation.** Every pair was decided in `mapping/curation.*.tsv`. Each row has:
   - a predicate;
   - an evidence score;
   - a `value_transformation` saying how a value moves (path, conversion, condition);
   - a `comment` saying why the correspondence holds.
6. **Build and check.** The scripts built the SSSOM files, validated them against the pinned SSSOM 1.0.0 schema,
   wrote the coverage report and froze a snapshot.
7. **Review rounds.** Codex reviewed the mapping three times, then twice more after the owner's level-2 decision
   (see below). Each round was triaged finding by finding:
   accepted, or rejected with a reason. Each triage produced a new protocol and mapping version:

   | Round | Reviewed | Main outcome |
   |---|---|---|
   | 01 | 1.0.0 | Event semantics (which collection event a field means), identity evidence, separate transformation column. Protocol 1.1. |
   | 02 | 1.1.0 | Sequencing-intent wording, typed-identifier contract, rules for combining rows; lifestage downgraded to `relatedMatch`. Protocol 1.2. |
   | 03 | 1.2.0 | Voucher and source-material IDs no longer taken from the sample's own identifiers; conflicting evidence blocks fallback rows. Protocol 1.3. |
   | 04 | 1.4.0 | Level-2 predicates kept; transfer rules guarded (method text, derived samples, names); event routing per value; comparison-tool bugs. Protocol 1.4.1. |
   | 05 | 1.4.1 | Re-review of the round-04 fixes. Remaining: which evidence routes a value to an ordinary or `original_*` field, shortened dates, stage and name guards, comparison-tool edge cases. Protocol 1.4.2 (unreviewed). |

   Rounds 01–04 each proposed "major changes". The agent stopped after round 3, because each round found narrower
   issues, and the guide requires a second independent reviewer anyway (planned to be a person). Versions 1.3.0 and 1.3.1 (header note only) are unreviewed.

   **Protocol 1.4 (user decision, not a review finding).** The user chose strictness level 2 (P9), and decided that
   a purpose clause ("with the intention of sequencing") does not change the concept (P5). In set 1.4.0, 11 main
   and 3 core rows changed. Review round 04 found no critical issues. Its major findings were about transfer rules:
   method text that gives only conditions, the stage of derived samples, routing of earlier-origin values, and name
   substitution. They also covered bugs in the comparison tool. The fixes are protocol and set 1.4.1. Round 05
   re-reviewed them, and its fixes are 1.4.2, which is unreviewed. Both times the agent took the minor route
   against the reviewer's "major", choosing the most conservative rule, as its own call.
   `mapping/comparison/1.3.1_vs_1.4.2/` keeps the old and new files side by side with a row-by-row report.
8. **Checklist.** `fill_checklist.py` writes the answers in `protocol/checklist_answers.yaml` into the workbook
   (`protocol/GBH2026-mapping-checklist-filled.xlsx`) and into `protocol/protocol.md`. Hosting and maintenance are
   marked `deferred` because they have not happened.
9. **Skill.** The process was turned into the skill with Anthropic's skill-creator.
   - It was tested once with and once without the skill (see the README).
   - A separate Claude sub-agent reviewed the scripts' code (its report is not kept in the project). The serious
     findings were fixed and have tests in `.claude/skills/sssom-crosswalk-mapping/tests/test_review_fixes.py`.
   - The skill was changed after the test run and has not been re-tested. Since protocol 1.4 it asks for the
     strictness level before mapping, and it has `compare_sets.py` for comparing versions.

## The protocol in short

Full text: `protocol/conventions.md`; versions in the triage files.

- **P1/P5: Which event.** ENA's "with the intention of sequencing" is a purpose and is not checked (from 1.4).
  Each value is routed on its own (from 1.4.1):
  - default: to the ordinary collection field;
  - when the record points to another event: the submitter decides first;
  - a documented earlier collection of the same specimen or its source material: only to the `original_*`
    fields (from 1.4.2; a founder's origin does not count).
- **P2/P6: Identifier evidence.** Taxon IDs come from NCBI Taxonomy with the namespace checked. Typed identifiers
  need a `PropertyValue` with an agreed `propertyID` and a stated issuer. Untyped identifiers are never routed.
- **P3: Row content.** `comment` says why; `value_transformation` says how.
- **P4: No invented conventions.** Fields that need roles BioSchemas cannot express stay `external`.
- **P7: Combining rows.** One row per target, or a stated precedence or pooling rule. Conflicting evidence goes to
  the submitter instead of silently falling back.
- **P8: Provenance.** "Manual curation" may be claimed only after a person has checked every row.
- **P9: Strictness level.** The owner chooses: 1 (name + definition), 2 (+ value types) or 3 (+ event, purpose,
  units, patterns). This set uses level 2: `exactMatch` also when the value types differ only in representation,
  with a note in the comment.

## Limitations

- The review is provisional: one AI reviewer, no human. 1.3.0, 1.3.1 and 1.4.2 were never reviewed. 1.4.0 and
  1.4.1 were reviewed in rounds 04 and 05.
- Field level only. There is no value-level mapping (controlled lists) and no executable converter.
  [LinkML-Map](https://linkml.io/linkml-map/) would be the natural next step.
- Many matches depend on facts the markup does not carry, such as which event a date describes. A converter needs
  the submitter to confirm those facts.
- The reference SSSOM toolkit (sssom-py) was not run, because it could not be installed here. Validation used the
  project's own schema-driven validator.
- XML inputs are parsed with Python's standard library, not `defusedxml`. The inputs are pinned files from known
  sources.
- The skill was tested on one task only.

## Where to look

- **Reviews and triage:** `review/`. The research notes are in `review/web-research-notes.md`.
- **Use case and prior art:** `protocol/use_case.md` and `protocol/prior_art.md`.
