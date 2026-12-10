# Run notes — BioSchemas BioSample 0.2-DRAFT → ENA ERC000053

Run date 2026-12-10, offline, one session. Everything here is either the owner's answer (from `BRIEF.md`), a fact
about the pinned sources, or **a call I made because nobody could be asked**. The calls are listed with a question
for the owner to confirm.

## What was produced

| File | What |
|---|---|
| `inventory/source_properties.all.tsv` | full extracted source inventory (60 properties) |
| `inventory/source_properties.tsv` | the in-scope source inventory (same 60; the owner's scope is every own + inherited property) |
| `inventory/target_fields.tsv` | ERC000053 field inventory (42 fields) |
| `mapping/curation.main.tsv` | 86 curation rows (30 positive, 43 source no-match, 13 target external) |
| `mapping/set_config.main.yaml` | set config (metadata, extension slots, weighting 0.75) |
| `mapping/BioSample_v0.2-DRAFT_to_ERC000053.sssom.tsv` | built SSSOM/TSV, 86 rows, version 0.1.0 |
| `mapping/coverage_report.md` | per-field coverage report |
| `mapping/worked_example.md` | one record and where each value lands |
| `mapping/versions/0.1.0/` | immutable snapshot (outputs + all inputs + this run's protocol docs) |
| `protocol/use_case.md`, `prior_art.md`, `conventions.md`, `checklist_answers.yaml`, `protocol.md` | protocol |
| `protocol/GBH2026-mapping-checklist-filled.xlsx` | filled GBH2026 workbook (read back clean) |
| `review/review_record.md` | review record, pending (provisional, 0 of 2) |
| `sources/manifest.tsv` | sha256 manifest of all 23 pinned source files |

Validator: `validate_sssom.py --config` exits 0 with **0 errors** and 3 expected warnings (`TODO` creator label,
missing author, missing reviewer). The snapshot rebuilds from its own config and is byte-identical (`cmp`). The
workbook answers pass `fill_checklist.py --check-only` and the written workbook reads back cell-for-cell.
sssom-py is not installed and the owner said not to install it, so `validate_sssom.py` is the only validator run.

## Counts for the gates

- Source: **60 properties** — 7 own (`BioSample`), 53 inherited (37 `Sample`, 5 `BioChemEntity`, 11 `schema:Thing`).
  The extraction reproduces the type page's groups exactly.
- Target: **42 fields** — 10 mandatory, 3 recommended, 29 optional.
- Positive rows: 22 `skos:narrowMatch`, 7 `skos:exactMatch`, 1 `skos:closeMatch` (30). No `broadMatch` or
  `relatedMatch` was needed.
- Targets with a positive row: **29 of 42**; the 13 without are all optional and get `external` rows with the
  candidate and origin named.
- Mandatory fields: all 10 have a positive row. Recommended: all 3.
- Unmapped source properties: 43, each with a reason.

## Owner answers taken from the brief (not my calls)

- Source scope: own + all inherited properties.
- Strictness level: **2**. Conditional rows: **assert**. Weighting: inherited × **0.75**.
- Target scope: **ERC000053 only**; no second set for the ENA sample-object fields.
- Reviewers: none named. Converter notes: not wanted. sssom-py: do not install.
- Work offline, download nothing, never invent names/ORCIDs/review outcomes.

## Calls I made on the owner's behalf

### 1. Prior-art status = unknown
`BRIEF.md` gives no existing crosswalk and the run was offline. I recorded `unknown` (Pre-mapping C4) and wrote
`protocol/prior_art.md` listing the kinds of prior art that would matter, rather than claiming "none exists".
*Look at:* `protocol/prior_art.md`, Pre-mapping C4/C5.
**Question:** has anyone mapped BioSchemas `BioSample` to an ENA checklist?
 a) yes — pin it and compare row by row before publishing (recommended: do this)
 b) no — leave C4 = unknown until a search is possible
 c) don't know / don't care for the hackathon — keep the note as is

### 2. Licence and set id (nobody named a decision-maker)
No licence was chosen, so the header uses the SSSOM placeholder
`https://w3id.org/sssom/license/unspecified`; `mapping_set_id` is a provisional, unregistered
`https://w3id.org/gbh2026/…` IRI. Both are stated in the set comment (7) and Pre-mapping C9 = `"no"`.
*Look at:* set config `license`/`mapping_set_id`; Pre-mapping C9/C10.
**Question:** which licence and where should the set live?
 a) CC BY 4.0 — `https://creativecommons.org/licenses/by/4.0/` (recommended for a hackathon deliverable)
 b) CC0 — `https://creativecommons.org/publicdomain/zero/1.0/`
 c) another licence you name
 d) leave the placeholder

### 3. Identifier key contract (project convention C1)
`identifier`/`alternateIdentifier` are generic identifier carriers. Under "assert" I wrote a contract
(`propertyID` → target, with kind, issuer and referent) for the record's **own** specimen/sample identifiers:
`specimen_id`, `specimen_voucher`, `gal_sample_id`; and used the published ToLID namespace for `tolid`. Base
0.60/0.55 (a project-written convention caps at 0.60).
*Look at:* `protocol/conventions.md` C1; the four `… → ERC000053:specimen_id/specimen_voucher/gal_sample_id/tolid`
rows.
**Question:** should the record's own identifiers feed these ENA fields at all?
 a) yes, with the written key contract (recommended; it is what "assert" asks for)
 b) only `specimen_id`; the others stay `external`
 c) none — record-own identifiers never feed ENA identifier fields
 d) a different key name/issuer than C1 says

### 4. `sample_coordinator` ← `maintainer` (and not `submitter`)
No source property names the sample coordinator. Under "Generic roles and relations" I used the generic
`maintainer` ("responsible for the Sample") with a per-record confirmation, base 0.55; `submitter` is the
alternative candidate but names who registers the sample, not who coordinates sampling.
*Look at:* `protocol/conventions.md` C3; the two `maintainer → sample_coordinator*` rows.
**Question:** is `maintainer` the right agent for the coordinator?
 a) maintainer + confirmation (recommended)
 b) submitter + confirmation
 c) neither — `sample_coordinator` stays `external` (the submitter types the name)

### 5. `identified_by`/`identifier_affiliation` ← `contributor`
Same pattern: no taxonomist property exists, so a generic `contributor` with a per-record confirmation, base 0.55.
*Look at:* `protocol/conventions.md` C3; the two `contributor → identified_by/identifier_affiliation` rows.
**Question:** a) contributor + confirmation (recommended); b) `external`; c) another property.

### 6. Earlier-event variant rows are asserted
ERC000053 has `original_collection_date` and three `original_geographic_location*` fields for specimens sourced
from a zoo/botanic garden/culture collection. Under "assert" I gave each a conditional `narrowMatch` row (base
0.60) from `dateCollected`/`locationOfOrigin`, with a stated routing rule so one value never feeds both the
ordinary and the earlier-event field (`protocol/conventions.md` C2).
*Look at:* C2 and the four `original_*` rows. The ordinary reading is the default because `locationOfOrigin`
("location from which the sample was originally collected") contrasts with `itemLocation` ("Current location of the
sample"), not with a later event; a literal reading of "originally" as the earlier wild collection is possible for
zoo-sourced specimens, which is exactly why C2 states the routing rule instead of leaving it to the converter.
**Question:** keep them asserted, or keep them `external` until the project has a zoo/botanic-garden use case?
 a) keep asserted with the routing rule (recommended — the owner chose "assert")
 b) `external` with the candidate named
 c) assert only the date, not the place

### 7. `collectionMethod` → `sample_collection_method` is `narrowMatch`, not `exactMatch`
The source records "conditions **and** methods of acquisition"; the target wants only the method. Test 3 (target
is a kind of the source value) therefore applies, base 0.70. A reviewer could read "conditions and methods" as
loose wording and call it `exactMatch`.
*Look at:* the `collectionMethod` row.
**Question:** a) keep `narrowMatch` (recommended, conservative); b) `exactMatch` base 0.85.

### 8. `sameAs` → `sample_same_as`, `isPartOf` → `sample_derived_from`, `isRelatedTo` → `sample_symbiont_of`
The target's relation fields take INSDC accessions; the source's links are generic or part-whole. I asserted
`narrowMatch` rows (0.55–0.60) with a submitter confirmation and named the linked item, never the record's own
identifier.
*Look at:* those three rows.
**Question:** keep them, or leave `sample_same_as`/`sample_symbiont_of` `external`?
 a) keep all three (recommended under "assert")
 b) keep `isPartOf` only; the other two `external`
 c) all three `external`

### 9. `additionalProperty` is transport (no positive row)
Its definition admits any key/value pair, so even with a key convention it supplies no field meaning (rubric,
"Transport"). The ToLID is therefore taken from `alternateIdentifier`, not from an `additionalProperty` key, and
the no-match comment records where ENA tags could be carried.
*Look at:* the `additionalProperty` no-match row.
**Question:** a) keep it a no-match/transport row (recommended); b) let a project convention route it (I advise
against: it would make every gap look covered).

### 10. The 13 target-only `external` rows
All optional ERC000053 fields without a source path: the four sampling-event start/end coordinates, `relationship`,
`symbiont`, `barcoding_center`, `gal`, `gal_sample_id`, `proxy_voucher`, `proxy_biomaterial`, `bio_material`,
`culture_or_strain_id`, `depth`. Each comment names where the value comes from and the candidate that would feed it.
*Look at:* the 13 `sssom:NoTermFound → ERC000053:…` rows and `mapping/coverage_report.md`.
**Question:** a) accept them as `external` (recommended); b) turn one into a positive row with a convention or
confirmation (say which).

### 11. Provenance and review
Rows are AI-drafted, so `mapping_justification` is `semapv:UnspecifiedMatching`, `author_id`/`reviewer_id` are
empty, and the review record is **provisional (0 of 2)**. Pre-mapping C20 is `automated` (no human has checked the
rows yet), and `creator_label`/Top sheet names/ORCIDs are `TODO`.
*Look at:* `review/review_record.md`, set comment (2), Mapping C6, Top sheet row 3–5.
**Question:** who curates and who reviews? (Two independent people are required before `--promote`.) No ORCID was
invented; add yours when known.

### 12. Hosting and maintenance are `deferred`
Nothing is published, so every Hosting/Maintenance answer is `deferred` with a note saying the project owner
decides (or the honest current state: no mechanism, no commitment). No uploader, no upload date, no licence,
no feedback loop.
*Look at:* Hosting/Maintenance sheets and `protocol/protocol.md`.

### 13. Smaller calls
- **`disposition` = `conditional` for conversions that can fail** (a DefinedTerm/URL written as a label, a list to
  meet, event routing). `direct` is used for none of the positive rows because every one can fail on some record;
  `lookup` only for the ISO-3166 → INSDC country list step.
- **`geographic_location_country_andor_sea` = `lookup`** because the main path resolves an ISO code to the INSDC
  country name through an external list.
- **`mapping_tool`** names the agent and harness but not a model version (none was available to read honestly).
- **The worked example record is synthetic** (a made-up honey-bee sample), not a source: it is an illustration and
  is labelled as such by its context, not a pinned input.
- **`protocol_version` = `0.1.0`**, the same as `mapping_set_version`; both must be bumped together before a
  rebuild that changes the set.
- **The SSSOM schema** was copied from the skill's `assets/sssom_schema_v1.0.0.yaml` into `sources/` and manifested
  with the URL and date from `sources/SOURCES.tsv`, because the brief's `sources/` did not contain it although
  `SOURCES.tsv` listed it.
- **`sources/SOURCES.tsv` itself** is not in `sources/manifest.tsv` (it is the index, not a downloaded definition).

## Things in the skill that were unclear or missing

1. **Where `subject_type` belongs.** `assets/set_config.template.yaml` shows `subject_type: rdf property` at the
   top level of the config, while `build_sssom.py` puts it only on rows that have a real subject (so the
   `NoTermFound` sentinel stays untyped) and `validate_sssom.py` rejects the slot in both header and rows. The
   template is right, but the docs never say that a top-level config key (not `metadata`) is the safe place; a
   reader could put it under `metadata` and hit a propagation error. I put it at top level.
2. **The source inventory's two namespaces.** `extract_bioschemas_type.py` derives ids from the JSON-LD context,
   and `Sample` 0.3-DRAFT declares `http://discovery.biothings.io/…` while `BioSample` 0.2-DRAFT declares
   `https://…` — so the same type is split across `bioschemastypesdrafts:` and `bioschemastypesdraftshttp:`.
   The skill says to keep both and let the builder note it, which works, but the `curie_map` then needs two
   prefixes that look like a typo. Perhaps say so explicitly in `inventory_format.md`.
3. **No guidance for target fields that exist only in the *other* part of the submission object** when the owner
   bounds the scope (here: no TAXON_ID/SCIENTIFIC_NAME in ERC000053). The skill says the no-match comment should
   say where such values go, which I did, but it does not say whether those targets should appear at all — they
   are simply absent from the target inventory, so the coverage report cannot show them as out of scope.
4. **`coverage_report.py` counts `external` under "Optional fields" only**; a target that is mandatory but
   `external` (all mandatory here happen to be positive) would appear in the mandatory table but not in the
   optional summary. Not a bug, but the report's "Target status counts" line mixes positive and no-match
   dispositions without saying so.
5. **Deferred vs. not-applicable in the checklist.** `fill_checklist.py --check-only` accepts `deferred` in any
   dropdown cell with a note, so "not applicable" (licence, hosting) and "deferred" (nothing decided) are easy to
   conflate. `references/checklist_questions.md` gives the rule for people/dates but not for hosting/maintenance
   cells; I used `deferred` + a note wherever nothing has happened, and the honest "no mechanism yet" /
   "no committment" dropdown values where the question asks about the current state.
6. **Review route when no review has happened.** The skill says to mark the Review sheet's assessments and route
   `deferred`, but the route dropdown's minor-change item is split by Excel into two items; I followed
   `checklist_questions.md` and used `deferred` (no outcome), noting that a minor outcome re-enters mapping with
   bumped versions.
7. **`snapshot.py` does not rewrite `promote.review_record` to the snapshot's *copy*** of the review record; it
   points at the live file (`../../../review/review_record.md`). The docs describe this, so it is intentional, but
   it means a snapshot is not fully self-contained for a future `--promote` rebuild unless the record still
   exists at that path.

## How to re-run

```sh
S=.agents/skills/sssom-crosswalk-mapping/scripts
PY=/usr/bin/python3            # system python 3 with PyYAML; the default python3 lacks it
$PY -I $S/manifest.py check sources/manifest.tsv
$PY -I $S/build_sssom.py mapping/set_config.main.yaml
$PY -I $S/validate_sssom.py mapping/BioSample_v0.2-DRAFT_to_ERC000053.sssom.tsv --config mapping/set_config.main.yaml
$PY -I $S/coverage_report.py --config mapping/set_config.main.yaml --example mapping/worked_example.md --out mapping/coverage_report.md
$PY -I $S/fill_checklist.py --template GBH2026-mapping-checklist.xlsx --answers protocol/checklist_answers.yaml \
    --cells $S/../assets/checklist_cells.yaml --check-only
```

A rebuild of the existing snapshot (from `mapping/versions/0.1.0/`) produced a byte-identical SSSOM file.
`build_sssom.py … --promote` was **not** run: no person has checked the rows and the review record names no
reviewers, and the builder refuses without real ORCIDs and a review record that names both people.
