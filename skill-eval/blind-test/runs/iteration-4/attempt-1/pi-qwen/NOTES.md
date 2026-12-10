# NOTES.md — calls made on the owner's behalf, and skill gaps

Run: BioSchemas **BioSample 0.2-DRAFT** → ENA checklist **ERC000053**, 2026-12-09, non-interactive
(pi coding agent, model `vllm/Qwen/Qwen3.8-27B`, via the `sssom-crosswalk-mapping` skill).
The owner's decisions (scope, level 2, assert-conditional-rows, × 0.75 weighting, SKOS/source→target
direction, SSSOM output) are theirs and are recorded in `protocol/use_case.md` and the set header
comment — **not** listed below as my calls.

## 1. Calls I made for the owner (to be checked by them)

| # | Call | Where recorded |
|---|---|---|
| 1 | **Single set only.** The task bounds the target to the 42 ERC000053 fields, so the ENA *sample object* core fields (TAXON_ID, SCIENTIFIC_NAME, COMMON_NAME, TITLE, DESCRIPTION, alias — outside every checklist) are **not** mapped as a second set. Instead, the no-match rows of `scientificName` and `name` say those values go to the sample object's SCIENTIFIC_NAME/TITLE. | set comment (6); `mapping/curation.main.tsv` |
| 2 | **Licence: CC BY 4.0** for the mapping set (nothing else was specified). | set config `license`; checklist Pre-mapping C9/C10 (note flags it as pending owner confirmation) |
| 3 | **`mapping_set_id` is provisional and unregistered** (`https://w3id.org/gbh2026/mappings/bioschemas-biosample-to-ena-erc000053`). | set config; set comment (7) |
| 4 | **Hosting: "Locally"** (hackathon deliverable); all Hosting/Maintenance cells `deferred` with a "use-case owner decides" note. | `protocol/checklist_answers.yaml` |
| 5 | **Prior art: "unknown"** — offline run, no existing BioSample→ERC000053 crosswalk found in the provided sources (none is linked from the type page or the checklist XML). | `protocol/prior_art.md`; checklist Pre-mapping C4/C5 |
| 6 | **Nature: "to be determined later"** (one-off vs maintained is the owner's post-hackathon decision). | checklist Pre-mapping C6 (+ note) |
| 7 | **How the mapping was made: "specific tool"** (not "human-in-the-loop" or "manual": no human took part in the run; the owner's decisions arrived in BRIEF.md in advance). | checklist Pre-mapping C20 (+ note) |
| 8 | **Target identifiers minted by this project**: `ERC000053:<field NAME>` under the prefix `https://www.ebi.ac.uk/ena/browser/view/ERC000053#`. The checklist has no per-field IRIs. | set comment (3); `inventory/target_fields.tsv` |
| 9 | **Versions**: `mapping_set_version 0.1.0`, `protocol_version 1.0`. | set config; `protocol/checklist_answers.yaml` |
| 10 | **Participant identity left as `TODO: participant name` / `TODO: ORCID`** — the brief forbids inventing names or ORCIDs; the validator's TODO/FAIR warnings are expected and kept visible. | set config `creator_label`; checklist Top sheet/Mapping rows |
| 11 | **Review: pending, provisional (0 of 2)** — no independent reviewer in this run; no review outcome invented; the route (checklist Review C9) is left `deferred` for the reviewers. | `review/review_record.md`; checklist Review sheet |
| 12 | **Curation: the weakest positive row, `cellType → symbiont` (relatedMatch, base 0.50), was asserted at all.** The field splits host (N) / symbiont (Y); `cellType`'s "lineage or … classification" only reaches it under the stated condition (the value itself must be exactly that classification). This is the set's lowest score and is flagged first in the review record. If the owner wants no asserted selectors on organism-characteristic fields, this row and the K2/K3 selector rows are the ones to drop to `external`. | `mapping/curation.main.tsv`; `review/review_record.md` |
| 13 | **Curation: `environmentalSystem → habitat` is `exactMatch` (base 0.8).** A habitat category is the same concept as "description of the location of the sample material"; the field's "please use EnvO where possible" is a format hint, not a value-kind change at level 2. | row comment |
| 14 | **Curation: `locationOfOrigin → geographic_location_country_andor_sea` is `exactMatch` (base 0.8, conditional).** The INSDC list check is a confirmation on a same-concept value (Definitions-first rule), not a selector; a value naming no country/sea yields no value. The alternative I considered and *rejected*: `environmentalSystem → country/sea` via a vocabulary lookup — rejected because a habitat type is a different concept from the country of origin, and the country value would come from external data, not from the source's value. | row comments; `review/review_record.md` |
| 15 | **Curation: `sameAs → sample_same_as` is `exactMatch` (base 0.85, conditional)** — only sameAs URLs that are ENA/INSDC accessions are routed (a check on the referent, not a kind selector); other sameAs targets feed nothing. | row comment |
| 16 | **Curation: component rows** — `locationOfOrigin → latitude/longitude` (relatedMatch, base 0.80; extraction paths), `project → project_name` (relatedMatch, base 0.8; the name component of the structured project). | row comments |
| 17 | **Curation: no invented roles.** `identified_by`, `sample_coordinator*`, `collecting institution` stay `external`: no BioSample property records those roles or an institution-as-component, and no project convention was written to derive them. The marine start/end fields stay `external` with `locationOfOrigin` named as a *candidate* (the event-bound selection is not established by any source definition, so nothing is asserted). | no-match rows |
| 18 | **Curation: `additionalProperty` is transport-only (K4)** — no key convention was written, so it feeds no field; the candidate is named in the no-match rows. | `protocol/conventions.md` K4 |
| 19 | **Curation: precedence** for the two targets with two candidate rows — `geographic_location_region_and_locality` and `habitat` are fed by `locationOfOrigin` (higher) and `environmentalSystem` (lower, applies only when the higher row yields no verified value). | row comments (`combination: alternative`) |
| 20 | **No second validator.** sssom-py (the reference validator) is not installed and the run is offline with nobody to ask, so per the skill I went on with `validate_sssom.py` alone and say so here. | here; set `mapping_tool` |

## 2. Things in the skill that were unclear or missing

1. **Interpreter check.** `python3 -I -c "import yaml"` failed for the default interpreter (the
   miniforge `delegate` env); the skill's remedy ("look for another local interpreter") worked —
   `/usr/bin/python3` has PyYAML 6.0.1 — and all scripts were run with it. Minor: the skill could
   say which failure modes (user-site PyYAML) to check first.
2. **Scope question vs the brief.** The skill says to ask whether the ENA sample-object fields get a
   *second set*, and only to build one unasked "if the task does not bound the target to the field
   list alone." The brief bounds the target to "all ERC000053 fields" but does not explicitly say
   "do not build a second set." I read "Scope: … and all ERC000053 fields" as the bound (call 1
   above) — worth an owner confirmation.
3. **Curation template cell-count discipline.** `curation.template.tsv` shows 8 columns, but the
   no-match rows (empty base/combination) are easy to mis-tab; the builder's "9 cells" error names
   the line but not which side is empty. A tiny structural hint ("no-match rows: 6th and 7th columns
   stay empty") in the template would help. (I hit this twice, including one self-inflicted column
   shift while fixing it.)
4. **`lookup` disposition vs predicate vocabulary.** The rubric defines `lookup` as a *disposition*
   ("the main path needs an external service"), and it is easy to reach for `skos:lookup` as a
   predicate. The validator's `predicate_not_allowed` error caught it, but the rubric could state
   explicitly "there is no `skos:lookup` predicate."
5. **Checklist C20 dropdown.** "specific tool" vs "human-in-the-loop" for an AI-drafted set with
   owner decisions given in advance is not settled by the skill; I chose "specific tool" (call 7).
6. **Top-sheet dates are free text** (the example cell even shows an Excel serial), so the expected
   "YYYY-MM-DD" is not enforced; I wrote ISO dates as text.
7. **The skill's "ask the user" points** (strictness, conditional rows, sssom-py, target scope) all
   have non-interactive fallbacks, but the *order* of those fallbacks (record in protocol *before*
   the first row) is only implicit; I followed it (conventions.md and use_case.md precede
   curation.main.tsv).

## 3. Known open items (visible in the file, not hidden)

- `creator_label: TODO: participant name` (+ creator_id/ORCID) — validator warning, expected.
- No `author_id`/`reviewer_id` — FAIR T-Rec 2.1 warnings, expected until a human curates/reviews.
- Review: **provisional (0 of 2)**; route undecided; `--promote` still refused.
- Manifest licences for the BioSchemas files and the ENA checklist remain `TODO: check the licence`
  (offline run; the XSDs are Apache-2.0 per the enasequence/webin-xml repository, noted in the
  manifest).
- `mapping_set_id` unregistered; licence pending owner confirmation (call 2).

## 4. How to re-run everything

```bash
cd <this folder>
PY=/usr/bin/python3; S=.agents/skills/sssom-crosswalk-mapping/scripts
$PY -I $S/build_sssom.py mapping/set_config.main.yaml
$PY -I $S/validate_sssom.py mapping/bioschemas-biosample-0.2-DRAFT_to_ena-erc000053.sssom.tsv --config mapping/set_config.main.yaml
$PY -I $S/coverage_report.py --config mapping/set_config.main.yaml --example mapping/worked_example.md --out mapping/coverage_report.md
$PY -I $S/fill_checklist.py --template GBH2026-mapping-checklist.xlsx --answers protocol/checklist_answers.yaml --cells $S/../assets/checklist_cells.yaml --xlsx-out protocol/GBH2026-mapping-checklist-filled.xlsx --md-out protocol/protocol.md
$PY -I $S/manifest.py check sources/manifest.tsv
# snapshot rebuild check (must be byte-identical):
cp -r mapping/versions/0.1.0 /tmp/snapcheck && cd /tmp/snapcheck
$PY -I <skill>/scripts/build_sssom.py set_config.main.yaml
cmp bioschemas-biosample-0.2-DRAFT_to_ena-erc000053.sssom.tsv <this folder>/mapping/versions/0.1.0/bioschemas-biosample-0.2-DRAFT_to_ena-erc000053.sssom.tsv
```
