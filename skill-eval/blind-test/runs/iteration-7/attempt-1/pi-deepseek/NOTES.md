# Notes: how this crosswalk was built, the calls made, and what the skill left open

## 1. What is here

| Path | What |
|---|---|
| `inventory/source_properties.all.tsv`, `inventory/source_properties.tsv` | BioSchemas BioSample 0.2-DRAFT inventory, 60 properties (7 own + 53 inherited: BioChemEntity 5, Sample 0.3-DRAFT 37, schema.org Thing 11). The `.all` file is the extractor output; the in-scope file is identical because the owner's scope is the whole type. |
| `inventory/target_fields.tsv` | ERC000053 inventory, 42 fields in 15 field groups (10 mandatory, 3 recommended, 29 optional). |
| `sources/manifest.tsv` | sha256 manifest of all 24 supplied sources (`manifest.py check` passes). |
| `mapping/curation.main.tsv` | the curation table, 88 rows: 21 positive, 45 source no-match, 22 target external. |
| `mapping/set_config.main.yaml` | set config (paths, curie map, header metadata, `inherited_weight: 0.75`). |
| `mapping/bioschemas-biosample_to_ena-erc000053.sssom.tsv` | the built SSSOM 1.0 set (88 rows). |
| `mapping/validation.txt` | build + validator run, exit codes, the sssom-py note, the rebuild check. |
| `mapping/coverage_report.md` | per-target status, mandatory/recommended table, unmapped sources. |
| `mapping/worked_example.md` | one record: each value's target field and row, and the fields that stay empty. |
| `mapping/versions/0.1.0/` | immutable snapshot: outputs, curation, both inventories, schema, configs rewritten, and the project documents rows cite. Rebuild from it is byte-identical. |
| `protocol/use_case.md`, `prior_art.md`, `conventions.md`, `owner_questions.md` | protocol documents. |
| `protocol/checklist_answers.yaml`, `protocol/protocol.md`, `protocol/GBH2026-mapping-checklist-filled.xlsx` | the GBH2026 checklist answers, the rendered protocol, and the filled workbook (read back after writing). |
| `review/review_record.md` | review record, provisional (0 of 2), with the AI self-check recorded as 0. |

**Counts.** Source 60 = 7 own + 53 inherited (HTML roster and JSON-LD agree; the extractor printed
`60 properties {'BioSample': 7, 'BioChemEntity': 5, 'Sample': 37, 'Thing': 11}`). Target 42 = 10 mandatory, 3
recommended, 29 optional, 15 field groups, checked against the checklist XML directly. Every source property and
every target field has a row; `validate_sssom.py` reports 0 errors (only the expected TODO/author/reviewer
warnings).

**Environment.** The default `python3` (miniforge) has no PyYAML, so every script ran with `/usr/bin/python3 -I`
(PyYAML 6.0.1), as the skill's pre-flight says. Nothing was downloaded. sssom-py was not installed (owner's
answer) and was not run; `validate_sssom.py` against the pinned SSSOM 1.0 schema is the only validator.

## 2. Calls made on the owner's behalf

The owner answered the pre-mapping questions in `BRIEF.md`; those are recorded as the owner's. Everything below is
a curator's call. Each has a full entry — what was decided, why, the sources, where to look, a question with
options and a recommendation — in **`protocol/owner_questions.md`**. Short list:

1. **D1 Licence**: no licence chosen, so `https://w3id.org/sssom/license/unspecified`, Pre-mapping C9 `no`.
2. **D2 Typed identifiers (convention C1)**: `alternateIdentifier` with a `ToLID` label/namespace → `tolid`
   (0.55); `identifier` with a `specimen_id`/`specimen` label → `specimen_id` (0.50). Other identifier targets are
   not fed from these carriers.
3. **D3 Agents (convention C2)**: `collector` → `collected_by` (0.85) and `collecting_institution` (0.60, via
   `Organization.name` or `Person.affiliation.name`); `submitter` → `sample_coordinator` and
   `sample_coordinator_affiliation` only on a coordinator-role confirmation (0.50 each). `contactPoint`,
   `maintainer`, `contributor` not used.
4. **D4** `anatomicalStructure` → `organism part` is `skos:broadMatch` (0.78), not exact: the target also admits
   "substance arising from an organism".
5. **D5** `anatomicalSystem` is a no-match, not an `organism part`.
6. **D6** `additionalProperty` is transport (a generic key/value carrier): no-match row, no key convention asserted.
7. **D7 (convention C3)** the `original_*` fields are `external`: they describe an earlier collection event, which
   BioSample does not mark; `locationOfOrigin`/`dateCollected` are this sample's own event.
8. **D8 (convention C5)** `isPartOf` → `sample_derived_from` (0.55), `sameAs` → `sample_same_as` (0.55),
   `isRelatedTo` and `hasPart` no-match.
9. **D9** `project` and `studyTitle` both feed `project name`, `alternative` with `project` first.
10. **D10** the four Marine Event start/end fields are `external`: one point may not feed a start or an end.
11. **D11** scores 0.50–0.85 per the rubric bands; `lookup` for the two list conversions (lifestage, INSDC
    country); `conditional` for every path that can fail; `direct` for plain copies.
12. **D12** prior art recorded as `unknown` (offline, nothing supplied).
13. **D13** people, ORCIDs, reviewers, hosting and maintenance: `TODO`/`deferred` with notes, never invented.

Two further calls with no dedicated question, both visible in the rows: the voucher and strain fields
(`specimen_voucher`, `bio_material`, `proxy_voucher`, `proxy_biomaterial`, `culture_or_strain_id`) and
`gal`/`gal_sample_id`/`depth`/`barcoding_center`/`identified_by`/`identifier_affiliation` are `external`, because
they identify linked objects or are recorded only by the submitter; and `relationship`, `sample_symbiont_of` and
`symbiont` are `external` because BioSample has no property that states the relation kind.

## 3. What was unclear or missing in the skill

1. **`PropertyValue` inside `alternateIdentifier`.** The skill says to follow each range through the nested type
   down to the values, and `PropertyValue.propertyID` is the type slot. It does not say whether a typed
   `PropertyValue` in `alternateIdentifier` counts as "the record's own identifier" (eligible for C1) or as a
   nested carrier of its own. I treated it as the type label of the same identifier and wrote the contract for it.
2. **`subject_type` placement.** The pitfall says "put the type on rows instead" of the header, but the set
   config's `subject_type` key lives at the top level (unlike every other header slot, which is under
   `metadata:`), and the template comment does not explain that. I used `subject_type: rdf property` at the top
   level: the builder then writes it on the 66 rows whose subject is a real property and leaves the 22
   `sssom:NoTermFound` subject rows empty.
3. **Coverage status for `alternative` pairs.** `coverage_report.py` rates a target by its best row, so
   `project name` shows **direct** even though its first-choice row (`project`, conditional) is the one a converter
   should try first and `studyTitle` (direct) is only the fallback. The rubric says "best candidate", so the tool is
   consistent with it, but a reader of the report cannot see that the primary path is conditional.
4. **Nothing checks that documents cited by rows are inside the snapshot.** `snapshot.py` copies whatever `--extra`
   names but does not check the rows' citations. I grepped the curation for `protocol/` and added every cited file;
   a check in `snapshot.py` would make that mechanical.
5. **`manifest.py add` path wording.** Process.md says "the file path is relative to the manifest's folder"; the
   CLI argument is relative to the manifest's *directory* (the manifest file's folder). I resolved it as the
   directory, which is what the code does.
6. **The skill's own `assets/ena_sample_core_fields.tsv`** is recommended for ENA sample-object fields, but it
   lives in the skill folder and would not be in the snapshot. The project pins the two ENA XSDs, so the
   `scientificName` no-match comment cites `sources/ena_SRA.sample.xsd` / `ena_SRA.common.xsd` instead.
7. **RDA FAIR minimum-metadata warnings are left in place deliberately** (no curator, no reviewer named), as the
   skill asks; `validate_sssom.py` prints them on every run, so a reader must know they are expected until a person
   signs. A quiet `--expect-warnings` mode would help CI.
8. **The strictness level has no machine-readable home.** It is in the set header comment (point 10) and in the
   Pre-mapping C18 note, as instructed, but not in a slot of its own, so `validate_sssom.py` cannot check it.
9. **No second set was built** for the ENA sample-object fields, per the owner's answer. The brief bounds the
   target to the ERC000053 field list, and the no-match comments for `scientificName` and `taxonomicRange` say
   where those values go; the two ENA XSDs are pinned in case a second set is wanted later.
10. **`protocol_version` vs `mapping_set_version`**: both are 0.1.0 and both must be bumped on a minor change;
    the skill says this but the checklist has a single "Document version" cell per phase, so the two numbers are
    repeated there.

## 4. Things a human should check before promotion

- Every row (the 88-row table), with `references/adversarial_review_prompt.md`.
- The five project conventions in `protocol/conventions.md`, and the six calls in `protocol/owner_questions.md`
  that depend on them (D2, D3, D5, D7, D8, D9).
- The 22 `external` target fields: that each value really has the stated outside origin.
- Two independent reviews, then `build_sssom.py --promote` in a new version with real ORCIDs and a review record
  naming both people. Until then the rows stay `semapv:UnspecifiedMatching` with empty `author_id`/`reviewer_id`.
