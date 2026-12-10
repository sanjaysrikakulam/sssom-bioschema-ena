# NOTES: calls made on the owner's behalf, and skill feedback

Run: 2026-12-10, offline, AI agent (Claude Sonnet 5.5) with skill `sssom-crosswalk-mapping`. Nobody could be asked.

## Owner's answers used as given
Scope own + all inherited properties (60); strictness level 2; conditional rows assert; ERC000053 field list only (no second set);
inherited × 0.75; no reviewers; no converter notes; sssom-py not installed.

## My calls (also in `protocol/owner_questions.md`, with options)
1. **Licence:** none chosen; `https://w3id.org/sssom/license/unspecified`; Pre-mapping C9 = "no".
2. **Set id / prefixes:** `mapping_set_id` = `https://w3id.org/gbh2026/mappings/...` is provisional and unregistered (invented IRI pattern, not a registered w3id). Target ids `ERC000053:<field>` are minted by me (the XML has no IRIs), namespace `https://www.ebi.ac.uk/ena/browser/api/xml/ERC000053#`. `object_source` = `enachecklists:ERC000053`, `subject_source` = `bioschemas:BioSample` (prefix namespaces chosen by me).
3. **Provenance:** all 90 rows `semapv:UnspecifiedMatching`, empty `author_id`/`reviewer_id`; review recorded as provisional (0 of 2); `creator_label` is a TODO. No `--promote`.
4. **Conventions C1–C5** (`protocol/conventions.md`): written by me so that "assert" rows have a selector. About 26 rows depend on them, base ≤ 0.60 (mostly 0.50).
5. **`isRelatedTo`** feeds seven fields via a relation-kind confirmation (C2), including four voucher/biomaterial fields (weak path; question 2 in owner_questions).
6. **"originally collected"** read literally: ordinary `geographic_location_*` by default; `original_*` rows conditional (C4).
7. **Start/end coordinates** from `locationOfOrigin → Place.geo → GeoShape.line`, conditional on a confirmed point order (C5), joint, 0.50.
8. **Level-2 exactMatch** (object → name) for collector, project, sex, environmentalSystem; collectionMethod Text→Text. `anatomicalStructure`/`anatomicalSystem` → broadMatch; `developmentalStage` → closeMatch (23-value list); `studyTitle` → relatedMatch.
9. **`additionalProperty` stays no-match** (transport); `depth`, `symbiont`, `gal`, `barcoding_center`, `culture_or_strain_id` are `external` (submitter supplies them); I judged none `gap`.
10. **Prior art unknown** (offline). Checklist Pre-mapping C4 = unknown.
11. **Nested types not pinned** (Grant, MedicalCondition, CreativeWork, ImageObject, Phenotype): no positive row depends on them.
12. **Hosting / maintenance / review** cells: `deferred` with notes; Top sheet people = `TODO` (nothing invented). Time taken: not recorded.
13. Weighted confidences: inherited rows are base × 0.75 by the builder (e.g. 0.41 for `sameAs`), below 0.50 as the rubric expects.

## Verification
Build OK (90 rows: 6 exact, 1 close, 2 broad, 32 narrow, 1 related, 43 unmapped source properties, 5 external targets).
`validate_sssom.py`: 0 errors, 3 expected warnings (TODO creator, no author, no reviewer). sssom-py not run (not installed, by owner's choice).
Snapshot `mapping/versions/0.1.0` rebuilt in a temp dir: byte-identical (`cmp`). Manifest check OK. Checklist `--check-only` OK and workbook written.

## Skill: unclear or missing
- The skill's example `cp` of a template out of `.claude/skills/...` was blocked by the sandbox here (treated as a write to the skill folder); I used the Write tool instead. Worth noting for sandboxed runs.
- Nothing says how many rows from one generic carrier (`isRelatedTo`) is too many; "assert" plus "a missing convention is never a reason for external" pushes towards seven rows from one link property. A cap or a per-carrier plausibility test would help.
- The set-level `object_source` must be a CURIE, but the template gives no example for a prefix whose namespace is a checklist document; I chose `enachecklists:`.
- "Level 2 exactMatch" note rule and the 0.90 ceiling are clear, but when the value types match (Text → Text) yet wording differs, the instruction on caveats vs. scores is only implicit; I used 0.80.
- `coverage_report.py` prints the whole `value_transformation` in the "note" column, which makes the table very wide.
- The Top sheet needs a note for every `deferred` cell (18 near-empty notes); a per-row default would be simpler.
- The curation template has no column for `combination` partners in a structured form; partner names live only in free text.
- `mapping_set_id` guidance: no rule on how to mint a provisional one; I used a w3id-style IRI and flagged it unregistered.

## Files
`inventory/`, `mapping/curation.main.tsv`, `mapping/set_config.main.yaml`, `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv`, `mapping/coverage_report.md`, `mapping/worked_example.md`, `mapping/versions/0.1.0/`, `protocol/` (use_case, prior_art, conventions, owner_questions, checklist_answers.yaml, protocol.md, GBH2026-mapping-checklist-filled.xlsx), `review/review_record.md`, `sources/manifest.tsv`.
