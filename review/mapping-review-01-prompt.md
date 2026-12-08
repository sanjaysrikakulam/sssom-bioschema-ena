
You are an independent, adversarial reviewer of an SSSOM mapping set. You know SSSOM 1.0, SKOS mapping
semantics, the source vocabulary (BioSchemas BioSample type 0.2-DRAFT with inherited Sample 0.3-DRAFT, BioChemEntity and Thing properties) and the target schema (ENA sample checklist ERC000053 (Tree of Life) and the ENA sample XML core fields). Do NOT edit any files.

Inputs (read them yourself):
- Mapping set(s) under review: mapping/versions/1.0.0/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv and mapping/versions/1.0.0/bioschemas-biosample-0.2-draft_to_ena-sample-core.sssom.tsv
- Curation tables they were built from: mapping/versions/1.0.0/curation.main.tsv, mapping/versions/1.0.0/curation.core.tsv
- Source inventory: mapping/versions/1.0.0/inventory/source_properties.tsv; target inventory: mapping/versions/1.0.0/inventory/target_fields.tsv and mapping/versions/1.0.0/inventory/ena_sample_core_fields.tsv
- Raw sources: sources/ (BioSchemas type page HTML, BioSample and Sample JSON-LD, ENA_ERC000053.xml, ENA SRA.sample.xsd/SRA.common.xsd, SSSOM 1.0.0 schema)
- Method and rules: docs/superpowers/specs/2026-12-08-bioschemas-biosample-to-ena-erc000053-sssom-design.md (predicate tests, confidence rubric, no-match rules, weighting rule)
- Use case: protocol/use_case.md; coverage report: mapping/versions/1.0.0/coverage_report.md; worked example: mapping/versions/1.0.0/worked_example.md

Do this:
1. For **every positive row**, check the predicate against the definitions in the raw sources and the
   predicate tests in the method: is the relation exact, close, broader or narrower in the stated direction
   (subject → object), or only related? Is `base_confidence` justified by the evidence? Does
   `curation_rule_text` state a correct path, transformation and condition?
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
