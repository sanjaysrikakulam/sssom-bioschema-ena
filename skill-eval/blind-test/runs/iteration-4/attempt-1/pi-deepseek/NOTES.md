# Notes: calls made on the owner's behalf, and gaps in the skill

This run was non-interactive. BRIEF.md supplied the owner's decisions on scope, weighting, strictness level 2,
format and conditional rows. Everything else that the skill would normally ask the owner was decided by the
curator (the AI agent) and is listed here. Nothing is recorded as the owner's decision unless BRIEF.md states it.

## 1. Designer's calls

| # | Call | Why / where recorded |
|---|---|---|
| 1 | Used `/usr/bin/python3 -I` for all scripts. | The default `python3` (`~/miniforge3/envs/delegate/bin/python3`) has no PyYAML; `/usr/bin/python3` has PyYAML 6.0.1. No packages were installed. |
| 2 | Proceeded without `sssom-py`. | `sssom --version` and `.venv/bin/sssom --version` are absent. The skill says to ask the user; nobody could be asked. The pinned SSSOM 1.0 schema validator `validate_sssom.py` is the only validator used. |
| 3 | Licence CC BY 4.0 for the mapping output. | The owner did not state a licence. The mapping output is our creation; CC BY 4.0 is the curator's call. Source and target licences are in `sources/manifest.tsv` (known ones recorded, others `TODO`). Owner should confirm. |
| 4 | `mapping_set_id` is a provisional, unregistered w3id-shaped IRI. | `https://w3id.org/gbh2026/mapping/bioschemas-biosample-0.2draft_to_ena-erc000053`. The set comment says it is not registered. No w3id was created. |
| 5 | Target scope is bounded to ERC000053; no second set for ENA sample-object fields. | BRIEF.md says all ERC000053 fields and every target field; it does not ask for ENA `TAXON_ID`, `SCIENTIFIC_NAME`, `TITLE`, `alias`, etc. Those fields are named in the no-match comments for `scientificName` and `taxonomicRange`. |
| 6 | Conditional selector rows are asserted. | BRIEF.md decision 5. Every asserted selector row is `relatedMatch` with the condition in `value_transformation`; project-written selectors are capped at 0.60 (specimen_id 0.55). Conventions are in `protocol/conventions.md`. |
| 7 | No independent review. | No reviewer tool or person was available. The review is `pending`, `0 of 2`. No names, ORCIDs or outcomes were invented. `review/review_record.md` is a pending record, not a completed review. |
| 8 | No human participant name, institution or ORCID/ROR. | The Top sheet participant cells are `deferred` with notes. `creator_label` is a `TODO` placeholder; `author_id` and `reviewer_id` are empty. The validator's three warnings are expected and are not silenced with fake values. |
| 9 | Maintenance is not decided. | The checklist answer is `other` with a note; the output is a hackathon deliverable. Hosting is `deferred` until review. |
| 10 | Prior art answer is `unknown`, not `no`. | The check was offline only. No published BioSchemas BioSample -> ERC000053 crosswalk was found in the supplied files, but that is not proof none exists. |
| 11 | Version 0.1.1 supersedes 0.1.0 before any review. | 0.1.0 was a complete first build. Before the review, two pre-review improvements were made: the `collector` -> `collecting_institution` row now also covers a Person's `affiliation`, and `alternateIdentifier` -> `specimen_id` was added as an alternative. The 0.1.0 snapshot is kept; 0.1.1 is the current draft and is what the Review sheet points at. The comparison is `mapping/comparison/0.1.0_vs_0.1.1/main.diff.md`. |
| 12 | The two collector -> collecting_institution conditions are one row, not two. | The builder refuses a duplicate (subject, object) pair. The row gives Path A (Organization) and Path B (Person affiliation) with precedence, base 0.60, combination `alone` because it is the only row feeding that target. |
| 13 | `identifier` and `alternateIdentifier` are both allowed to carry a specimen identifier. | This follows the project key convention. `identifier` takes precedence; `alternateIdentifier` applies only when `identifier` yields no usable specimen identifier. Both are capped at 0.55. The ToLID route is separate (published issuer/namespace, 0.60). |
| 14 | `collecting_institution` is not a second mandatory external. | The Organization path plus the Person-affiliation path gives a local route for both kinds of collector; a Person with no affiliation still goes to the submitter. |
| 15 | The ordinary/original geographic routing is a written project rule. | The target has both ordinary and `original_*` fields. The source `locationOfOrigin` explicitly says "originally collected". The rule is: ordinary fields by default; original fields only when the record documents an earlier zoo/botanic/culture collection event and the value is that earlier place; never both. See `protocol/conventions.md` section 2. |

## 2. Decisions taken from BRIEF.md, not re-asked

- Scope: 60 BioSample properties (7 own, 5 BioChemEntity, 37 Sample 0.3-DRAFT, 11 Thing) and all 42 ERC000053 fields.
- Confidence: `confidence = base_confidence x 0.75` for inherited properties; the builder computes it.
- Strictness level 2: name, definition and value types.
- Format: SKOS predicates, source -> target, one row per pair, `sssom:NoTermFound` for unmapped entities, SSSOM/TSV.
- Conditional rows: assert eligible selectors as `relatedMatch`, condition in `value_transformation`, base <= 0.60
  when the project writes the selector convention.

## 3. Open TODO placeholders and deferred items

- `creator_label`: `TODO: participant name (AI-drafted; no human creator named)`.
- `author_id`, `reviewer_id`: empty. `build_sssom.py --promote` was not run.
- `mapping_set_id`: provisional, unregistered.
- Licence: CC BY 4.0 is a curator call; owner should confirm.
- Review: pending, 0 of 2. No review route chosen.
- Hosting and Maintenance checklist sheets: `deferred` with notes.
- Top sheet participant name, institution, ORCID/ROR: `deferred` with notes.
- Source licences not stated in the supplied files remain `TODO` in `sources/manifest.tsv` (BioSample JSON-LD, Sample
  JSON-LD, ENA checklist XML, SSSOM schema). The BioSchemas page footer and the XSD headers are recorded.

## 4. Inventory counts and identity/range evidence

- Source: **60 properties** = 7 BioSample own + 5 BioChemEntity + 37 Sample 0.3-DRAFT + 11 Thing. The type page is
  the roster; the JSON-LD files declare only a subset (the BioSample file declares the 7 own properties; the Sample
  file declares the inherited Sample properties). The extractor writes both the full inventory
  (`inventory/source_properties.all.tsv`) and the in-scope file (`inventory/source_properties.tsv`); they are identical
  because the whole type is in scope.
- Target: **42 fields** = 10 mandatory + 3 recommended + 29 optional, in 15 field groups.
- Identity differences are kept, not "fixed": BioSample JSON-LD uses the `https://` draft namespace, Sample JSON-LD
  uses `http://`, and the type page links schema.org or draft IRIs depending on the property. The builder adds
  identity notes to the affected rows.
- Range differences are kept and noted (for example `scientificName` has `TaxonName` on the page but not in the
  JSON-LD; `associatedPhenotype` has `bioschemastypesdrafts:Phenotype` on the page; `alternateIdentifier`, `keywords`,
  `instrument`, `environmentalSystem`, `sampleType`, `sampleProcess`, `isRelatedTo`, `hasPart`, `isPartOf` differ).
- Target value lists were read from the checklist XML, not only from `n_values`. `extract_ena_checklist.py` counts
  values but does not export the values themselves; the curator read them in the XML.

## 5. What the skill did not make clear, or where it was hard to use

These are reported as requested. They did not block the run, but they are places where the skill or its scripts
could be clearer.

1. **Duplicate (subject, object) pairs versus alternative conditions.** The builder rejects a second row for the same
   pair, and the validation rule says "one row per subject-object pair". But the rubric asks for alternative
   conditions on the same pair (for example an Organization collector and a Person affiliation both feeding
   `collecting_institution`). The skill does not say how to encode that: as one row with alternative paths, or as
   two rows with different conditions. I used one row with Path A/Path B, because two rows fail the builder. A
   sentence in the skill or a builder feature for "alternative condition" rows would remove the ambiguity.
2. **When a condition is a guard and when it is a selector.** The "Definitions first" test is clear in principle,
   but `locationOfOrigin` is a hard case: its definition says "originally collected", while the target has both an
   ordinary and an `original_*` collection event. I treated the ordinary event as the default confirmation and the
   earlier event as a selector. The skill could give a geographic/collection-event example, as it does for loans and
   station siting.
3. **One value, two event variants.** The referent check says "one value never feeds both an ordinary and an
   earlier-event variant", but the target has *pairs* of fields for both. A mapping that wants to cover both
   variants needs two positive rows whose conditions route the value. The skill does not say whether such paired
   rows are allowed when the routing rule is explicit; I assumed yes because otherwise the original fields could
   only be `external`. A worked example of the allowed shape would help.
4. **Review C9 dropdown.** The checklist's own list validation splits at every comma, so the minor route appears as
   two items. The skill documents this and says to answer the first part; I did not need it because the review is
   pending, but the quirk remains a workbook bug rather than a skill bug.
5. **`fill_checklist.py --check-only` and `deferred`.** The checker accepts `deferred` even for a dropdown cell when
   a note exists (the code checks `deferred` before the dropdown). That is useful for pending phases, but the
   instructions do not say explicitly that `deferred` is allowed in a dropdown cell. I used it for Review C5-C9,
   Hosting and Maintenance, with notes.
6. **`sssom-py` absence.** The skill says to ask the user whether to install it or proceed with only
   `validate_sssom.py`. In a non-interactive run there is no way to ask; the brief says no downloads. I recorded the
   call and proceeded. The skill's suggested fallback text ("If nobody can be asked, go on without it and say so")
   is in the pre-mapping phase, but the exact place to record it is not specified; I put it here and in the
   protocol's calls section.
7. **Set identifier for an unregistered set.** The template says to say in the comment whether `mapping_set_id` is
   provisional or unregistered, but a provisional w3id-shaped IRI can look like a claim of registration. I used the
   w3id shape and stated "provisional, unregistered" in the comment and here. A recommended placeholder pattern
   (for example `https://example.org/...`) would be clearer.
8. **Licence of the output.** The skill says the licence is the owner's decision, but the brief gives no licence and
   no way to ask. I made a call (CC BY 4.0) and flagged it. The skill's "Pitfalls" do not mention that the output
   licence must also be checked against source/target licences; I kept the source/target licences separate in the
   manifest.
9. **No explicit instruction on version bumping for a pre-review improvement.** The skill says to bump
   `mapping_set_version` and `protocol_version` before rebuilding after a minor review finding. Before any review,
   I still bumped 0.1.0 -> 0.1.1 rather than editing the 0.1.0 snapshot, because the skill says snapshots are
   immutable. This is consistent, but the skill could say that any row change after the first snapshot gets a new
   version.
10. **The target's `original_*` date field.** The skill says to decide paired ordinary/original fields explicitly and
    to state what evidence is missing for a no-match row. I left `original_collection_date` `external` because
    `dateCollected` is the ordinary collection date, while `locationOfOrigin` explicitly says "originally collected".
    A reviewer may see this as inconsistent with the `original_geographic_location*` rows. The reasoning is in the
    no-match comment; the skill could give a date example of this distinction.

## 6. Review status

- Reviewers: none.
- Independent assessments: **0 of 2**. The drafting agent's self-check counts as 0.
- Decision: **pending, provisional (0 of 2)**.
- Promotion: not run. `semapv:ManualMappingCuration`, `author_id` and `reviewer_id` are absent.
- The mapping file is a draft. It must not be published as a reviewed crosswalk until a human curator checks every
  row and a second person reviews the set.
