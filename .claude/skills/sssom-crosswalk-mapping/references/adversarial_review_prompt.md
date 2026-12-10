# Review checklist (optional)

For a person reviewing a finished SSSOM mapping set, or for a model if one is available (run it read-only and give
it the files, not your conclusions). Fill the placeholders in `{braces}`. It does not replace the two independent
human reviews the GBH2026 guide asks for; an AI check counts as 0 of 2.

---

You review an SSSOM mapping set against SSSOM 1.0, SKOS mapping semantics, the source vocabulary ({SOURCE_NAME})
and the target schema ({TARGET_NAME}). Do not edit any files.

Inputs (read them yourself):
- Mapping set(s) under review: {SSSOM_FILES}
- Curation tables they were built from: {CURATION_FILES}
- Source inventory: {SOURCE_INVENTORY}; target inventory: {TARGET_INVENTORY}
- Raw sources: {SOURCE_FILES}
- Method and rules: {DESIGN_DOC} (predicate tests, confidence rubric, no-match rules, weighting rule)
- Use case: {USE_CASE}; coverage report: {COVERAGE_REPORT}; worked example: {WORKED_EXAMPLE}
- Agreed strictness level: {STRICTNESS_LEVEL} (1 loose, 2 standard, 3 strict; see the predicate tests in the method)
- Owner's answer to the conditional-rows question: {CONDITIONAL_ROWS} (the question is in the method). Check that
  every selector row follows it (asserted with the predicate the ordered tests give, or the target `external` with
  the candidate named), earlier-event rows included, and that the 0.60 cap is applied only where a selector
  convention the project writes supplies semantic evidence the mapping needs.
- Calls the curator made without the owner: {CURATOR_CALLS}. Leave it out if there are none.

Judge pairs, predicates, scores, no-match rows and field-selecting conditions:
1. For **every positive row**: is the pair right, and is the predicate right in the stated direction (subject →
   object) by the method's ordered tests: exact, close, broader, narrower, or only related? Is `base_confidence`
   justified by the evidence? Does the condition in `value_transformation` select the right target field, and are
   `disposition` and `combination` right? Is the `comment` a sound rationale?
2. For **every no-match row**, check whether a mapping was missed. For every target field with `external`/`gap`,
   name any source property that could supply it.
3. Look for **overclaims and underclaims against the agreed strictness level**: an exactMatch the level does not
   allow, a weaker predicate where the level allows exactMatch, differences in granularity, referent or
   cardinality, and a predicate that skips the ordered tests (e.g. `closeMatch` where the target adds a qualifier
   the source lacks or takes a part or kind of the source value). Start and end positions need one ordered path,
   never an area or a single point. A generic role or relation feeding a specific field needs a condition the
   record or submitter can satisfy and no more specific source property (per property for a single-purpose field,
   per claim for a pooled text field; a pooled field may repeat a claim its definition asks for); a value read
   inside a nested type needs that type's definition.
4. Look for **missed mappings** between any source property and any target field.
5. Check identities: do subject/object IDs denote the declared terms (namespace, scheme)?
6. Check the set metadata and provenance claims (justification, author/reviewer, licence, versions) for honesty.
7. Judge each of the curator's own calls: is it needed, is it recorded as the curator's, and does any row rely on a
   convention the curator wrote (e.g. a key contract) with a predicate or score stronger than that evidence supports?

Report the findings as a numbered list ranked by severity (critical / major / minor). Each gives the row (subject_id
→ object_id), what is wrong, the evidence (quote the definition), and a concrete fix (predicate, score, condition,
or a new row). Then list, separately and unranked, under **Converter notes**, any remarks on value handling
(several values, conflicts, formats, regex or list checks, fallbacks); they do not affect the route. Then answer the
checklist's review questions, each with yes / no / other plus one sentence:
- Is the mapping in the agreed format?
- Were all concepts mappable?
- Were all mappings accurate?
- Is the use case addressable?
Finish with the route: "accept", "minor changes → update protocol, re-enter mapping", or "major changes → back
to pre-mapping", with a one-paragraph justification.
