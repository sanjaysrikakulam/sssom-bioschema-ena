# Approach: what was done and why

The story of this project for a reader who wants to know how the mapping came about: the task, the decisions,
the steps, the review rounds and the limits. Terms are explained in [glossary.md](glossary.md); the project's
current state is in the [README](../README.md).

Codes used on this page: **P1–P12** are the protocol rules (short summary in
["The protocol in short"](#the-protocol-in-short), full text of P5–P12 in
[protocol/conventions.md](../protocol/conventions.md)); **Q42-A, Q46-A** are owner decisions (explained where they
first appear); **L1, L2, …** are entries in [learnings.md](learnings.md).

## Pipeline

What runs in which order. Scripts are in `.claude/skills/sssom-crosswalk-mapping/scripts/`
(one line each in [new-mapping.md, "Script reference"](new-mapping.md#script-reference)); `bash reproduce.sh`
re-checks every step ([checks.md](checks.md)).

```mermaid
flowchart TD
  A["sources/ + manifest.tsv<br/>manifest.py (URL, date, sha256)"] --> B["inventory/<br/>extract_bioschemas_type.py, extract_ena_checklist.py, xsd_paths.py"]
  B --> C["mapping/curation.*.tsv<br/>decisions, written by hand"]
  C --> D["build_sssom.py<br/>→ *.sssom.tsv"]
  D --> E["validate_sssom.py<br/>(optional second check: sssom-py)"]
  E --> F["coverage_report.py → coverage_report.md<br/>worked_example.md, test_records.tsv (written by hand)"]
  F --> G["snapshot.py → mapping/versions/&lt;v&gt;/"]
  G --> H["review/<br/>independent reviewer + triage"]
  H -- "fix round: raise the version" --> C
  G --> I["compare_sets.py → mapping/comparison/&lt;old&gt;_vs_&lt;new&gt;/<br/>(diff_sssom.py: optional table, one line per difference)"]
  H --> J["fill_checklist.py<br/>checklist_answers.yaml → filled workbook + protocol.md"]
```

The same in words: pin the sources → extract both field lists → decide every pair in the curation table → build →
validate → coverage report and test records → snapshot the version → independent review and triage (a fix round
goes back to curation with a new version, and the old and new snapshots are compared) → fill the checklist.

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
- **Review:** OpenAI Codex acts as the independent, adversarial reviewer.
- **Strictness level 2** (protocol 1.4, P9, the strictness level): predicates are judged on name, definition and value types. An
  `exactMatch` whose value types differ only in form carries a note in the comment. Since protocol 1.6.0 the first
  P9 test that applies picks the predicate (same concept → `exactMatch`, target narrower → `narrowMatch`, and so
  on). Since 1.7.0 a part or kind of the source value (a component, a typed identifier) also counts as narrower.
- **Six rulings at level 2** (exactMatch):
  - `sex → sex`: Text is shared; a DefinedTerm or URL converts to its label;
  - `environmentalSystem → habitat`: Text is shared; ENVO terms convert to their labels;
  - `collector → collected_by`: a Person or Organization converts to its name, which counts as a change of form
    only;
  - `dateCollected → collection date`: the same date (see the intent rule);
  - `collectionMethod → sample collection method`: "conditions and methods" and "method" are the same concept;
  - `project → project name` (from protocol 1.5): a ResearchProject converts to its name; a guard checks that it
    is the sequencing project.
- **Intent rule** (P5, which collection event a value describes): ENA's "with the intention of sequencing" states a purpose and does not change the concept.
- **Version handling:** keep the old and new output files side by side for comparison (`mapping/comparison/`).

## Choices still to confirm (please check)

- **Licence:** CC BY 4.0 for the mapping (since confirmed by the owner, 2026-12-10).
- **Identifiers:** keep each property IRI exactly as the BioSchemas JSON-LD declares it. That needs two prefixes,
  because the BioSample file uses `https://` and the Sample file `http://`. ENA fields get project-minted ids
  (`ERC000053:<field name>`), because ENA publishes none.
- **ENA fields outside the checklist** (TAXON_ID, alias, …) go in a separate, second mapping file.
- **Confidence** is an evidence score for the chosen predicate, using a rubric in the skill. Values below 0.5 are
  not asserted.
- **Provenance:** no person has checked every row yet, so the rows are marked `semapv:UnspecifiedMatching` with
  no author. They are not marked "manual curation".
- **Rejected suggestions:** some reviewer suggestions were rejected with reasons. See the triage files.

## Steps

1. **Design.** A design was written, reviewed by Codex and revised.
2. **Plan.** An implementation plan was written, reviewed by Codex and revised. The design, the plan and their reviews are working documents and are not part of this repository.
   The decisions they recorded are listed above and in `protocol/`.
3. **Pin the sources.** Every input was downloaded once, with URL, date, sha256 and licence recorded
   (`sources/manifest.tsv`, quirks in `sources/README.md`).
4. **Field lists.** Scripts extracted 60 source properties and 42 target fields (`inventory/`). Where the page,
   the JSON-LD and real-world markup disagree (http vs https, draft namespace vs schema.org), all forms are kept.
5. **Curation.** Every pair was decided in `mapping/curation.*.tsv`. Each row has:
   - a predicate;
   - an evidence score;
   - a `value_transformation`: the source path, the conversion in a few words and the condition that selects the
     field (from 1.7.0; before that it also held the value handling, now in [converter-notes.md](converter-notes.md));
   - a `comment` saying why the correspondence holds.
6. **Build and check.** The scripts built the SSSOM files, validated them against the pinned SSSOM 1.0.0 schema,
   wrote the coverage report and froze a snapshot.
7. **Review rounds.** Codex reviewed the mapping in rounds; owner decisions (the strictness level, conditional rows, rulings after
   comparing with a human-curated sheet) came in between.
   Each round was triaged finding by finding: accepted, or rejected with a reason, and each fix round produced a
   new protocol and mapping version. Round by round, with dates, routes and versions:
   [review/review_record.md](../review/review_record.md); what changed in each version:
   [mapping/comparison/README.md](../mapping/comparison/README.md).

   | Round | Reviewed | Main outcome |
   |---|---|---|
   | 01 | 1.0.0 | Event semantics (which collection event a field means), identity evidence, separate transformation column. Protocol 1.1. |
   | 02 | 1.1.0 | Sequencing-intent wording, typed-identifier contract, rules for combining rows; lifestage downgraded to `relatedMatch`. Protocol 1.2. |
   | 03 | 1.2.0 | Voucher and source-material IDs no longer taken from the sample's own identifiers; conflicting evidence blocks fallback rows. Protocol 1.3. |
   | 04 | 1.4.0 | Level-2 predicates kept; transfer rules guarded (method text, derived samples, names); event routing per value; comparison-tool bugs. Protocol 1.4.1. |
   | 05 | 1.4.1 | Re-review of the round-04 fixes. Remaining: which evidence routes a value to an ordinary or `original_*` field, shortened dates, stage and name guards, comparison-tool edge cases. Protocol 1.4.2. |
   | 06 | 1.4.2 → 1.4.3 (diff) | Owner rulings (project → project name `exactMatch`, anatomicalSystem → organism part `broadMatch`, P10 conditional rows) kept; P10 wording narrowed. Protocol 1.5.1. |
   | 07 | 1.4.3 → 1.4.4 (diff) | Which rule decides the predicate (P9 before P10); alias exception. No pair or predicate changed. Protocol 1.5.2. |
   | 08 | 1.5.0 | Owner decisions after the curated-sheet comparison: GeoShape line direction, SKOS reading of components (question Q42), guarded relation candidates (voucher); curator fixes to affiliation, identifier and location paths and pinned nested types. Protocol 1.6.1. |
   | 09 | 1.5.0 → 1.5.1 (diff) | Protocol text and row text disagreed (earlier-collection gate needs ex-situ provenance, among others). Protocol 1.6.2. |
   | 10 | 1.5.1 → 1.6.0 (diff) | Owner decisions Q42-A (components and typed identifiers are `narrowMatch`) and Q46-A (start/end rows stay `narrowMatch`) checked; earlier-collection gate in the ordinary rows, age and unit checks, AdministrativeArea, lookup fallbacks labelled. Protocol 1.7.1. |
   | 11 | 1.6.0 → 1.6.2 (diff) | Round-10 fixes partly done; event routing (P5), relationship output (P7/P10) and identifier evidence in the test records still major. The owner approved a fourth fix round: 1.6.3, protocol 1.7.2. |
   | 12 | 1.6.2 → 1.6.3 (diff) | Identifier evidence and release record fixed; P5/P11 routing of paired values and specimen identity in P7 still major. The owner approved a fifth fix round: 1.6.4, protocol 1.7.3. |
   | 13 | 1.6.3 → 1.6.4 (diff) | Elevation precision fixed; paired events between P5 and P11 and specimen identity by namespace still major. The owner approved a sixth fix round: 1.6.5, protocol 1.7.4, followed by one last Codex diff review (round 14). |
   | 14 | 1.6.4 → 1.6.5 (diff) | Last AI round (owner decision): header history and examples fixed; event routing for an unlabelled value next to another event, and specimen identity within one institution's collections, still major. Open findings go to the human reviewer. Then owner decision B: key-level scope, set 1.7.0, protocol 1.8.0; findings 1, 2 and 4 moved to the converter notes as open items. |

   After round 03 the review loop was paused for a while: each round found narrower issues, and the guide asks for a
   second independent reviewer anyway (planned to be a person). It resumed after the owner's level-2 decision
   (protocol 1.4).
8. **Checklist.** `fill_checklist.py` writes the answers in `protocol/checklist_answers.yaml` into the workbook
   (`protocol/GBH2026-mapping-checklist-filled.xlsx`) and into `protocol/protocol.md`. Hosting and maintenance are
   marked `deferred` because they have not happened.
9. **Skill.** The process was turned into the skill with Anthropic's skill-creator.
   - It was tested once with and once without the skill (see `skill-eval/README.md`).
   - A separate Claude sub-agent reviewed the scripts' code (its report is not kept in the project). The serious
     findings were fixed and have tests in `.claude/skills/sssom-crosswalk-mapping/tests/test_review_fixes.py`.
   - The skill was changed after that test run. Since protocol 1.4 it asks for the strictness level before mapping,
     and it has `compare_sets.py` for comparing versions. Later versions were tested in the blind benchmark
     (`skill-eval/blind-test/BENCHMARK.md`), not in this with/without test.

## The protocol in short

The one short summary of the rules; [new-mapping.md](new-mapping.md) and the folder READMEs link here. Full text
of P5–P12: [protocol/conventions.md](../protocol/conventions.md); when each rule changed: the triage files in
[review/](../review/README.md).

- **P1/P5: Which event.** ENA's "with the intention of sequencing" is a purpose and is not checked (from 1.4).
  The event selects the field:
  - this sample's collection: the ordinary collection field;
  - a documented earlier collection of the same specimen or its source material, held ex situ: only the
    `original_*` fields (from 1.4.2; a founder's origin does not count);
  - another event: no collection field.
  How several values are sorted (default, the submitter, review):
  [converter-notes.md, "Events and several values"](converter-notes.md#events-and-several-values).
- **P2/P6: Identifier evidence.** Typed identifiers need a `PropertyValue` with an agreed `propertyID` and a
  stated issuer; the label selects the field. Untyped identifiers are never routed. Value checks (namespaces,
  several values): [converter-notes.md, "Identifiers"](converter-notes.md#identifiers).
- **P3: Row content.** `comment` says why; `value_transformation` says how.
- **P4: No invented conventions.** Fields that need roles BioSchemas cannot express stay `external`.
- **P7: Combining rows.** One row per target, or a stated precedence or pooling rule. How a converter applies them
  (conflicts, pooling): [converter-notes.md, "Precedence and pooling"](converter-notes.md#precedence-and-pooling).
- **P8: Provenance.** "Manual curation" may be claimed only after a person has checked every row.
- **P9: Strictness level.** The owner chooses: 1 (name + definition), 2 (+ value types) or 3 (+ event, purpose,
  units, patterns). This set uses level 2: `exactMatch` also when the value types differ only in representation,
  with a note in the comment. From 1.6.0 the predicate is the first of a list of ordered tests that applies.
- **P10: Conditional rows** (from 1.5). A property that feeds a field only under a stated, checkable condition gets a
  row with the P9 predicate, disposition `conditional` (or `lookup`), and the condition in `value_transformation`.
- **P11: Start and end positions** (from 1.6.0). Only a GeoShape `line` feeds the latitude/longitude start and end
  fields.
- **P12: Pinned nested types** (from 1.6.0). A row that reads inside a nested type cites that type's pinned
  definition in `sources/`.

## Limitations

- The review is provisional (1 of 2): one independent reviewer (Codex), no human review yet. Some versions were
  never reviewed, and later rounds reviewed diffs between versions; which version each round saw is in
  [review/review_record.md](../review/review_record.md).
- Field level only. There is no value-level mapping (controlled lists) and no executable converter. Value conversion
  rules are in [converter-notes.md](converter-notes.md) (from set 1.7.0; not reviewed).
  [LinkML-Map](https://linkml.io/linkml-map/) would be the natural next step.
- Many rows depend on facts the markup does not carry, such as which event a date describes. The submitter has to
  confirm those facts.
- The gate is the project's own schema-driven validator. The reference toolkit sssom-py 0.4.23 is a second,
  optional check (`reproduce.sh` check 13); it validates against an SSSOM 1.1 pre-release schema
  ([learnings](learnings.md) L21, what sssom-py checks).
- XML inputs are parsed with Python's standard library, not `defusedxml`. The inputs are pinned files from known
  sources.
- The skill was tested on two tasks: a 10-property smoke test against ERC000011, and the full ERC000053 task in
  the blind benchmark. Both use BioSchemas as the source and ENA as the target.

## Where to look

- **Reviews and triage:** `review/` (`review_record.md` first). The research notes are in
  `review/web-research-notes.md`.
- **Every version and what changed:** `mapping/versions/` and `mapping/comparison/`.
- **Use case and prior art:** `protocol/use_case.md` and `protocol/prior_art.md`.
