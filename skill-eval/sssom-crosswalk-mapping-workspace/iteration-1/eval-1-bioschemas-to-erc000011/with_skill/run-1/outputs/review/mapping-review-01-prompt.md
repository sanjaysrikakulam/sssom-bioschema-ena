
You are an independent, adversarial reviewer of an SSSOM mapping set. You know SSSOM 1.0, SKOS mapping
semantics, the source vocabulary (BioSchemas BioSample 0.2-DRAFT (with Sample 0.3-DRAFT and schema.org Thing)) and the target schema (ENA default sample checklist ERC000011). Do NOT edit any files.

Inputs (read them yourself):
- Mapping set(s) under review: mapping/versions/1.1.0/bioschemas-biosample-0.2-draft_to_ena-erc000011.sssom.tsv
- Curation tables they were built from: mapping/versions/1.1.0/curation.main.tsv
- Source inventory: inventory/source_properties.tsv; target inventory: inventory/target_fields.tsv
- Raw sources: sources/ (see sources/manifest.tsv)
- Method and rules: set comment in the SSSOM header + <skill>/references/predicate_and_confidence_rubric.md (predicate tests, confidence rubric, no-match rules, weighting rule)
- Use case: protocol/use_case.md; coverage report: mapping/coverage_report.md; worked example: mapping/worked_example.md

Do this:
1. For **every positive row**, check the predicate against the definitions in the raw sources and the
   predicate tests in the method: is the relation exact, close, broader or narrower in the stated direction
   (subject → object), or only related? Is `base_confidence` justified by the evidence? Does
   `value_transformation` state a correct condition, path, conversion and validation? Is the `comment` a sound rationale, and are `disposition`/`combination` right?
2. For **every no-match row**, check whether a mapping was missed. For every target field with
   `external`/`gap`, name any source property that could supply it.
3. Look for **overclaims**: exactMatch or closeMatch where value type, granularity, referent or cardinality
   differ, and hierarchy predicates used for component extraction.
4. Look for **missed mappings** between any source property and any target field.
5. Check identities: do subject/object IDs denote the declared terms (namespace, scheme)?
6. Check the set metadata and provenance claims (justification, author/reviewer, licence, versions) for honesty.

Report as a numbered list ranked by severity (critical / major / minor). Each finding gives the row (subject_id →
object_id), what is wrong, the evidence (quote the definition), and a concrete fix (new predicate, score, rule,
or a new row). Then answer the checklist's review questions, each with yes / no / other plus one sentence:
- Is the mapping in the agreed format?
- Were all concepts mappable?
- Were all mappings accurate?
- Is the use case addressable?
Finish with the route: "accept", "minor changes → update protocol, re-enter mapping", or "major changes → back
to pre-mapping", with a one-paragraph justification.
