This is review round 08 of mapping set 1.5.0 (protocol 1.6.0). It follows round 07 (review/mapping-review-07-codex.md,
triage review/mapping-review-07-triage.md) on 1.4.4; 1.4.5 applied that triage. The change 1.4.5 -> 1.5.0 is in
mapping/comparison/1.4.5_vs_1.5.0/ (both versions of each set and *.diff.md). Review the full 1.5.0 set, with extra care
for the 15 added and 26 changed rows.

The use-case owner decided the following on 2026-12-09 after comparing with a curated sheet made by other curators
(not available to you); judge each row against these decisions, and report a disagreement with a decision itself as a
finding for the owner, on its stated grounds: P9 ordered predicate tests ("the qualifier wins": an earlier event,
start/end, derivation, specific role or kind of relation -> narrowMatch; a selected or extracted value of the same kind
-> closeMatch; a lookup or confirmed alias -> relatedMatch); generic roles and relations (maintainer, contactPoint,
contributor, isRelatedTo) may feed specific role or relation fields with a confirming guard only when no more specific
source property exists, one agent per role, the submitter picks when a single-valued field has several confirmed agents;
start/end positions only from one GeoShape line under locationOfOrigin by the P5 default routing (P11); itemLocation is
the current location and never feeds collection-site fields; alternateIdentifier -> specimen_voucher,
alternateIdentifier -> culture_or_strain_id and locationOfOrigin -> depth stay unmapped; studyTitle and studyID ->
project name stay relatedMatch; cellType -> culture_or_strain_id is narrowMatch; core alias rows closeMatch.

You are an independent, adversarial reviewer of an SSSOM mapping set. You know SSSOM 1.0, SKOS mapping
semantics, the source vocabulary (BioSchemas BioSample 0.2-DRAFT (with Sample 0.3-DRAFT and schema.org)) and the target schema (ENA sample checklist ERC000053 (Tree of Life) and ENA sample core fields). Do NOT edit any files.

Inputs (read them yourself):
- Mapping set(s) under review: mapping/versions/1.5.0/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv and mapping/versions/1.5.0/bioschemas-biosample-0.2-draft_to_ena-sample-core.sssom.tsv
- Curation tables they were built from: mapping/versions/1.5.0/curation.main.tsv, mapping/versions/1.5.0/curation.core.tsv
- Source inventory: inventory/source_properties.tsv; target inventory: inventory/target_fields.tsv and inventory/ena_sample_core_fields.tsv
- Raw sources: sources/ (manifest.tsv lists each file; the schema.org V30.1 pages schemaorg_*.html are new in this version)
- Method and rules: protocol/conventions.md (protocol 1.6.0; P9 ordered tests, P10, P11, P12 are new or changed) (predicate tests, confidence rubric, no-match rules, weighting rule)
- Use case: protocol/use_case.md; coverage report: mapping/versions/1.5.0/coverage_report.md; worked example: mapping/versions/1.5.0/worked_example.md
- Agreed strictness level: 2 (1 loose, 2 standard, 3 strict; see the predicate tests in the method)
- Owner's answer to the conditional-rows question (protocol/conventions.md P10): assert. The question was: "Choose whether to
  assert eligible rows whose source definition does not establish the target kind, role, referent or event (a
  selector). Rows the definitions support stay under either choice; record the validation or confirmation they
  need." Check that every selector row follows the answer (asserted with the predicate the method's ordered tests
  give and the condition in `value_transformation`, or the target `external` with the candidate named), earlier-event variant rows included; that rows the definitions
  support kept their predicate and state the validation or confirmation they need; and that the 0.60 cap is
  applied only where a selector convention the project writes supplies semantic evidence the mapping needs.
- Calls the curator made without the owner (scope, licence, conventions, identifier contracts, event rules):
  protocol/checklist_answers.yaml and the header comment of the main set (e.g. the notes file or the "calls" section of the use case). Leave it out if there are none.

Do this:
1. For **every positive row**, check the predicate against the definitions in the raw sources and the
   predicate tests in the method: is the relation exact, close, broader or narrower in the stated direction
   (subject → object), or only related? Is `base_confidence` justified by the evidence? Does
   `value_transformation` state a correct condition, path, conversion and validation? Is the `comment` a sound rationale, and are `disposition`/`combination` right?
2. For **every no-match row**, check whether a mapping was missed. For every target field with
   `external`/`gap`, name any source property that could supply it.
3. Look for **overclaims and underclaims against the agreed strictness level**: an exactMatch the level does not
   allow (at level 2, values that cannot carry over without losing what the target asks for; at level 3, any
   difference in value type, event or purpose qualifier), a weaker predicate where the level allows exactMatch,
   differences in granularity, referent or cardinality, and a predicate that skips the method's ordered tests (e.g.
   a hierarchy predicate for a plain component, or `closeMatch` where the target adds a qualifier the source lacks).
   A generic role or relation feeding a specific role or relation field needs a confirming guard and no more
   specific source property; a value read inside a nested type needs that type's definition (pinned, or the
   comment says it is not).
4. Look for **missed mappings** between any source property and any target field.
5. Check identities: do subject/object IDs denote the declared terms (namespace, scheme)?
6. Check the set metadata and provenance claims (justification, author/reviewer, licence, versions) for honesty.
7. Judge each of the curator's own calls: is it needed, is it recorded as the curator's (not the owner's), and does
   any row rely on a convention the curator wrote itself (e.g. a key or `propertyID` contract) with a predicate or
   score stronger than that evidence supports?

Report as a numbered list ranked by severity (critical / major / minor). Each finding gives the row (subject_id →
object_id), what is wrong, the evidence (quote the definition), and a concrete fix (new predicate, score, rule,
or a new row). Then answer the checklist's review questions, each with yes / no / other plus one sentence:
- Is the mapping in the agreed format?
- Were all concepts mappable?
- Were all mappings accurate?
- Is the use case addressable?
Finish with the route: "accept", "minor changes → update protocol, re-enter mapping", or "major changes → back
to pre-mapping", with a one-paragraph justification.

