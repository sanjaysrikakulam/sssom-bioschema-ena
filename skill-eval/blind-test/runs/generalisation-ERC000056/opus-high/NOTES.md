# Run notes: BioSchemas BioSample 0.2-DRAFT → ENA ERC000056

Run date 2026-12-10. Done by an AI agent (Claude Code, model claude-opus-5-5) with the `sssom-crosswalk-mapping`
skill. Offline; nothing was downloaded or installed. Nobody could be asked questions.

## Outputs
| What | Where |
|---|---|
| Curation table (generated from `tools/make_curation.py`, where every decision is written as data) | `mapping/curation.main.tsv` |
| SSSOM mapping set 0.1.0 | `mapping/bioschemas-biosample-0.2_to_ena-erc000056.sssom.tsv` |
| Set config | `mapping/set_config.main.yaml` |
| Validator run: `validate_sssom.py` gives 0 errors and 3 expected warnings (TODO creator, author and reviewer missing) | see below |
| Coverage report / worked example | `mapping/coverage_report.md`, `mapping/worked_example.md` |
| Snapshot (rebuilds byte-identically, checked with `cmp`) | `mapping/versions/0.1.0/` |
| Inventories (60 source properties: 7 own + 53 inherited; 273 target fields, 2 mandatory) | `inventory/` |
| Source manifest (sha256; `manifest.py check` OK) | `sources/manifest.tsv` |
| Protocol: use case, prior art, decisions, conventions C1–C6, decisions to confirm | `protocol/*.md` |
| Checklist answers / filled workbook / protocol table | `protocol/checklist_answers.yaml`, `protocol/GBH2026-mapping-checklist-filled.xlsx`, `protocol/protocol.md` |
| Review record: provisional (0 of 2) | `review/review_record.md` |

Validator command and result:
```
python3 -I .claude/skills/sssom-crosswalk-mapping/scripts/validate_sssom.py \
  mapping/bioschemas-biosample-0.2_to_ena-erc000056.sssom.tsv --config mapping/set_config.main.yaml
→ 309 rows; conformance errors 0; total errors 0; warnings 3
```
sssom-py was not run: the owner said not to install it, and it is not installed.

## Result in brief
- 309 rows: 51 positive, 30 source properties with no match, 228 target fields with no source (41 `external`, 187 `gap`).
- Positive rows per predicate: exactMatch 7, narrowMatch 41, broadMatch 1, relatedMatch 2, closeMatch 0.
  Dispositions: direct 5, conditional 39, lookup 7.
- Mandatory fields: **collection date**, direct (`dateCollected`, exactMatch; `dateCreated` as a confirmed fallback).
  **geographic location (country and/or sea)**, conditional (country component of `locationOfOrigin`, ISO code →
  INSDC name; sea names come from the submitter).
- 45 of 273 fields have a source path. Most of the checklist (food production, farm, environment measurements,
  treatments) has no BioSample property. `additionalProperty` could carry these values but is free key/value
  transport (owner question Q3).
- Open TODO placeholders: participant name, institution and ORCID (Top sheet, Mapping C6, `creator_label`). Licence
  for 20 of the 23 pinned sources (`TODO: check the licence` in the manifest).
- Review: provisional (0 of 2). Rows are `semapv:UnspecifiedMatching` with empty `author_id`/`reviewer_id`.

## Calls I made on the owner's behalf
Each one is explained with options and a recommendation in `protocol/owner_questions.md` (Q numbers below).
1. **Licence**: none chosen; header `https://w3id.org/sssom/license/unspecified`, Pre-mapping C9 "no" (Q1).
2. **mapping_set_id**: provisional, unregistered `https://w3id.org/gbh2026/mappings/…` (Q11).
3. **Target identifiers**: minted `ERC000056:<FIELD NAME>` under `https://www.ebi.ac.uk/ena/browser/api/xml/ERC000056#`;
   object_source `enachecklist:ERC000056` (Q11). Source ids keep the namespaces the JSON-LD files declare. That is
   https for BioSample's own properties, http for Sample 0.3-DRAFT, and schema.org for undeclared BioChemEntity and
   Thing properties.
4. **external vs gap**: `external` only for 37 sequencing/library/assembly/analysis fields and 4 lab-result fields;
   every other unsourced field is `gap` (Q7).
5. **Two readings → literal reading**: `experimentalPurpose` → study design (broadMatch), not purpose of sampling
   (Q2). `area sampled size` is read by its description, which is the same text as amount or size of sample collected
   (exactMatch, 0.70) (Q4).
6. **`host taxid`**: relatedMatch through an NCBI Taxonomy lookup, not narrowMatch (Q5).
7. **Conventions written by me** (the owner chose "assert"): C1 materialSampleID key contract, C2 bio_material
   linked-item contract, C3 submitter confirmations, C4 ontology-class routing, C5 precedence/pooling, C6 joint
   coordinates (`protocol/conventions.md`; Q8–Q10). Rows that rest on C1/C2 are scored 0.50–0.55 (cap 0.60).
8. **Which weak conditional rows to assert.** Under "assert" I included the eligible referent and role selectors:
   host and food-source rows, food-chain locations, citation roles, the sequencing organisation, processing kinds,
   pooling, and the culture isolation date. All are scored 0.50–0.55, i.e. 0.375–0.41 after the × 0.75 weighting for
   inherited properties. I left out `anatomicalSystem` → part of plant or animal (a system is coarser than a part) and
   environmental medium from `anatomicalStructure` (Q10).
9. **Not asserted**: derived values (season, storage duration, sampling time point) (Q6). Sea names (Q12). Text-only
   locations are not parsed.
10. **Scores**: every `base_confidence` is my judgement against the rubric bands. A person must check them.
11. **Checklist cells**: Pre-mapping C6 "to be determined later". C7, C8 and C11 `deferred`. C13 "other" (BioSample
    is a draft type). C15 "yes". C20 "other" (AI-drafted, human review not yet done). Maintenance C2 "no mechanism
    yet", C4/C5 "no". Every Review and Hosting cell `deferred` with a note. Mapping C8 (time taken): "not measured".
12. **Source licences in the manifest**: only the ones stated in the files themselves (3 files: BioSchemas page CC BY-SA 4.0,
    ENA XSDs Apache-2.0). The rest stay `TODO`.
13. **Prior art**: recorded as `unknown`, because the run was offline and no crosswalk was supplied.
14. **Worked example**: an invented retail chicken-meat record. Its ontology ids are placeholders (`XXXXXXX`), not
    real term ids.

## Things in the skill that were unclear or missing
1. **external vs gap boundary.** The rubric says `external` when "you can name where the value comes from (e.g. the
   submitter)". But its `gap` example (a calibration certificate number) is also something a submitter could type.
   With "the submitter" counted as an origin, almost every ENA field would be `external`. I used "a named system or
   workflow", but the skill should say which reading is intended.
2. **No stopping rule for referent-coincidence selectors under "assert".** "A target whose only candidate is
   conditional gets that row" plus "a referent that coincides only for some records" lets almost any location or
   organism property feed food-chain, host or role fields if the submitter confirms. There is no guidance on when a
   coincidence is too remote to assert, so the number of weak 0.50 rows depends on the curator.
3. **Test order when a role selector meets a lookup** (`scientificName` → `host taxid`). Test 3 (the host role is the
   qualifier) comes before test 6 (a different value reached through a lookup), but relatedMatch describes the pair
   better. The rubric does not cover this case.
4. **Identical target definitions.** ERC000056 has two fields with word-for-word the same description but different
   labels (`amount or size of sample collected`, `area sampled size`). The "two readings" rule is written for source
   definitions; the skill says nothing about duplicated target definitions.
5. **No helper for nested schema.org types.** The skill requires following nested types, but no script reads the
   pinned schema.org type pages. I wrote `tools/schemaorg_props.py`, a small text parser, to list their properties,
   ranges and descriptions.
6. **Generating the curation table.** The skill assumes the curation TSV is filled by hand. With 309 rows I wrote the
   decisions as data in `tools/make_curation.py`. The skill does not say whether that is acceptable or where such a
   script belongs. I kept it in `tools/` and snapshotted it with the set.
7. **Minted ids with a leading underscore.** `extract_ena_checklist.py` mints `ERC000056:_16s_recovered` for field
   names that start with a digit. That is valid, but neither the skill nor `inventory_format.md` mentions it.
8. **Manifest licences offline.** "The licence stays TODO until checked" gives no offline way to check, so 20
   licences remain TODO. The skill could say what to record when only a terms-of-use link is present (schema.org
   pages link `/docs/terms.html`).
9. **Checklist cells that expect URIs** (Top sheet row 7, Pre-mapping C3, Mapping C9) can only take local paths
   before anything is published. The skill does not say whether to write a path or `deferred`. I wrote local paths.
10. **Mapping C8 "time taken"** has no guidance for agent runs (compute time is not available to the agent).
11. **Permission friction (environment, not the skill).** In this sandbox, copying `assets/prefixes.template.yaml`
    with `cp` triggered a permission prompt that reported a write to the asset. I wrote `mapping/prefixes.yaml` with
    the same three lines instead.
