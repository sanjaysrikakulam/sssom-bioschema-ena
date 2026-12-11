# Learnings

One entry per question, case or lesson about a mapping choice. Newest last. Older entries describe the version
they were written for; **Status** says what holds now (current set 1.7.0, protocol 1.8.0). Each entry has the
same fields:

- **Question**: what was asked or observed.
- **Example**: the rows or files concerned.
- **Reasoning**: the evidence and the argument.
- **Conclusion**: what we decided or believe now.
- **Status**: `adopted`, `proposed`, `open` or `superseded`, plus what changed in the repo.
- **Sources**: where the evidence is.

## Contents

| # | Question, in short | Status now |
|---|---|---|
| [L1](#l1-why-is-sex-a-closematch-with-confidence-085) | Why is `sex` a `closeMatch` at 0.85? | superseded in 1.4.0 (`exactMatch` at level 2) |
| [L2](#l2-can-a-different-range-still-be-an-exactmatch) | Can a different range still be an `exactMatch`? | adopted, protocol 1.4 (P9, level 2) |
| [L3](#l3-why-do-no-match-rows-use-skosexactmatch-not-notapplicable) | Why `skos:exactMatch` on no-match rows, not "notApplicable"? | adopted |
| [L4](#l4-what-cardinality-do-no-match-rows-get) | What cardinality do no-match rows get? | adopted, no change |
| [L5](#l5-does-a-field-mean-the-same-event) | Does a field mean the same *event*? | superseded in protocol 1.4 (L17) |
| [L6](#l6-can-the-samples-own-identifier-carry-a-voucher-id) | Can the sample's own identifier carry a voucher ID? | adopted in 1.3.0 |
| [L7](#l7-does-the-05-floor-apply-before-or-after-weighting) | Does the 0.5 floor apply before or after weighting? | adopted in the rubric and template |
| [L8](#l8-background-codex-exec-hangs) | Background `codex exec` hangs | adopted in skill, `AGENTS.md`, README |
| [L9](#l9-which-predicate-is-most-meaningful-for-a-no-match-row) | Best predicate for a no-match row? | adopted in 1.3.1 |
| [L10](#l10-is-there-a-notapplicable-or-other-negative-predicate) | Is there a negative predicate? | adopted (current practice) |
| [L11](#l11-what-evidence-is-each-mapping-based-on) | What evidence is each mapping based on? | adopted (current practice) |
| [L12](#l12-what-is-mapping_justification-and-why-is-every-row-semapvunspecifiedmatching) | `mapping_justification` and `semapv:UnspecifiedMatching` | adopted (P8) |
| [L13](#l13-what-do-the-disposition-and-combination-columns-mean) | The `disposition` and `combination` columns | adopted (P7, rubric) |
| [L14](#l14-why-is-collector-not-mapped-to-ena-gal) | Why is `collector` not mapped to `GAL`? | adopted; `maintainer` feeds `GAL` since 1.5.0 |
| [L15](#l15-why-is-locationoforigin--geographic-location-region-and-locality-a-relatedmatch) | `locationOfOrigin` → region and locality: why `relatedMatch`? | superseded: `narrowMatch` from 1.6.0, may be revisited |
| [L16](#l16-how-strict-should-a-mapping-be-strictness-levels) | How strict should a mapping be? | adopted, protocol 1.4 (set 1.4.0) |
| [L17](#l17-does-with-the-intention-of-sequencing-make-enas-collection-date-a-different-concept) | Does "with the intention of sequencing" change the collection date concept? | adopted, protocol 1.4 (P5 revised) |
| [L18](#l18-a-level-2-exactmatch-still-needs-guarded-values-review-round-04) | A level-2 `exactMatch` still needs guarded values | adopted 1.4.1, refined 1.4.2 |
| [L19](#l19-is-a-value-picked-out-of-identifier-a-narrowmatch-of-a-typed-identifier-field-blind-test) | A value picked out of `identifier`: `narrowMatch` of a typed field? | superseded in 1.6.0 (typed identifiers are `narrowMatch`) |
| [L20](#l20-do-anatomicalstructure--organism-part-and-project--project-name-hold-once-the-skill-stops-showing-them-blind-test-iteration-3) | Do `anatomicalStructure` and `project` rows hold without the skill's examples? | rubric changed; project decision in 1.4.3; second-reviewer question |
| [L21](#l21-what-does-sssom-pys-sssom-validate-check-and-what-does-it-not-reference-validator-added) | What does sssom-py's `sssom validate` check? | adopted (`reproduce.sh` check 13) |
| [L22](#l22-is-locationoforigin-the-original-location-or-the-collection-site-curated-sheet-comparison) | `locationOfOrigin`: original location or collection site? | settled by the project (2026-12-09) |
| [L23](#l23-which-predicate-when-a-value-is-selected-extracted-or-qualified-ordered-tests-protocol-160) | Predicate for a selected, extracted or qualified value? | applied in 1.5.0; settled for now (1.6.0) |
| [L24](#l24-can-a-generic-role-or-relation-feed-a-specific-role-or-relation-field-protocol-160) | Generic role or relation into a specific field? | applied in 1.5.0, refined 1.5.2 |
| [L25](#l25-where-do-start-and-end-positions-come-from-protocol-160) | Where do start and end positions come from? | applied in 1.5.0; predicate `narrowMatch` (1.6.0) |
| [L26](#l26-which-inputs-does-a-mapping-need-besides-the-two-schemas-protocol-160) | Which inputs besides the two schemas? | applied (sources, P12) |
| [L27](#l27-a-value-documented-as-an-earlier-collection-but-with-no-ex-situ-holding-which-field-review-10-protocol-171) | Earlier collection, no ex-situ holding: which field? | adopted 1.7.1, refined 1.7.2 (L30) |
| [L28](#l28-is-a-different-separator-in-a-joined-value-a-wrong-transfer-blind-test-transfer-judge) | Different separator in a joined value: wrong transfer? | adopted for the benchmark; no mapping change |
| [L29](#l29-should-relationship-repeat-a-host-or-voucher-link-review-11-protocol-172) | Should `relationship` repeat a host or voucher link? | adopted 1.7.2, refined to 1.7.4; value-level remainder moved to the converter notes in 1.7.0 (L31) |
| [L30](#l30-a-record-gives-this-samples-date-and-also-an-earlier-capture-date-review-or-not-review-11-protocol-172) | This sample's date and an earlier capture date: review or not? | adopted 1.7.2, refined to 1.7.4; moved to the converter notes in 1.7.0 (L31) |
| [L31](#l31-keys-not-values-what-belongs-in-a-crosswalk-row-protocol-180) | What belongs in a crosswalk row? | adopted 1.7.0 (protocol 1.8.0) |
| [L32](#l32-a-definition-with-two-readings-which-one-when-nobody-can-be-asked-skill-review-08) | A definition with two readings: which one when nobody can be asked? | adopted in the skill; reviewed in skill review 08 (no finding) |
| [L33](#l33-which-property-carries-a-tolid-protocol-181) | Which property carries a ToLID? | project decision 2026-12-10, set 1.7.1 |
| [L34](#l34-without-a-reference-set-what-can-a-generalisation-run-show-generalisation-test) | Without a reference set, what can a generalisation run show? | open |
| [L35](#l35-is-low-field-coverage-on-a-large-mixs-checklist-a-failure-generalisation-test) | Is low field coverage on a large MIxS checklist a failure? | open |
| [L36](#l36-which-points-of-the-skill-did-the-generalisation-runs-find-unclear-generalisation-test) | Which points of the skill did the generalisation runs find unclear? | open; skill unchanged |
| [L37](#l37-do-codexs-extra-pairs-on-the-new-checklists-repeat-its-iteration-7-pattern-generalisation-test) | Do Codex's extra pairs on the new checklists repeat its iteration-7 pattern? | open (observation) |
| [L38](#l38-does-a-second-codex-model-change-the-precision-recall-picture-on-erc000053-iteration-7-codex--gpt-62-astra) | Does a second Codex model change the precision/recall picture on ERC000053? | open (observation) |

---

## L1. Why is `sex` a `closeMatch` with confidence 0.85?

- **Question:** Why not `exactMatch`, and where does 0.85 come from?
- **Example:** `bioschemastypesdrafts:sex  skos:closeMatch  ERC000053:sex`, base 0.85, confidence 0.85.
- **Reasoning:**
  - The two definitions agree: BioSchemas has "The biological sex of the individual from which the sample was
    obtained", and ENA has "sex of the organism from which the sample was obtained".
  - The values differ. BioSchemas allows Text, URL or DefinedTerm; ENA takes a single text value.
  - The rubric gives `exactMatch` only when values transfer unchanged, so the row became `closeMatch`. Codex
    review 01 proposed `closeMatch` at 0.85 and the triage accepted it. 0.85 falls in the band "definitions
    agree, documented caveat" (0.70–0.89).
  - `sex` is BioSample's own property, so the ×0.75 weighting doesn't apply.
- **Conclusion:** The predicate follows the current rubric. The score is a judgement (the reviewer's value,
  accepted), not a measurement.
- **Status:** superseded in 1.4.0 (still so in 1.6.2). At strictness level 2, `sex` is `exactMatch` with a note (L16).
- **Sources:** `mapping/curation.main.tsv`; `review/mapping-review-01-codex.md` finding 6;
  `review/mapping-review-01-triage.md` row 6; skill `references/predicate_and_confidence_rubric.md`.

## L2. Can a different range still be an `exactMatch`?

- **Question:** If the concept is the same and only the range differs, for a stated reason, can the row be
  `exactMatch` with a note in the comment?
- **Example:**
  - `sex` (Text/URL/DefinedTerm → text): would qualify.
  - `developmentalStage → lifestage`: would not. It describes a different referent and event.
  - `locationOfOrigin → latitude`: would not. It extracts one component.
- **Reasoning:**
  - SKOS mapping predicates relate concepts, not value forms.
  - The project already keeps "why" (`comment`) apart from "how" (`value_transformation`). The rubric mixed them
    by downgrading every row that needs conversion.
  - Risks: `exactMatch` chains, so other `exactMatch` links pass through these rows, and tools that ignore
    extension slots may copy values unconverted.
- **Conclusion (proposed rule P9):** `exactMatch` is allowed when all of these hold:
  1. same referent, event and scope;
  2. the difference is only in representation, and converting loses no meaning (term or URL → label, date format,
     fixed-factor unit);
  3. `value_transformation` gives the conversion, and the comment says "conceptually the same; value form differs:
     … because …".

  Affected rows: `sex`, probably `description`. `collector` and `scientificName` are undecided.
- **Status:** adopted as protocol 1.4, P9 (level 2), set 1.4.0. The project also counted object → name
  (`collector`) as a representation change (L16). The eval grader still checks the level-3 rule, which is the
  skill's default when nobody can be asked.
- **Sources:** [SKOS Reference §10](https://www.w3.org/TR/skos-reference/#mapping); `protocol/conventions.md`.

## L3. Why do no-match rows use `skos:exactMatch`, not "notApplicable"?

- **Question:** Why `exactMatch` with `sssom:NoTermFound`? Is that what SSSOM 1.0 says?
- **Example:** `sssom:NoTermFound  skos:exactMatch  ERC000053:depth` (disposition `external`).
- **Reasoning:**
  - The SSSOM 1.0.0 spec says `NoTermFound` in `object_id` (or `subject_id`) states that the entity "cannot be
    mapped to any entity" in the other side's source.
  - The spec says nothing about which predicate to use. `exactMatch` comes only from SSSOM's example file, which
    calls itself "for illustration only". Our test fixture is that file, byte-identical.
  - Because the meaning comes from `NoTermFound`, the predicate doesn't narrow it to "no exact match".
  - SSSOM defines no "notApplicable" predicate, so an invented one would not interoperate. "Not applicable" also
    means something else ("the question doesn't apply", not "no counterpart"). Our `disposition` (`no-match`,
    `external`, `gap`) and `comment` carry the finer reason.
  - The `Not` modifier with `NoTermFound` is unspecified by the spec.
- **Conclusion:** Keep `exactMatch`, as in the example file. It is a convention, not a requirement.
- **Status:** adopted. The README wording "as SSSOM requires" was corrected to "following the SSSOM example file".
- **Sources:** [spec-model v1.0.0, "Representing unmapped entities"](https://github.com/mapping-commons/sssom/blob/v1.0.0/src/docs/spec-model.md#representing-unmapped-entities);
  [examples/schema/no_term_found.sssom.tsv](https://github.com/mapping-commons/sssom/blob/v1.0.0/examples/schema/no_term_found.sssom.tsv);
  [issue #28](https://github.com/mapping-commons/sssom/issues/28) (not read in full).

## L4. What cardinality do no-match rows get?

- **Question:** What should `mapping_cardinality` be for `NoTermFound` rows?
- **Example:** Unmapped source rows carry `1:0`; unmapped target rows carry `0:1`.
- **Reasoning:**
  - The v1.0.0 text says only that these rows MUST be ignored when computing *other* rows' cardinality.
  - The current master text says they MUST be `1:0` / `0:1`. Both values are in the 1.0 enum.
- **Conclusion:** Keep `1:0` / `0:1`. This matches the newer text and is allowed by 1.0.0.
- **Status:** adopted, no change.
- **Sources:** spec-model.md at [v1.0.0](https://github.com/mapping-commons/sssom/blob/v1.0.0/src/docs/spec-model.md)
  and [master](https://github.com/mapping-commons/sssom/blob/master/src/docs/spec-model.md).

## L5. Does a field mean the same *event*?

- **Question:** Can `dateCollected` and `locationOfOrigin` fill ENA's collection fields directly?
- **Example:** `dateCollected → collection date`. ENA means "collected *with the intention of sequencing*", while
  BioSchemas may describe a wild origin of a zoo specimen.
- **Reasoning:** Matching words don't guarantee the same event or entity, and the reviews found this three times
  (rounds 01–03).
- **Conclusion:** A row is used only when the record or submitter states the event (protocol P5). An earlier
  origin goes to the `original_*` fields. The date row is `narrowMatch`.
- **Status:** superseded in protocol 1.4 (L17). The purpose clause is no longer checked, and the ordinary fields
  are the default. The earlier-origin exception stays.
- **Sources:** `protocol/conventions.md` P5; `review/mapping-review-0{1,2,3}-triage.md`.

## L6. Can the sample's own identifier carry a voucher ID?

- **Question:** Can `identifier` or `alternateIdentifier` with `propertyID: specimen_voucher` fill
  `specimen_voucher`?
- **Example:** The former rows `identifier → specimen_voucher` and `alternateIdentifier → bio_material`.
- **Reasoning:** These properties identify the sample itself. A voucher or source material is a different
  physical object (review 03).
- **Conclusion:** No. Both fields are `external`. The opt-in `additionalProperty` carrier or the submitter
  supplies them.
- **Status:** adopted in 1.3.0.
- **Sources:** `review/mapping-review-03-codex.md` finding 1; `review/mapping-review-03-triage.md`.

## L7. Does the 0.5 floor apply before or after weighting?

- **Question:** An inherited row at base 0.6 becomes 0.45 after ×0.75. Should it be dropped?
- **Example:** In the skill test, an agent removed the weighting because a mandatory row fell below 0.5.
- **Reasoning:** The floor is about evidence. The weighting expresses the project's preference for a property's
  own fields over inherited ones.
- **Conclusion:** The 0.5 floor applies to `base_confidence` only. Use a weighting only when the project asks
  (`inherited_weight: 1` = none).
- **Status:** adopted in the skill rubric and template.
- **Sources:** skill `references/predicate_and_confidence_rubric.md`; `skill-eval/…/with_skill/run-1/outputs/NOTES.md`.

## L8. Background `codex exec` hangs

- **Question:** Why did a background Codex review never start?
- **Example:** `codex exec … "$(cat prompt)" &` showed "Reading additional input from stdin…" and no session.
- **Reasoning:** When stdin is not a terminal, `codex exec` reads extra input from it, and a background job's
  stdin never closes.
- **Conclusion:** Always add `< /dev/null`.
- **Status:** adopted in the skill, `AGENTS.md` and the README.
- **Sources:** Codex CLI 0.170.0, observed 2026-12-08.

## L9. Which predicate is most meaningful for a no-match row?

- **Question:** If `exactMatch` is only a convention, what predicate best says "no counterpart"?
- **Example:** `sssom:NoTermFound  ?  ERC000053:depth`.
- **Reasoning:**
  - `predicate_id` is any entity reference (SSSOM 1.0.0 schema), so any SKOS mapping property is valid.
  - `skos:mappingRelation` is the SKOS super-property of exact, close, broad, narrow and related match. Paired
    with `NoTermFound` it reads "no mapping relation of any kind". That matches what we checked and claims no
    particular strength.
  - `skos:exactMatch` is what SSSOM's example uses, so people and tools are most likely to expect it. Its reading
    "no exact match" could suggest a weaker claim, although the spec gives the meaning through `NoTermFound`.
  - `skos:relatedMatch` reads "not even related", which is close in meaning but has no precedent.
  - A project-invented `notApplicable` is not interoperable, and it means something else (L3).
  - Our scripts currently enforce `exactMatch` on no-match rows. That is a project rule, stricter than the spec:
    `build_sssom.py` line 161 and `validate_sssom.py` line 205.
- **Conclusion:**
  - Most meaningful: `skos:mappingRelation`.
  - Most interoperable: `skos:exactMatch`.
  - Recommended: keep `exactMatch`, and state in the set header that no-match rows mean "no counterpart under any
    predicate". Switch to `mappingRelation` only if the project prefers meaning over the example convention. That
    would need a protocol bump and a change to the two script checks.
- **Decision (project, 2026-12-08):** keep `skos:exactMatch` and document it in the files.
- **Status:** adopted in mapping set 1.3.1. Header comment item (11) in both SSSOM files, also added to the
  skill's `set_config.template.yaml`. No rows changed.
- **Sources:** [SKOS Reference §10, skos:mappingRelation](https://www.w3.org/TR/skos-reference/#mapping);
  `sources/sssom_schema_v1.0.0.yaml` (`predicate_id`: range EntityReference); L3.

## L10. Is there a "notApplicable" (or other negative) predicate?

- **Question:** Does any standard vocabulary have a predicate meaning "not applicable" or "no match"?
- **Example:** Target fields such as `ERC000053:depth` with no BioSchemas source.
- **Reasoning:** Checked against SSSOM 1.0.0, the current SSSOM development schema, the SEMAPV terms and SKOS:
  - **No such predicate exists.** SEMAPV defines matching processes, not relations. SKOS has no negative
    mapping property.
  - What does exist:
    1. `sssom:NoTermFound` (entity placeholder): "no counterpart in the other source". This is what we use.
    2. `predicate_modifier: Not`: negates a mapping between two real terms ("X is not an exactMatch of Y"),
       for recording a rejected candidate. Its meaning together with `NoTermFound` is unspecified.
    3. `mapping_cardinality` `1:0` / `0:1` / `0:0`: the development schema defines these as "no match" and
       allows them only with `NoTermFound`.
    4. `skos:mappingRelation`: the neutral parent of all SKOS match types (L9).
    5. `owl:differentFrom` and `owl:disjointWith`: logical axioms for individuals and classes. They are too
       strong for field crosswalks, and they are not mapping predicates.
  - "Not applicable" is a reason, not a relation. In ENA it is also a missing-value **data value** ("not
    applicable", "not collected").
- **Conclusion:** Express absence with `NoTermFound` plus cardinality `1:0` / `0:1`. Put the reason ("not
  applicable", "submitter supplies", "unresolved") in `disposition` (`no-match` / `external` / `gap`) and in
  `comment`, not in the predicate. Use `Not` only for rejected candidates.
- **Status:** adopted (this is current practice). Optional: record notable rejected candidates as `Not` rows.
- **Sources:** [SSSOM schema, master](https://github.com/mapping-commons/sssom/blob/master/src/sssom_schema/schema/sssom_schema.yaml)
  (`predicate_modifier_enum`, `mapping_cardinality_enum`);
  [SEMAPV terms](https://github.com/mapping-commons/semantic-mapping-vocabulary/blob/main/semapv-terms.tsv);
  [SKOS Reference §10](https://www.w3.org/TR/skos-reference/#mapping).

## L11. What evidence is each mapping based on?

- **Question:** What does a mapping decision rest on, besides label and definition?
- **Example:** `sex`, `collection date` and `organism part` rows (L1, L5).
- **Reasoning:** Every decision reads the inventory columns of both sides, plus a fixed set of semantic checks:
  - **Source** (`inventory/source_properties.tsv`):
    - label;
    - description (definition);
    - declared IRI (JSON-LD), page IRI and markup IRI (schema.org expansion);
    - group (own, or inherited from Sample / BioChemEntity / Thing);
    - expected types (range) from the JSON-LD and from the page, flagged when they differ (11 properties).
  - **Target** (`inventory/target_fields.tsv`, plus `ena_sample_core_fields.tsv` for the core fields):
    - field name and label (the submission tag);
    - description;
    - field group;
    - requirement (mandatory, recommended or optional);
    - multiplicity (single or multiple);
    - units (10 fields), regex (15) and controlled value lists (4);
    - for core fields: XSD element path and required/optional.
  - **Semantic checks** made by the curator:
    - same referent (sample, organism or specimen);
    - same event (collection for sequencing, or an earlier origin);
    - scope (broader or narrower);
    - value form and the conversion it needs;
    - identifier evidence (`propertyID`, issuer);
    - conditions under which the row applies.
  - **Not used:**
    - lexical or similarity scores;
    - ontology reasoning;
    - real instance data (only one invented worked example);
    - existing mappings, since none were found (`protocol/prior_art.md`).

    Ontologies such as PATO, UBERON, ENVO and NCBITaxon appear only as targets for resolving values.
- **Conclusion:** The mappings are definition- and constraint-based manual curation (done by an AI), made with
  the rubric, and checked by an AI reviewer. Their evidence is in `comment` (why) and `value_transformation` (how).
- **Status:** adopted. Describes current practice.
- **Sources:** `inventory/*.tsv` headers; skill `references/inventory_format.md` and
  `references/predicate_and_confidence_rubric.md`.

## L12. What is `mapping_justification`, and why is every row `semapv:UnspecifiedMatching`?

- **Question:** What does the column say, and why does no row say `ManualMappingCuration`?
- **Example:** Every row carries `semapv:UnspecifiedMatching` (91 main and 10 core rows in 1.6.2).
- **Reasoning:**
  - The column is required. It records *how* the mapping was established (the method), not how good it is
    (that is `confidence`) or why it holds (that is `comment`).
  - SSSOM 1.0 allows nine values: `ManualMappingCuration`, `MappingReview`, `LexicalMatching`,
    `LogicalReasoning`, `CompositeMatching`, `SemanticSimilarityThresholdMatching`,
    `LexicalSimilarityThresholdMatching`, `MappingChaining` and `UnspecifiedMatching`.
  - The rows were drafted by an AI from definitions and constraints (L11). That is neither lexical, logical nor
    threshold matching, and `ManualMappingCuration` means a person curated each row. SSSOM 1.0 has no value for
    AI or LLM matching, so `UnspecifiedMatching` is the honest choice.
  - SSSOM 1.1 (pre-release) adds `semapv:LLMBasedMatching`. sssom-py rewrites it to `UnspecifiedMatching` when it
    writes 1.0, so the 1.0 encoding agrees. The set `comment`, `mapping_tool` and `mapping_tool_version` say what
    really happened.
  - Protocol P8: `build_sssom.py --promote` switches the rows to `ManualMappingCuration` with `author_id` and
    `reviewer_id` only after a human curator has checked and corrected every row. An AI review alone is not
    curation.
- **Conclusion:** `UnspecifiedMatching` means "no SSSOM 1.0 method fits", not "no method". The method is described
  in the set comment. It changes on promotion (P8), or to `LLMBasedMatching` if we move to SSSOM 1.1.
- **Status:** adopted (P8).
- **Sources:** `sources/sssom_schema_v1.0.0.yaml` (`mapping_justification`, lines 268–285);
  `protocol/conventions.md` P8; skill `references/provenance_rules.md`; `review/web-research-notes.md`
  (sssom-py #704/#705, sssom #586).

## L13. What do the `disposition` and `combination` columns mean?

- **Question:** What do these two project columns add to a row?
- **Example:**
  - `sex → sex`: `conditional`, `alone`.
  - `studyID → project_name`: `lookup`, `alternative`, ranked after `project`.
  - `locationOfOrigin → geographic_location_latitude`: `conditional`, `joint` with longitude.
  - `scientificName → NoTermFound`: `no-match`. `NoTermFound → depth`: `external`.
- **Reasoning:** Neither column is part of SSSOM 1.0. Both are extension slots (`gbhext:`), declared in
  `extension_definitions` in the set header.
  - `disposition` says what a user has to do with the row:
    - positive rows:
      - `direct`: copy the value, perhaps reformatted;
      - `conditional`: use it only under a stated condition, path or conversion;
      - `lookup`: resolve the value through an outside service first;
    - no-match rows:
      - `no-match`: a source property with no target;
      - `external`: a target field the submitter must supply from outside the source;
      - `gap`: a target field with no known origin, unresolved.
  - `combination` (protocol P7) says how a row relates to the other rows for the same target:
    - `alone`: the only row for that target;
    - `alternative`: several rows feed the target, by precedence or by pooling, as given in
      `value_transformation`. Conflicting verified evidence goes to the submitter;
    - `joint`: valid only together with the named rows, for example latitude and longitude from one point.

    The column is empty on no-match rows.
  - Counts (main, 1.3.1):
    - `disposition`: 34 `conditional`, 1 `lookup`, 0 `direct`, 40 `no-match`, 17 `external`, 0 `gap`;
    - `combination`: 14 `alone`, 17 `alternative`, 4 `joint`.
- **Conclusion:** The predicate says how close the meanings are. `disposition` says what it takes to use the
  row, and `combination` says how the rows for one target work together. No row is `direct`, because every
  positive row needs a condition or a conversion.
- **Status:** adopted (P7; rubric).
- **Sources:** `mapping/set_config.main.yaml` comment item (5) and `extension_definitions`;
  `protocol/conventions.md` P7; skill `references/predicate_and_confidence_rubric.md` (dispositions).

## L14. Why is `collector` not mapped to ENA `GAL`?

- **Question:** BioSchemas `collector` names who collected the sample. Why is it not mapped to `GAL`?
- **Example** (set 1.3.x):
  - `collector` → `collected_by`: `closeMatch`, 0.85.
  - `collector` → `collecting_institution`: `relatedMatch`, 0.7, through the collector's affiliation.
  - `GAL`: `external`.
- **Reasoning:**
  - The two fields name different roles:
    - `collector`: "the Person or Organization who collected the Sample", that is, whoever took it in the field;
    - `GAL`: "the genome acquisition lab responsible for the sample", that is, the Tree of Life partner lab
      that takes responsibility for the sample and its sequencing.

    A museum field team can collect a specimen that a different lab acquires. The two can coincide, but
    nothing in a BioSchemas record says when they do.
  - `GAL` takes a value from a controlled list of 55 labs (e.g. "Earlham Institute"). A collector's name, or its
    affiliation, is not guaranteed to be on that list.
  - Mapping it would mean inventing a convention ("treat the collector's institute as the GAL"). Review round 1
    rejected that ("Collector affiliation is insufficient"), and AGENTS.md forbids invented role conventions.
  - At best this would be a `relatedMatch` with low evidence: a base below 0.5, and × 0.75 because `collector`
    is inherited. That is below the floor for asserting a row (L7).
- **Conclusion:** `GAL` stays `external`: the submitter supplies it, and it is checked against the 55-value
  list. `collector` already feeds `collected_by` and `collecting_institution`. A row would be justified only if a
  record carried a typed role, for example an organisation explicitly marked as the GAL.
- **Status:** adopted (review round 1, finding 12; triage accepted): `collector` still does not feed `GAL`. Since
  1.5.0, `maintainer` feeds `GAL` through a guarded, conditional `narrowMatch` row (base 0.5) when the role is
  confirmed (L24), so `GAL` is no longer `external`.
- **Sources:** `inventory/target_fields.tsv` (`ERC000053:gal`); `sources/ENA_ERC000053.xml` (GAL value list);
  `mapping/curation.main.tsv`; `review/mapping-review-01-codex.md`; `review/mapping-review-01-triage.md` #12.

## L15. Why is `locationOfOrigin` → `geographic location (region and locality)` a `relatedMatch`?

- **Question:** Both fields describe where the sample comes from. Why is the row not `exactMatch`, `closeMatch`
  or `narrowMatch`?
- **Example:** `locationOfOrigin` → `geographic_location_region_and_locality`: `relatedMatch`, base 0.7,
  confidence 0.525 (inherited from Sample, × 0.75), `conditional`, `alone`.
- **Reasoning:**
  - **Different kinds of thing.**
    - `locationOfOrigin` is a whole location: "the location from which the sample was originally collected",
      given as a `Place`, `GeoCoordinates` or `Text`.
    - The ENA field is one text label made of two parts: "the specific region name followed by the locality
      name".

    The ENA value is one part of the BioSchemas value, so they are not the same concept, and `exact` and
    `close` are ruled out.
  - **Part, not subtype.** The rubric keeps `broad`/`narrow` for subsumption (A is a kind of B). Pulling out a
    component is `relatedMatch`, with the path in `value_transformation`. SKOS itself allows part–whole links
    under broader/narrower "depending on interpretations" (SKOS Primer §2.3, §2.3.1). The restriction is a
    project rule that keeps `narrowMatch` meaning "a kind of".
  - **The value is not always there.** It can be filled only from `Place.address` with both `addressRegion` and
    `addressLocality`, or from verified text. A bare place name or coordinates need a gazetteer lookup or the
    submitter.
  - **Event.** "Originally collected" may describe an earlier origin, for example a zoo specimen's wild site.
    It fills this field only when the record or the submitter says it is the submission collection event (P5).
    Otherwise it goes to `original_geographic_location`.
  - **Score.** The base is 0.7, not higher, because both parts are often missing and the event has to be
    confirmed. It is weighted × 0.75 because the property is inherited.
  - **The part–whole reading points both ways.**
    - *As information*, the ENA value is part of the location description, so the target is narrower:
      `narrowMatch`.
    - *As space*, the named region and locality contain the collection site, so the target is broader:
      `broadMatch`.

    Both readings are valid. A predicate whose direction depends on the reading tells the user nothing
    reliable. `relatedMatch` makes no claim about direction.
- **Conclusion:** `relatedMatch` + `conditional` is correct under the rubric. The fact that both `narrowMatch`
  and `broadMatch` can be argued is the reason to avoid them for component rows. Switching would need a rubric
  change: a new protocol version, applied to all component rows (latitude, longitude, country, elevation).
- **Status:** superseded. `relatedMatch` until 1.4.5; `closeMatch` in 1.5.0 (ordered P9 tests, L23); `narrowMatch`
  from 1.6.0, when the project read a component as the narrower concept (protocol 1.7.0, for now;
  L23). The ambiguity argued above is the reason that decision may be revisited.
- **Sources:** `mapping/curation.main.tsv`; `inventory/*.tsv` (definitions); skill
  `references/predicate_and_confidence_rubric.md` lines 12–16; `protocol/conventions.md` P5;
  [SKOS Primer §2.3, §2.3.1, §4.7](https://www.w3.org/TR/skos-primer/).

## L16. How strict should a mapping be? (strictness levels)

- **Question:** Should the skill always use the strictest predicates, or should the project choose, starting loose?
- **Example:** The same BioSchemas property, mapped at each level:

  | Row | Level 1 | Level 2 | Level 3 (1.0–1.3) |
  |---|---|---|---|
  | `sex` → `sex` | exact | exact (Text shared) | close |
  | `collector` → `collected_by` | exact | exact (Person → name) | close |
  | `dateCollected` → `collection date` | exact | exact | narrow |
  | `developmentalStage` → `lifestage` | exact | close (free text → 23 values) | related |
  | `locationOfOrigin` → `latitude` | related | related | related |

- **Reasoning:**
  - The strictness is a use-case decision: a loose crosswalk helps discovery, a strict one helps automatic
    conversion.
  - The user set three levels to choose from (2026-12-08):
    - level 1: term name + definition;
    - level 2: plus value types;
    - level 3: plus event, purpose, units, patterns and value lists.
  - Differences in kind stay at every level: components, different events, and broader or narrower coverage.
  - Level 2 decisions made by the user:
    - `exactMatch` with a note when the ranges differ only in representation (L2);
    - object → name counts as a representation change (`collector`);
    - "conditions and methods" vs "method" is the same concept (`collectionMethod`).
  - Rows the agent changed for consistency, flagged for review:
    - `developmentalStage → lifestage`: related → close;
    - core `scientificName → SCIENTIFIC_NAME`, `name → TITLE` and `description → DESCRIPTION`: close → exact.
- **Conclusion:**
  - The skill asks for the level before curating and records it in the protocol (P9), the C18 note and the
    header comment (12).
  - When nobody can be asked, it uses level 3 as its own call.
  - This set uses level 2. Main: 5 exact, 1 close, 1 broad, 0 narrow, 28 related (was 0/3/1/2/29). Core:
    3 exact (was 0).
- **Status:** adopted in protocol 1.4, set 1.4.0. Review round 04 kept all predicates. Its fixes are in 1.4.1
  (L18). The comparison is in `mapping/comparison/1.3.1_vs_1.4.2/`.
- **Sources:** `protocol/conventions.md` P9; skill `references/predicate_and_confidence_rubric.md`;
  `mapping/comparison/1.3.1_vs_1.4.0/*.diff.md`.

## L17. Does "with the intention of sequencing" make ENA's collection date a different concept?

- **Question:** ENA's collection date is "the date the sample was collected *with the intention of sequencing*".
  Does the purpose make it narrower than BioSchemas `dateCollected`?
- **Example:**
  - `dateCollected → collection date`: narrowMatch in 1.0–1.3, exactMatch in 1.4.0.
  - The same rule applies to the `locationOfOrigin` and `environmentalSystem` rows.
- **Reasoning:**
  - The intent describes what the sample will be used for, and it is decided later. It has no bearing on when
    or where the sample was collected (user, 2026-12-08). The date is the same date.
  - A genuinely different event still matters. The wild origin of a zoo animal sampled years later is a
    different date and place, and it goes to the `original_*` fields.
  - So the ordinary fields are the default, and the exception needs the record or the submitter to document an
    ex-situ origin.
- **Conclusion:** Purpose clauses do not change the concept at levels 1–2. At level 3 they still narrow it. The
  earlier-origin rule applies at every level.
- **Status:** adopted in protocol 1.4 (P5 revised). Supersedes part of L5.
- **Sources:** `inventory/target_fields.tsv` (collection date); `protocol/conventions.md` P5; `mapping/curation.main.tsv`.

## L18. A level-2 `exactMatch` still needs guarded values (review round 04)

- **Question:** If two fields are the same concept, can every value be copied across?
- **Example:**
  - `collectionMethod → sample collection method` is `exactMatch`, but "kept on ice during transport" states
    only a condition, not a method.
  - `locationOfOrigin` can name an ancestral site ("native range").
  - ENA cannot store fractional seconds.
- **Reasoning:**
  - The predicate describes the *fields*. Individual *values* can still fail to carry the meaning the target
    asks for.
  - Weakening the predicate for those cases would misdescribe the fields. Copying the values silently would
    give wrong ENA values.
  - The same holds for events: missing evidence (use the default) differs from evidence pointing to another
    event (ask first).
- **Conclusion:**
  - **P9, single values that do not fit:** such values go to the submitter or to review, as stated in
    `value_transformation`, and the predicate stays.
  - **P5, routing value by value:** default → ordinary field; another event indicated → the submitter first;
    documented earlier origin → only `original_*`.
- **Status:** adopted in protocol 1.4.1, refined in 1.4.2 after round 05 (conservative options for the project to
  confirm):
  - values the record identifies go to the ordinary field;
  - `original_*` needs an earlier collection of the same specimen;
  - a shortened date needs the submitter's confirmation.

  Comparisons: `mapping/comparison/1.4.0_vs_1.4.1/` and `1.4.1_vs_1.4.2/`.
- **Sources:** `review/mapping-review-0{4,5}-codex.md` and `-triage.md`; `protocol/conventions.md` P5, P9.

## L19. Is a value picked out of `identifier` a `narrowMatch` of a typed identifier field? (blind test)

- **Question:** ENA's `tolid` field takes only a ToLID. BioSchemas `identifier` takes any identifier. Isn't the
  target then narrower, so `identifier → tolid` is `narrowMatch`, and with a written `propertyID` rule a confident
  one?
- **Example:** In the blind test, Codex mapped `identifier`/`alternateIdentifier → tolid / specimen id / gal sample
  id` as `narrowMatch` at 0.83–0.9, after defining its own `propertyID` keys. Sonnet chose `narrowMatch` for
  `sameAs → sample same as`. 1.4.2 has these as `relatedMatch` at 0.50–0.60.
- **Reasoning:**
  - `identifier` is a carrier: what a value means depends on the key or type that comes with it, not on the
    property. The narrower meaning belongs to the selector, so the property-level relation is "related".
  - The same reasoning makes components (`locationOfOrigin → country`) `relatedMatch` (L15).
  - A key convention written by the project itself is not used by anyone yet. It makes the condition explicit, but
    it is weak evidence that real records will carry it, hence a low base score.
  - A row whose comment names a difference has a documented caveat, which the rubric's bands put below 0.90.
- **Conclusion:** values selected from a generic carrier by a key, type or role are `relatedMatch`, `conditional`,
  with the selector in `value_transformation`. A project-written convention caps the base at 0.60; a published
  namespace (INSDC accessions) is scored as usual; no selector means no row. Rows with a documented caveat score
  at most 0.89.
- **Status:** superseded in 1.6.0: the project read a typed identifier as the narrower concept (protocol
  1.7.0, for now; L23), so these carrier rows are `narrowMatch`, still conditional, base 0.50–0.60. Before
  that it was in the skill's rubric since the blind test (no change to 1.4.2, which already followed it). In the
  second blind round no run used `narrowMatch` or `exactMatch` on a carrier row, and no row scored above 0.89 except
  two of Qwen's.
- **Sources:** `skill-eval/blind-test/adjudication.md` (F1, F6); `references/predicate_and_confidence_rubric.md`;
  `protocol/conventions.md` P6; SKOS Reference §10 (mapping properties).


## L20. Do `anatomicalStructure → organism part` and `project → project name` hold once the skill stops showing them? (blind test, iteration 3)

- **Question:** In the second blind round all four agents agreed with 1.4.2 on these two rows. Both rows were
  examples in the skill's rubric then. Without the examples, do agents reach the same predicates?
- **Example:** In iteration 3 (examples replaced by neutral schema.org Dataset → DataCite 4 ones), Sonnet,
  DeepSeek and Qwen made `anatomicalStructure → organism part` exactMatch; Codex kept broadMatch. For `project →
  project name`, Sonnet and DeepSeek said exactMatch, Codex narrowMatch; 1.4.2 says relatedMatch.
- **Reasoning:**
  - ENA's `organism part` is "the part of organism's anatomy *or substance* arising from an organism"; BioSchemas'
    `anatomicalStructure` is "the organ or tissues the sample was collected from". The target covers more kinds
    of thing, so it is the broader concept. That holds at every strictness level (rubric: "a field that covers
    more or less"). The three agents quoted "or substance" and still said exact, so the rule must sit in the
    per-row check, not only in the general rules.
  - `project` is "information on the project" (a `ResearchProject`); ENA's `project name` is the "name of the
    project within which the sequencing was organized". At level 2, writing the object as its name is a
    re-encoding, so 1.4.2's lead reason ("the name is a component") is wrong. The real question is the referent:
    is the sample's project the sequencing project? 1.4.2 says not necessarily (relatedMatch); the agents say it
    usually is (exact) or that the target is a narrower kind of project (narrow).
- **Conclusion:** `anatomicalStructure → organism part` stays broadMatch; the skill's per-row check now asks about
  coverage. `project → project name` is a judgement call between related and exact/narrow; 1.4.2 keeps
  relatedMatch until the human review, and its comment should lead with the referent reason. Agreement measured
  with leaked examples (iteration 2, 98 %) overstates what the skill teaches; iteration 3 (86 %) is the measure.
- **Status:** rubric changed (coverage question). In 1.4.3 the project set `project → project name` to
  `exactMatch` (Level 2: object → its name; the referent check is a guard in `value_transformation`, P10) and kept
  `anatomicalStructure → organism part` broadMatch. The changed skill ran in blind iterations 4–5 (see
  `skill-eval/blind-test/BENCHMARK-details.md`). Second-reviewer question.
- **Sources:** `skill-eval/blind-test/BENCHMARK-details.md`; `skill-eval/blind-test/adjudication.md` (iteration 3);
  `sources/ENA_ERC000053.xml` (`organism part`, `project name`); `sources/bioschemas_BioSample_type_v0.2-DRAFT.jsonld`
  (`anatomicalStructure`); `sources/bioschemas_Sample_type_v0.3-DRAFT.jsonld` (`project`).

## L21. What does sssom-py's `sssom validate` check, and what does it not? (reference validator added)

- **Question:** We added sssom-py 0.4.23 (the reference SSSOM toolkit) as a second validator. Does it catch the
  same problems as `validate_sssom.py`, and how does it signal a failure?
- **Example:** Both mapping files; copies with a broken `mapping_justification` (`semapv:NotAJustification`), with
  the `#mapping_set_id` line removed, and with the `#license` line removed.
- **Reasoning:**
  - Broken justification: `sssom validate` prints `Error: Your mapping set has 10 validation errors` and exits 1.
    The command raises `click.ClickException` on failing results (`sssom/cli.py`, `validate`). An earlier claim
    that it exits 0 on errors was a measurement mistake: the shell's `$?` was read after a
    `$(basename …)` substitution had reset it. It was corrected before any commit.
  - Missing `mapping_set_id` or `license`: `sssom validate` exits 0. Its parser merges `get_default_metadata()`
    (`sssom/constants.py`) into the metadata before validating: a random `https://w3id.org/sssom/mappings/<uuid>`
    id and the licence `https://w3id.org/sssom/license/unspecified` (checked with `parse_sssom_table`). This is by
    design, not a bug. `validate_sssom.py` rejects the same file (exit 2).
  - Our files: both pass (exit 0). sssom-py logs `No attr for <column> [n instances]` for the four extension
    columns (`value_transformation`, `disposition`, `combination`, `base_confidence`), a warning for columns that
    are not mapping slots of its schema (`sssom/parsers.py`), not an error.
  - sssom-py 0.4.23 pins `sssom-schema==1.1.0a6` (an SSSOM 1.1 pre-release); the files and `validate_sssom.py`
    follow SSSOM 1.0.0.
- **Conclusion:** Use both. `validate_sssom.py` stays the gate (required header slots, project rules, SSSOM 1.0);
  `sssom validate` is a second, independent check whose exit code can be trusted.
- **Status:** adopted. `reproduce.sh` check 13 runs `sssom validate` when it is installed (SKIP otherwise); the
  skill asks the user to install it or to go on without it; `scripts/setup_sssom_py.sh` and
  `assets/requirements-sssom-py.txt` install it.
- **Sources:** sssom-py 0.4.23 source in the venv (`sssom/cli.py`, `sssom/constants.py`, `sssom/parsers.py`);
  PyPI provenance for `sssom-0.4.23-py3-none-any.whl` (publisher: GitHub `mapping-commons/sssom-py`,
  `pypi-publish.yml`); runs recorded in this entry.

## L22. Is `locationOfOrigin` the "original" location or the collection site? (curated sheet comparison)

- **Question:** A human-curated crosswalk of the same two schemas (the "curated sheet", ENA → BioSchemas, kept
  locally) maps `locationOfOrigin` closely to ENA `original geographic location` and takes the ordinary
  geographic location fields (country, latitude, longitude) from `itemLocation`. The reference does the opposite:
  `locationOfOrigin` feeds the ordinary fields by default and `original geographic location` only as a conditional
  `relatedMatch` (base 0.60). Which reading is right?
- **Example:** A zoo animal sampled in the zoo, caught wild in Kenya; and a wild beetle sampled where it was caught
  and then stored in a biobank freezer.
- **Reasoning:**
  - BioSchemas BioSample 0.2-DRAFT page: `locationOfOrigin` "The location from which the sample was originally
    collected. Note: Important for Nagoya protocol compliance."; `itemLocation` "Current location of the item."
    (Sample 0.3-DRAFT JSON-LD: "Current location of the sample.").
  - ENA ERC000053: `original geographic location` "For use if the specimen is from a zoo, botanic garden or culture
    collection etc. and has a known origin elsewhere"; `geographic location (country and/or sea)` "The geographical
    origin of where the sample was collected from, with the intention of sequencing".
  - Curated reading: "originally" marks the earlier origin, so `locationOfOrigin` ≈ original location and
    `itemLocation` ≈ where the sample is (and was sampled). It fits the zoo animal: Kenya → original, zoo → ordinary.
  - Reference reading (P5): for most samples the place the sample was "originally collected" is the collection site
    of this sample; the ordinary fields get it, and only documented ex-situ cases route it to `original_*`. It fits
    the beetle: the catch site → ordinary. The curated reading would fill ENA's collection site with the freezer's
    address, because `itemLocation` is where the item is now.
  - Each reading is right for one kind of sample; the BioSchemas wording does not decide between them.
- **Conclusion:** Keep the reference reading (it gives the right answer for in-situ samples, the common case, and
  asks for evidence before routing to `original_*`). Ask the curators and the BioSchemas community whether
  `locationOfOrigin` is meant as the collection site or the earlier origin, and whether `itemLocation` may carry the
  sampling site.
- **Status:** settled by the project (2026-12-09): `itemLocation` is the item's current location and never
  feeds a collection-site field; `locationOfOrigin` keeps the P5 routing (protocol 1.6.0, mapping 1.5.0). The
  curators have not been told yet (a project choice); the curated sheet's three `itemLocation` pairs stay a known
  difference.
- **Sources:** `sources/bioschemas_BioSample_type_v0.2-DRAFT.html` (property table),
  `sources/bioschemas_Sample_type_v0.3-DRAFT.jsonld` (`itemLocation`, `locationOfOrigin`),
  `sources/ENA_ERC000053.xml`; the curated sheet (local); reference rows in
  `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv`; `protocol/conventions.md` P5.

## L23. Which predicate when a value is selected, extracted or qualified? (ordered tests, protocol 1.6.0)

- **Question:** Up to 1.4.5 every component taken out of a structured value, every typed identifier and every
  earlier-event variant was `relatedMatch`. The curated sheet uses `closeMatch` and `broadMatch`/`narrowMatch` for
  the same pairs and never `relatedMatch`. Which reading should the reference use?
- **Example:** `locationOfOrigin` → geographic location (latitude); `alternateIdentifier` → tolid; `dateCollected` →
  original collection date; `isPartOf` → sample derived from; `studyID` → project name.
- **Reasoning:**
  - `relatedMatch` says only that two concepts are associated; it hides the difference between "the same kind of
    value, picked out" (a latitude from a location) and "the target means more" (an *original* date).
  - The project adopted the curated sheet's reading and asked for one consistent rule.
    Written as ordered tests in `protocol/conventions.md` P9: referent and path first; same concept → exact; the
    target adds a qualifier the source lacks (earlier event, start/end, derivation, specific role or relation) →
    narrow ("the qualifier wins"); a broader target → broad; the same kind of value selected or extracted → close;
    a different value via a lookup or a confirmed alias → related.
  - Direction matters: rows read source → target, so `narrowMatch` says the *target* is narrower. `isPartOf`
    ("Describe related items including other resources related to the samples") can point to a collection or a
    project; ENA's sample derived from is only a parent whose material was used. So `isPartOf` → sample derived
    from is `narrowMatch`.
  - A typed identifier keeps `closeMatch`: a ToLID still identifies the same sample, only the scheme is picked.
- **Conclusion:** 1.5.0 changes 24 checklist and 2 core predicates: 17 `closeMatch`, 21 `narrowMatch` (incl. new rows),
  4 `broadMatch`, 2 `relatedMatch` remain (the study rows). The curated sheet differs on a few pairs by the same
  rule (original location and original collection date `closeMatch` there; `sameAs` → sample same as `exactMatch`
  there).
- **Status:** applied in 1.5.0; reviewed in rounds 08-09 (wording fixed in 1.5.1-1.5.2). Settled for now by the project (1.6.0, protocol 1.7.0): a component or a typed identifier, and a start or end point, are narrowMatch; this may be revisited.
- **Sources:** `protocol/conventions.md` P9; `mapping/comparison/1.4.5_vs_1.5.0/`; `sources/ENA_ERC000053.xml`;
  `inventory/source_properties.tsv`; the curated sheet (local).

## L24. Can a generic role or relation feed a specific role or relation field? (protocol 1.6.0)

- **Question:** ERC000053 asks for a sample coordinator, a GAL, an identifier of the specimen, a host sample, proxy
  vouchers. BioSchemas has only generic properties: `maintainer` ("The Person or Organization who is responsible for
  the Sample"), `contactPoint`, `contributor` ("A person or organization that contributes to the work"),
  `isRelatedTo` ("Describe related items including other resources related to the samples"). Up to 1.4.5 these
  fields were `external` ("don't invent roles").
- **Example:** a record names a maintainer; the submitter confirms that person coordinates the sample.
- **Reasoning:** the project chose one general rule: a generic role or relation may feed a specific one
  when the record or the submitter confirms the role or relation for this sample, and only when no more specific
  source property exists (so `isRelatedTo` never replaces `isPartOf` or `sameAs`). The confirmation is evidence, not an
  invented convention. One agent per role: a name and its affiliation come from the same agent; ENA's role fields
  are single-valued, so with several confirmed agents the submitter picks one. The target adds the role, so the rows
  are `narrowMatch`.
- **Conclusion:** 1.5.0 adds 11 guarded rows (coordinator and affiliation from `maintainer`, else `contactPoint`;
  GAL from `maintainer`, checked against its 55-value list; identified_by, identifier affiliation and barcoding
  center from `contributor`; sample symbiont of and the two proxy fields from `isRelatedTo`, with the linked item's
  identifier).
- **Status:** applied in 1.5.0; reviewed in rounds 08-09; 1.5.2 applies the guard per claim, not per field, and gives symbiont and sample symbiont of one shared confirmation.
- **Sources:** `protocol/conventions.md` P6, P7, P10; `inventory/source_properties.tsv`; `sources/ENA_ERC000053.xml`.

## L25. Where do start and end positions come from? (protocol 1.6.0)

- **Question:** ERC000053's Latitude/Longitude Start and End record where one sampling event (a cast, a tow) started and
  ended. BioSchemas gives one `locationOfOrigin`. The curated sheet maps them from `geo`.
- **Example:** a net tow given as `"geo": {"@type": "GeoShape", "line": "54.1001,3.2002 54.1500,3.2600 54.2003,3.3004"}`.
- **Reasoning:** schema.org `Place.geo` may be a `GeoShape` ("The geo coordinates of the place"), and a `line` "is a
  point-to-point path consisting of two or more points … expressed as a series of two or more point objects separated
  by space"; it has an order, so its first point is the start and its last the end. A `box`, `circle` or `polygon` is
  an area ("the area enclosed by …") and has no start or end; a single point cannot feed both. The project chose
  that a single line under `locationOfOrigin` describes the collection event by default (P5).
- **Conclusion:** four joint `narrowMatch` rows from one line (P11); everything else goes to the submitter. The
  schema.org pages are pinned (P12), so the definition can be checked offline.
- **Status:** applied in 1.5.0; reviewed in rounds 08-09; point order must be confirmed (project decision, 1.5.1). The predicate stays narrowMatch (project decision, 1.6.0).
- **Sources:** `sources/schemaorg_GeoShape.html`, `sources/schemaorg_Place.html` (schema.org V30.1);
  `sources/ENA_ERC000053.xml`; `protocol/conventions.md` P11.

## L26. Which inputs does a mapping need besides the two schemas? (protocol 1.6.0)

- **Question:** The skill pinned the source type and the target checklist. Rows that read inside a value
  (`locationOfOrigin.geo.latitude`, `maintainer.affiliation.name`) rest on definitions of nested types that were not
  pinned, and the blind models could not check them.
- **Example:** the Start/End rows read `geo` as a schema.org `GeoShape` `line` (L25); without the GeoShape page, the
  definition of `line` cannot be checked offline.
- **Reasoning:** every definition a decision rests on should be a file with a URL, date, sha256 and licence. The
  project chose per-type pages, derived per project from the mapped paths. If a definition is missing
  and nobody can be asked, the row is still decided from the published definition and says "definition not
  pinned". External value lists that a target only names by URL (e.g. INSDC institution codes) are needed only to
  check values.
- **Conclusion:** pin one schema.org page for each nested type a row reads through (P12). Protocol 1.6.0 pinned
  eight (Place, GeoCoordinates, GeoShape, PostalAddress, Person, Organization, PropertyValue, DefinedTerm); reviews
  08–10 added eight more (ResearchProject, QuantitativeValue, DefinedTermSet, AnatomicalStructure, AnatomicalSystem,
  Taxon, Country, AdministrativeArea). All are schema.org V30.1, CC BY-SA 3.0.
- **Status:** applied (sources, P12); the skill text follows.
- **Sources:** `sources/manifest.tsv`; `protocol/conventions.md` P12; schema.org Terms of Service.


## L27. A value documented as an earlier collection, but with no ex-situ holding: which field? (review 10, protocol 1.7.1)

- **Question:** P5 sends a documented earlier collection to the `original_*` fields. What if the specimen was never
  held ex situ, e.g. it was caught in the wild once and re-sampled later?
- **Example:** a tissue subsample taken in 2026 from a specimen caught in the wild in 2025. The record documents the
  2025 capture. Rows `dateCollected → collection date` / `original collection date` and the `locationOfOrigin` rows.
- **Reasoning:**
  - ENA's original fields are "for use if the specimen is from a zoo, botanic garden, culture collection etc." with
    "a known original date of collection" or "a known origin elsewhere". Without an ex-situ holding they do not apply.
  - Version 1.5.2 already gave the four `original_*` rows one two-part gate (ex-situ provenance and an earlier
    collection of this specimen or its material). Review 10 found the ordinary rows still sent any documented
    earlier value "only to the original_* rows", so a wild-caught specimen's earlier date would be dropped
    everywhere.
  - Writing the 2025 date into the ordinary field would also be wrong if the 2026 subsample is the sample being
    submitted. Only the submitter knows which event the submission describes.
- **Conclusion:** one routing rule in all rows and headers: an earlier value passing both parts → `original_*` only;
  an earlier value without ex-situ provenance → review, where the submitter says which value describes this
  sample's collection; that value goes to the ordinary field and `original_*` stays empty.
- **Status:** adopted in protocol 1.7.1, set 1.6.1 (third fix round, approved by the project); reviewed in round 11,
  which kept the rule and asked for one routing text in all rows; refined in protocol 1.7.2 (L30).
- **Sources:** `protocol/conventions.md` P5 (case table, "Documented earlier origin");
  `review/mapping-review-10-triage.md` finding 1; `sources/ENA_ERC000053.xml` lines 411 and 423.

## L28. Is a different separator in a joined value a wrong transfer? (blind test, transfer judge)

- **Question:** The transfer judge compares each run's output for invented test records with the expected value.
  Two fields join several parts into one text. When a run writes `Oxfordshire, Wytham` and we expect
  `Oxfordshire:Wytham`, did the run transfer the value wrongly?
- **Example:** `geographic location (region and locality)` and `collected_by` in
  `skill-eval/blind-test/fixtures/erc000053/expected.tsv`; judge files in
  `skill-eval/blind-test/runs/iteration-5/judge/`.
- **Reasoning:**
  - ENA gives no format for either field. `geographic location (region and locality)` is "the specific region name
    followed by the locality name"; `collected_by` is "name of persons or institute who collected the specimen".
    Both are free text with no regex. The ':' join and the ', ' list are this project's conventions.
  - A run that keeps the parts and their order but joins them differently follows ENA as well as we do. Counting it
    as wrong would score our convention, not the transfer.
  - Wrong parts, a wrong order or a wrong source path are real errors under either reading.
- **Conclusion:** report both scores. Strict: the output must equal the expected value. Lenient
  (`score_transfer.py --lenient-separator "geographic location (region and locality),collected_by"`): for those
  two fields only, the path agrees and the output has the same items in the same order, joined by ':', ',', ';',
  '|' or spaces. Fields with an ENA format (dates, coordinates) stay strict.
- **Status:** adopted for the benchmark (iteration 5, all three waves judged). No change to the mapping.
- **Sources:** `sources/ENA_ERC000053.xml` lines 304 and 356; `skill-eval/blind-test/score_transfer.py` (docstring,
  tests).

## L29. Should `relationship` repeat a host or voucher link? (review 11, protocol 1.7.2)

- **Question:** ERC000053 `relationship` is free text for "a known relationship to another specimen". A record links
  its host sample, or its voucher specimen, through `isRelatedTo`. Should that link also be written into
  `relationship` ("symbiont of X", "voucher of X")?
- **Example:** test records R10 (host link) and R20 (voucher, proxy voucher, proxy biomaterial links); rows M58–M60;
  the 1.6.1 example "sibling and voucher of X".
- **Reasoning:**
  - ENA: "indicates if the specimen has a known relationship to another specimen (e.g. parental, child, sibling or
    other kind of relationship)". The named kinds are kinship and derivation between specimens.
  - ERC000053 records host and symbiont (`sample symbiont of`, `symbiont`) and voucher roles (`specimen_voucher`,
    `proxy voucher`, `proxy biomaterial`) in fields of their own. Writing the same claim twice gives two places to
    disagree and no extra information.
  - Review 11 found the rows and the test records in conflict: the rows allowed "other" and gave a voucher example,
    the test records expected nothing.
- **Conclusion:** `relationship` takes parent of, child of, sibling of, has part and part of, plus another
  specimen-to-specimen relation only in wording the submitter confirms. Roles with their own ERC000053 field are not
  repeated there. Two links are the same specimen only when their identifiers are equal; clauses are ordered by
  source property (`isPartOf`, `hasPart`, `isRelatedTo`), then record order.
- **Status:** adopted in protocol 1.7.2, set 1.6.3 (fourth fix round, approved by the project, 2026-12-10). Refined in protocol 1.7.3, set 1.6.4
  (round 12): two links are one specimen only with the same identifier scheme or issuer and value, the same IRI or
  a confirmation, not bare equal values. Refined in protocol 1.7.4, set 1.6.5 (round 13, sixth fix
  round approved by the project): identity needs the same namespace (an issuer, institution or collection code stated
  with the value, or an INSDC accession); an equal `propertyID` label such as `catalogNumber` names a kind of
  identifier, not a namespace; equal written identifiers for specimens not shown to be one go to the submitter
  (test records R35, R36). Round 14 (major, the last Codex round) found that an institution can still be too broad a
  namespace when numbering is collection-local and that the collision check skips names; by project decision no
  fix round follows, and this goes to the human reviewer (`review/mapping-review-14-triage.md`).
- **Sources:** `sources/ENA_ERC000053.xml` (relationship, sample symbiont of, specimen_voucher, proxy voucher, proxy
  biomaterial); `review/mapping-review-11-codex.md` finding 2; `protocol/conventions.md` P7.

## L30. A record gives this sample's date and also an earlier capture date: review or not? (review 11, protocol 1.7.2)

- **Question:** Protocol 1.7.1 sent an earlier collection value without ex-situ provenance to review. What if the
  record also identifies another value as this sample's collection?
- **Example:** test record R26: leg tissue sampled in Bonn on 2026-04-10 from a beetle caught in the wild on
  2025-08-02; both dates are in `dateCollected`, and the description says which is which.
- **Reasoning:**
  - Review exists so the submitter can say which value describes this sample's collection. Here the record already
    says so, and `original_*` is closed (no ex-situ provenance), so the earlier value has no field to go to.
  - Comparing the two dates as a conflict before classifying them would send a well-documented record to review for
    nothing. Classifying each value by event first avoids that.
- **Conclusion:** classify each value by event, then compare only the values left for one field. An earlier value
  without ex-situ provenance goes to review only when no value is identified as this sample's collection;
  otherwise it goes nowhere.
- **Status:** adopted in protocol 1.7.2, set 1.6.3 (P5 and the 7 ordinary rows). Round 12 found P5's example, the headers, the worked
  example and P11 not yet aligned; 1.6.4 (protocol 1.7.3) aligns them, and P11 counts lines only after P5
  classification (test record R33). Round 13 found P5's earlier-path sentence still at odds with P11, R33's
  second line a survey (not an earlier collection), and an unlabelled value next to a documented earlier value
  treated as default; 1.6.5 (protocol 1.7.4) adds P5's "Other event" case (goes nowhere, blocks nothing), takes
  such an unlabelled value out of Default, and points P11 to P5's cases. Test records R25 (ex
  situ) and R26 (not ex situ) cover it. Round 14 (major, the last Codex round) found P5's Default still at odds with
  "Other event" for an unlabelled value beside a survey value; by project decision no fix round follows, and this
  goes to the human reviewer (`review/mapping-review-14-triage.md`). Since set 1.7.0 (keys, not values; L31) the
  routing of several values is converter guidance in `docs/converter-notes.md`, where the round-14 finding is an
  open item with both readings.
- **Sources:** `protocol/conventions.md` P5; `review/mapping-review-11-codex.md` finding 1; L27.

---

## L31. Keys, not values: what belongs in a crosswalk row? (protocol 1.8.0)

- **Question:** Over review rounds 08–14 the `value_transformation` texts grew rules for several values, merging
  links, clause order, rounding and formats. Do those belong in a crosswalk row?
- **Example:** `locationOfOrigin` → `elevation` in set 1.6.5 carried event routing for several values, unit parsing
  ("3,200 ft" → 975.36) and a no-rounding rule; `isRelatedTo` → `relationship` carried pooling, identity of linked
  specimens, wording and clause order. Mean `value_transformation` length in the main set: 944 characters in 1.6.5,
  304 in 1.7.0 (53 rows).
- **Reasoning:**
  - A crosswalk maps keys: which source property feeds which target field, with which predicate and score. The
    README already said "Field level only: no value-level mapping … and no executable converter".
  - SSSOM records correspondences: the pinned schema defines a mapping justification as "an action … of showing a
    mapping to be right or reasonable" (`sources/sssom_schema_v1.0.0.yaml`). Running a conversion is a separate
    layer; the skill's process notes say "SSSOM records the correspondences; LinkML-Map runs the conversion"
    (`references/process.md`).
  - Rounds 12–14 spent their findings on value handling (paired event values, specimen identity, elevation
    precision); none asked to change a pair, predicate or score (`review/mapping-review-12-triage.md` and
    `-13-triage.md` say so; the round-14 findings propose rule text and fixtures only). The reviews were judging converter logic, not the mapping.
  - Some conditions do select the key and must stay: the P5 "Earlier collection" gate picks `original_*` over the
    ordinary field; the P6 `propertyID` label picks tolid, specimen_id or GAL_sample_id; P11 picks Start/End only
    from a line with confirmed order.
- **Conclusion:** a row keeps the source path, the conversion in a few words, the one condition that selects the
  target key, and a pointer. Value handling goes to `docs/converter-notes.md`: guidance for a converter, outside
  the mapping's scope, not reviewed. Nothing is lost: the rules moved with their citations, and the full 1.6.5 texts
  stay in `mapping/versions/1.6.5/`.
- **Status:** adopted (project decision, 2026-12-10): set 1.7.0, protocol 1.8.0. No pair, predicate, score,
  disposition or combination changed (`mapping/comparison/1.6.5_vs_1.7.0/`). Round-14 findings 1, 2 and 4 are
  closed as out of scope and listed as open items in the converter notes. 1.7.0 is unreviewed. Whether the skill
  should ask for short `value_transformation` texts is a separate open question for the project.
- **Sources:** `README.md` Status; `protocol/conventions.md` "Scope: keys, not values"; `docs/converter-notes.md`;
  `review/mapping-review-14-triage.md`; `.claude/skills/sssom-crosswalk-mapping/references/process.md` ("Optional
  extra checks before publishing").

## L32. A definition with two readings: which one when nobody can be asked? (skill review 08)

- **Question:** A source definition can sometimes be read two ways that send its value to different target fields.
  The skill tells the curator to record both readings and ask for a decision. Which reading should a run take when
  nobody can be asked?
- **Example:** `itemLocation` (L22). The BioSchemas BioSample 0.2-DRAFT page defines it as "Current location of
  the item."; the curated sheet reads it as the place the sample was taken and maps it to the ENA collection-site
  fields (country, latitude, longitude). The project ruled on 2026-12-09 that `itemLocation` is the item's current
  location and never feeds a collection-site field: the literal reading.
- **Reasoning:**
  - The literal reading is the one a reviewer can check against the definition's own words. A reading built on
    what is usual for typical records adds an assumption the definition does not state; for `itemLocation` it would
    fill the collection site with a freezer's address whenever a sample moved (L22).
  - A run where nobody can be asked still has to decide. Taking the literal reading and flagging it as the
    curator's call keeps the choice visible, so the project can overrule it later.
  - The default applies only when nobody can be asked. When the project answers, the answer decides: for
    `locationOfOrigin` (also L22) the project kept the P5 routing.
- **Conclusion:** record both readings and ask for a decision; if nobody can be asked, take the literal reading and
  flag it as your call in the row comment and the protocol. A human-made crosswalk of the same two schemas is
  compared row by row, and each difference becomes a question for the project.
- **Status:** adopted in the skill (project decision, 2026-12-10); reviewed in skill review 08 (no finding). No mapping row changed.
- **Sources:** L22; `sources/bioschemas_BioSample_type_v0.2-DRAFT.html` (property table, `itemLocation`);
  `.claude/skills/sssom-crosswalk-mapping/references/predicate_and_confidence_rubric.md` ("Referent check");
  `.claude/skills/sssom-crosswalk-mapping/SKILL.md` (phase 1, prior-art step).

## L33. Which property carries a ToLID? (protocol 1.8.1)

- **Question:** ENA's `tolid` field can be fed from BioSchemas `identifier`, from `alternateIdentifier`, or from
  both. Up to set 1.7.0 both had a conditional `narrowMatch` row under the P6 `propertyID` contract. Which property
  should carry the ToLID?
- **Example:** Test record R03 has `identifier` = PropertyValue (`propertyID` "ToLID", value `iyAndFulv7`) and an
  `alternateIdentifier` PropertyValue (`propertyID` "tolid", same value, issuer stated). Test record R07 has the
  ToLID only in `identifier`.
- **Reasoning:**
  - A human-curated crosswalk sheet by other curators maps `tolid` from `alternateIdentifier` only, and says why:
    "The Tree of Life ID (ToLID) is a stable alternate identifier assigned to a biological specimen". The sheet is
    kept locally, not in this repository, until its curators agree to publish it.
  - ENA defines `tolid` as "a unique and easy to communicate sample identifier that provides species recognition,
    differentiates between specimen of the same species and adds taxonomic context. ToLIDs are issued by
    id.tol.sanger.ac.uk" (`sources/ENA_ERC000053.xml`). A ToLID is issued by an outside service, in addition to
    the identifier the publisher gives the record.
  - In BioSchemas, `identifier` (from schema.org Thing) is "any kind of identifier for any kind of Thing";
    `alternateIdentifier` (Sample 0.3-DRAFT) is "an additional identifier for the same instance of the resource"
    (`inventory/source_properties.tsv`). An extra, externally issued id fits `alternateIdentifier`.
  - Reading `tolid` from one carrier also removes the case where `identifier` and `alternateIdentifier` give two
    different ToLIDs.
  - The cost: a record that puts its ToLID in `identifier` (R07) no longer fills `tolid`; the submitter supplies it.
- **Conclusion:** `tolid` is read from `alternateIdentifier` only (`narrowMatch`, conditional, base 0.5, P6 label
  contract). The row `identifier → tolid` is removed. P6 names the carrier. The same question for `specimen_id`
  (the curated sheet also maps it from `alternateIdentifier` only) is open for the project.
- **Status:** project decision 2026-12-10, set 1.7.1 (protocol 1.8.1); unreviewed.
- **Sources:** the human-curated crosswalk sheet, sheet 1, rows `tolid` and `specimen_id` (local only, not in this
  repository); `sources/ENA_ERC000053.xml`
  (field `tolid`); `inventory/source_properties.tsv` (`identifier`, `alternateIdentifier`); `protocol/conventions.md`
  P6; `mapping/comparison/1.7.0_vs_1.7.1/`; `mapping/test_records.tsv` (R03, R07).

## L34. Without a reference set, what can a generalisation run show? (generalisation test)

- **Question:** The skill was run blind with two ENA checklists that have no reference set (ERC000011, ERC000056).
  What can such runs establish, and what not?
- **Example:** On ERC000011 all five agents assert `dateCollected → collection_date` as `exactMatch`. Codex,
  Codex + gpt-6.2-astra and Opus also assert `taxonomicRange → lab_host`, while Sonnet and DeepSeek leave `lab_host` without a
  source property. Nothing in the run files says which side is right.
- **Reasoning:**
  - What can be checked without a reference: the run finished (`status=ok` in `RUN.meta`), the file conforms
    (`validate_sssom.py`: 0 errors in all ten runs), every field and source property has a row (positive or
    `sssom:NoTermFound`), and how many fields have a positive row.
  - What cannot: precision, recall and predicate agreement need a reference; the transfer score needs test records
    and expected values for the target (`fixtures/` exists only for ERC000053).
  - Agreement between agents is not correctness. The agents read the same skill, so a rule the skill states in a
    misleading way would be followed by all of them. Opus is also the author model.
  - The five agents agree on 11 of 58 distinct pairs (ERC000011) and 17 of 127 (ERC000056). The rest differ in
    presence or predicate, and no run file can decide between them.
- **Conclusion:** A run on a target with no reference is a check of validity and coverage, plus a map of where
  agents differ. It is not a quality score. Turning the disagreement lists into a score needs a reference set, which
  means writing answers for that checklist.
- **Status:** open. `GENERALISATION.md` reports validity, coverage and disagreements only; no reference set for
  another checklist is planned.
- **Sources:** `skill-eval/blind-test/GENERALISATION.md`; `skill-eval/blind-test/reports/generalisation/summary-ERC000011.md`
  and `summary-ERC000056.md`; `runs/generalisation-*/*/RUN.meta`.

## L35. Is low field coverage on a large MIxS checklist a failure? (generalisation test)

- **Question:** On ERC000056 (GSC MIxS Food and Production, 273 fields) the runs give a positive row to 27 to 95
  fields (10 % to 35 %). Do the unmapped fields really lack a BioSample source property?
- **Example:** `soil_ph`, `salinity`, `fermentation_temperature`, `farm_equipment_used`, `library_size`: no run
  maps them.
- **Reasoning:**
  - Across all five runs, 99 of the 273 fields have a positive row in at least one run; 174 have none.
  - By checklist group, those 174 are mostly measurements and conditions: food and agriculture 31 of 52 fields,
    treatment 18 of 20, farm 17 of 18, non-sample terms 15 of 18, local environment conditions 12 of 12,
    concentration measurement 12 of 12, growth medium 10 of 10, and the soil, internal environment and environment
    history groups.
  - BioSample 0.2-DRAFT has 60 properties (`inventory/source_properties.tsv`). None of them is a measurement of
    soil, water, air, fermentation, a growth medium or a farm. The only carrier for such values is the generic
    `additionalProperty` key/value list, and all ten runs leave it as a no-match row.
  - The check was made per group, not field by field. A few unmapped fields have a loose candidate: for example
    `observed_biotic_relationship` (`isRelatedTo`), `known_pathogenicity` (`associatedDisease`) and
    `sampling_time_point` (`dateCollected`). For these the runs' decision was not checked here.
- **Conclusion:** On a checklist made mostly of environmental and production measurements, low field coverage from
  a BioSample source is expected and is not by itself a sign that the skill failed. Coverage of mandatory fields (2
  of 2 in every run) and of the fields that have a source candidate say more than the overall share.
- **Status:** open (observation from one checklist; nothing changed). The per-run counts by field group are in `skill-eval/blind-test/GENERALISATION.md`
  (ERC000056 results). Follow-ups are listed there under "Open follow-ups".
- **Sources:** `sources/ENA_ERC000056.xml` (field groups); `inventory/source_properties.tsv`; the five
  `runs/generalisation-ERC000056/*/*.sssom.tsv` files; `reports/generalisation/summary-ERC000056.md`.

## L36. Which points of the skill did the generalisation runs find unclear? (generalisation test)

- **Question:** The runs' `NOTES.md` files list points where the skill was unclear. Which of them hold when checked
  against the skill and the sources?
- **Example:** The DeepSeek run on ERC000056 left `subject_type` empty on every row; the other nine runs wrote
  `rdf property` on every row with a real subject.
- **Reasoning:**
  - **ENA `label`: `<LABEL>` or `<NAME>`?** `generalisation-ERC000011/pi-deepseek/NOTES.md` lines 76–81. The skill
    says `<LABEL>`, "the attribute tag used in submissions" (`references/inventory_format.md` line 9,
    `scripts/extract_ena_checklist.py` line 5). `<LABEL>` and `<NAME>` differ for 4 of 30 fields in ERC000011
    and 258 of 273 in ERC000056, so the choice matters more on MIxS checklists. Which form ENA accepts as the
    attribute tag was not checked here against ENA documentation.
  - **`subject_type` for RDF properties.** `generalisation-ERC000011/pi-deepseek/NOTES.md` lines 85–88 and
    `generalisation-ERC000056/pi-deepseek/NOTES.md` lines 50–53 and 97–100. The second note says the pinned SSSOM
    schema has no `rdf property` value; that is wrong: `sources/sssom_schema_v1.0.0.yaml` line 55 lists
    `rdf property` (`rdf:Property`). The config key in `assets/set_config.template.yaml` line 14 is a row value
    that the builder writes only on rows with a real subject (`scripts/build_sssom.py` line 191). `SKILL.md` line 222
    warns against a *header* value. The skill is consistent, but the template comment does not say "row value", and
    one run read the two as a conflict.
  - **No example no-match row in the curation template.** `generalisation-ERC000011/pi-deepseek/NOTES.md` lines
    101–103 and `generalisation-ERC000056/pi-deepseek/NOTES.md` lines 101–103. `assets/curation.template.tsv` is
    one header line. The ERC000056 run says it wrote the two sentinel forms the wrong way round first and the builder caught it;
    and the archived file has 0 validator errors.
  - **Hundreds of unmapped fields: `external` or `gap`?** `generalisation-ERC000056/sonnet/NOTES.md` line 30,
    `generalisation-ERC000011/pi-deepseek/NOTES.md` lines 97–100, `generalisation-ERC000056/pi-deepseek/NOTES.md`
    lines 104–107, `generalisation-ERC000011/opus-high/NOTES.md` lines 82–84, `generalisation-ERC000056/opus-high/NOTES.md`
    lines 78–81. The rubric ("Dispositions", `references/predicate_and_confidence_rubric.md` lines 383–390) says
    `external` when "you can name where the value comes from (e.g. the submitter)". In a submission use case the
    submitter can always be named. On ERC000056 the runs split: Opus 41 `external` and 187 `gap`; Sonnet 232 and 1;
    DeepSeek 238 and 8; Codex + gpt-6.2-sol 174 and 4; Codex + gpt-6.2-astra 211 and 0.
- **Conclusion:** Two points are real gaps in the skill text: when "the submitter" counts as a named origin
  (the runs' `external`/`gap` split shows it changes the result), and which ENA tag is the `label`. The
  `subject_type` point is a wording issue; the run's stated reason was wrong. The missing no-match example cost one
  run a rebuild but no error in the output.
- **Status:** open. The skill was not changed (it is frozen at 7.0 for this test).
- **Sources:** the `NOTES.md` lines above; `.claude/skills/sssom-crosswalk-mapping/` (files and lines above);
  `sources/sssom_schema_v1.0.0.yaml`; `sources/ENA_ERC000011.xml`, `sources/ENA_ERC000056.xml`; the
  `disposition` column of each `runs/generalisation-ERC000056/*/curation.main.tsv`.

## L37. Do Codex's extra pairs on the new checklists repeat its iteration-7 pattern? (generalisation test)

- **Question:** In iteration 7 Codex asserted the most pairs and missed the pass bar on precision. Do its extra
  pairs on ERC000011 and ERC000056 look the same?
- **Example:** `taxonomicRange → lab_host` and `taxonomicRange → host_scientific_name` on ERC000011; in iteration 7,
  Codex asserted `taxonomicRange → culture_or_strain_id` in 2 of 3 attempts.
- **Reasoning:**
  - Iteration 7: Codex averaged 66.3 pairs per attempt against 52 in the reference, with 72.6 % strict precision
    ([BENCHMARK.md](../skill-eval/blind-test/BENCHMARK.md)). Reference 1.7.1 maps `taxonomicRange` to no
    checklist field, and `culture_or_strain_id` from it is not an accepted extra (`accepted-extras-1.7.1.tsv`).
  - ERC000011: the `taxonomicRange` pairs to `strain`, `lab_host` and `host_scientific_name` are asserted by
    Codex + gpt-6.2-sol, Codex + gpt-6.2-astra and Opus, not only by Codex + gpt-6.2-sol. Codex + gpt-6.2-sol has no pair here that no other run asserts.
  - ERC000056: Codex asserts 106 positive rows, the most of any run, and 44 pairs that no other run asserts
    (Codex + gpt-6.2-astra 9, Opus 5, Sonnet 1, DeepSeek 0). Among them are 10 from `taxonomicRange` (host, starter, spike-in
    and culture-result fields), 7 from `associatedPhenotype` (host measurements, trophic level, relation to oxygen)
    and 7 from `sampleProcess`.
  - Codex + gpt-6.2-astra, the other Codex model, shares 61 pairs with Codex + gpt-6.2-sol, all with the same predicate, and asserts
    fewer pairs (75 positive rows).
- **Conclusion:** Observation, not a verdict: on the large checklist Codex again asserts many pairs no other agent
  asserts, as in iteration 7, and several reuse a broad property (`taxonomicRange`, `associatedPhenotype`) for
  specific fields. On the small checklist the doubtful-looking `taxonomicRange` pairs are shared with two other
  agents. Without a reference, none of these pairs is shown wrong.
- **Status:** open.
- **Sources:** `skill-eval/blind-test/reports/generalisation/summary-ERC000011.md`, `summary-ERC000056.md`;
  `runs/iteration-7/attempt-1/codex/` and `attempt-3/codex/` (`taxonomicRange` rows);
  `mapping/versions/1.7.1/`; `skill-eval/blind-test/accepted-extras-1.7.1.tsv`; `skill-eval/blind-test/BENCHMARK.md`
  (iteration 7).

## L38. Does a second Codex model change the precision/recall picture on ERC000053? (iteration 7, Codex + gpt-6.2-astra)

- **Question:** In iteration 7 Codex (`gpt-6.2-sol`) found the most reference pairs but missed the pass bar on
  precision. Is that the harness, or the model? Codex with `gpt-6.2-astra`, added later with the same inputs, is a
  second data point.
- **Example:** `isRelatedTo → bio material`, `isRelatedTo → culture or strain id` and `isRelatedTo → sample derived
  from` are in every attempt of both Codex models and not in reference 1.7.1 or `accepted-extras-1.7.1.tsv`.
- **Reasoning:**
  - Pooled against 1.7.1: gpt-6.2-astra recall 91.0 % (142/156), gpt-6.2-sol 91.7 % (143/156); strict precision gpt-6.2-astra 63.4 %
    (142/224), Codex 71.9 % (143/199); precision with accepted extras 76.3 % against 79.4 %; predicate agreement on
    shared pairs 97.9 % (139/142) against 91.6 % (131/143).
  - gpt-6.2-astra's pair count varies most of all agents: 92, 54 and 78. Attempts 1 and 3 assert all 17 accepted extras
    (generic agent → role fields), attempt 2 only 4; its remaining extra pairs come mostly from `collector`,
    `hasPart`, `isRelatedTo` and `isPartOf`.
  - Both Codex models miss the precision bar; Sonnet, in another harness, meets it with the same skill and brief.
- **Conclusion:** Observation, not a verdict: the wide-recall, low-precision pattern holds for both Codex models, so
  it is not one model's quirk; it may come from the harness, the model family or both, which three attempts per
  model cannot separate. gpt-6.2-astra picks the reference's predicate more often on the pairs it shares. Whether its extra
  pairs are wrong or the reference too narrow needs the human review.
- **Status:** open.
- **Sources:** `skill-eval/blind-test/benchmark.json` (iteration 7, `codex`, `codex-astra` entries, `by_ref["1.7.1"]`);
  `skill-eval/blind-test/BENCHMARK.md` (results A, pass bar); `skill-eval/blind-test/runs/iteration-7/attempt-*/codex-astra/`;
  `skill-eval/blind-test/accepted-extras-1.7.1.tsv`.
