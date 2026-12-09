# Learnings

One entry per question, case or lesson. Newest last. Each entry has the same fields:

- **Question**: what was asked or observed.
- **Example**: the rows or files concerned.
- **Reasoning**: the evidence and the argument.
- **Conclusion**: what we decided or believe now.
- **Status**: `adopted`, `proposed`, `open` or `superseded`, plus what changed in the repo.
- **Sources**: where the evidence is.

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
- **Status:** superseded in 1.4.0 (current: 1.4.1). At strictness level 2, `sex` is `exactMatch` with a note (L16).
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
- **Status:** adopted as protocol 1.4, P9 (level 2), set 1.4.0. The owner also counted object → name
  (`collector`) as a representation change (L16). The eval grader still checks the level-3 rule, which is the
  skill's default when nobody can be asked.
- **Sources:** [SKOS Reference §10](https://www.w3.org/TR/skos-reference/#mapping); `protocol/conventions.md`.

## L3. Why do no-match rows use `skos:exactMatch`, not "notApplicable"?

- **Question:** Why `exactMatch` with `sssom:NoTermFound`? Is that what SSSOM 1.0 says?
- **Example:** `sssom:NoTermFound  skos:exactMatch  ERC000053:latitude_start` (disposition `external`).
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
- **Reasoning:** The floor is about evidence. The weighting expresses the owner's preference for a property's
  own fields over inherited ones.
- **Conclusion:** The 0.5 floor applies to `base_confidence` only. Use a weighting only when the owner asks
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
- **Example:** `sssom:NoTermFound  ?  ERC000053:latitude_start`.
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
    predicate". Switch to `mappingRelation` only if the owner prefers meaning over the example convention. That
    would need a protocol bump and a change to the two script checks.
- **Decision (owner, 2026-12-08):** keep `skos:exactMatch` and document it in the files.
- **Status:** adopted in mapping set 1.3.1. Header comment item (11) in both SSSOM files, also added to the
  skill's `set_config.template.yaml`. No rows changed.
- **Sources:** [SKOS Reference §10, skos:mappingRelation](https://www.w3.org/TR/skos-reference/#mapping);
  `sources/sssom_schema_v1.0.0.yaml` (`predicate_id`: range EntityReference); L3.

## L10. Is there a "notApplicable" (or other negative) predicate?

- **Question:** Does any standard vocabulary have a predicate meaning "not applicable" or "no match"?
- **Example:** Target fields such as `ERC000053:latitude_start` with no BioSchemas source.
- **Reasoning:** I checked SSSOM 1.0.0, the current SSSOM development schema, the SEMAPV terms and SKOS:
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
- **Example:** All 92 main and 10 core rows carry `semapv:UnspecifiedMatching`.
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
  - `scientificName → NoTermFound`: `no-match`. `NoTermFound → latitude_start`: `external`.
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
- **Example:**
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
- **Status:** adopted (review round 1, finding 12; triage accepted).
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
- **Status:** adopted (rubric). Partitive `narrowMatch`/`broadMatch` considered and rejected as ambiguous.
- **Sources:** `mapping/curation.main.tsv`; `inventory/*.tsv` (definitions); skill
  `references/predicate_and_confidence_rubric.md` lines 12–16; `protocol/conventions.md` P5;
  [SKOS Primer §2.3, §2.3.1, §4.7](https://www.w3.org/TR/skos-primer/).

## L16. How strict should a mapping be? (strictness levels)

- **Question:** Should the skill always use the strictest predicates, or should the owner choose, starting loose?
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
- **Status:** adopted in protocol 1.4.1, refined in 1.4.2 after round 05 (conservative options for the owner to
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
- **Status:** in the skill's rubric since the blind test (no change to 1.4.2, which already follows it). In the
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
- **Status:** rubric changed (coverage question), not re-tested. Reference comment change open for the next
  version. Second-reviewer question.
- **Sources:** `skill-eval/blind-test/BENCHMARK.md`; `skill-eval/blind-test/adjudication.md` (iteration 3);
  `sources/ENA_ERC000053.xml` (`organism part`, `project name`); `sources/bioschemas_BioSample_type_v0.2-DRAFT.jsonld`
  (`anatomicalStructure`); `sources/bioschemas_Sample_type_v0.3-DRAFT.jsonld` (`project`).

## L21. What does sssom-py's `sssom validate` check, and what does it not? (reference validator added)

- **Question:** We added sssom-py 0.4.23 (the reference SSSOM toolkit) as a second validator. Does it catch the
  same problems as `validate_sssom.py`, and how does it signal a failure?
- **Example:** Both mapping files; copies with a broken `mapping_justification` (`semapv:NotAJustification`), with
  the `#mapping_set_id` line removed, and with the `#license` line removed.
- **Reasoning:**
  - Broken justification: `sssom validate` prints `Error: Your mapping set has 10 validation errors` and exits 1.
    The command raises `click.ClickException` on failing results (`sssom/cli.py`, `validate`). An earlier claim in
    this session that it exits 0 on errors was a measurement mistake: the shell's `$?` was read after a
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
