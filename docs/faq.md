# FAQ

Short answers, each with the file that holds the full answer. The mapping is a draft (set 1.7.2, protocol 1.8.1); see the
[README](../README.md#status) for its status.

## Why are most rows conditional?

Most properties feed an ENA field only under a condition that selects that field: which event a date or place
describes (ordinary or `original_*` field), whether an identifier has the agreed `propertyID` label, whether a role
or relation is confirmed. The row's `disposition` is then `conditional`, and the condition is written in its
`value_transformation`. The markup often does not carry those facts, so the submitter has to confirm them. Checks
on the values themselves (formats, several values) are in [converter-notes.md](converter-notes.md). Sources: [glossary.md](glossary.md) (`disposition`),
[coverage_report.md](../mapping/coverage_report.md) (status of every field),
[conventions.md, P10](../protocol/conventions.md#p10-conditional-rows-from-protocol-15-narrowed-in-151-and-152-after-reviews-06-07).

## Where are the rules for converting values?

In [converter-notes.md](converter-notes.md) (not reviewed). They moved there from the rows in set 1.7.0
([learnings.md](learnings.md) L31).

## Why `narrowMatch` and not `exactMatch`?

The predicate is the first of an ordered list of tests that applies (protocol P9, the strictness level). Same
concept → `exactMatch`. When the ENA field adds meaning the property lacks (an earlier event, a start or end, a
specific role) or takes only a part or kind of the value (a latitude from a place, a typed identifier), the field is
the narrower concept → `narrowMatch`. Sources:
[conventions.md, P9](../protocol/conventions.md#p9-strictness-level-from-protocol-14), [learnings.md](learnings.md)
L23 (ordered tests) and L19 (typed identifiers).

## Can I use the skill for MIxS, Darwin Core or another target?

It is meant for any pair of field lists: write the target's fields as a TSV in the skill's inventory format and the
builder, validator and report work on it. So far it has been used only for BioSchemas → ENA. This project maps to ERC000053. One blind run per agent also
mapped to ERC000011 and to ERC000056, a MIxS checklist with 273 fields. Those runs are unscored: no reference
exists ([GENERALISATION.md](../skill-eval/blind-test/GENERALISATION.md)). Other targets are untested. This project's ENA conventions are examples, and a new
target needs its own. Sources: [new-mapping.md](new-mapping.md#3-new-kinds-of-sources-and-targets),
[approach.md, "Limitations"](approach.md#limitations).

## Is this mapping reviewed or official?

Not yet. One independent AI reviewer (Codex) has reviewed it; the human review is pending, so the review decision
is **provisional (1 of 2)**. The rows stay `semapv:UnspecifiedMatching` with no author or reviewer until a person
has checked every row. It is not hosted or published, and its `mapping_set_id` is an unregistered placeholder.
Sources: [review/review_record.md](../review/review_record.md), [README, "Status"](../README.md#status).

## Why is `confidence` lower for some rows?

Properties inherited from parent types (Sample, BioChemEntity, Thing) get `confidence = base_confidence × 0.75`, a
project decision. The builder computes it; nobody types it. Example: studyID has `base_confidence` 0.6 and
`confidence` 0.45. The 0.5 floor applies to `base_confidence`, before the weighting. Sources:
[glossary.md](glossary.md#1-mapping-rows-mappingsssomtsv) (`confidence`, `base_confidence`), [learnings.md](learnings.md) L7.

## Why does a row say `skos:exactMatch` with `sssom:NoTermFound`?

`sssom:NoTermFound` means "nothing matches on the other side". Such no-match rows use `exactMatch` by convention,
and every unmapped property or field gets one, with a reason. Sources: [glossary.md, "Terms"](glossary.md#5-terms),
[learnings.md](learnings.md) L3.

## Can I edit the `.sssom.tsv` files directly?

No. Decisions live in `mapping/curation.*.tsv`; the `.sssom.tsv` files are built from them by `build_sssom.py`.
To change a row, raise the version, edit the curation table, rebuild, validate and snapshot. Sources:
[new-mapping.md, section 4](new-mapping.md#4-reproduce-or-update-this-project), [AGENTS.md](../AGENTS.md).

## How do I check the repository is consistent?

Run `bash reproduce.sh` from the repository root. It works in a temporary folder, changes nothing, and must end
with `All checks passed.` It needs Python 3.10+ with PyYAML and no network. Source: [checks.md](checks.md).
