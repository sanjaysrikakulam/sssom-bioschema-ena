# Run notes: BioSchemas BioSample 0.2-DRAFT → ENA ERC000053

This file records every call I made on the owner's behalf, the owner's written answers, the results, and what was
unclear or missing in the skill. The decision-to-confirm questions (background, example, lettered options,
recommendation) are in `protocol/owner_questions.md`; nobody could answer them, so they remain the curator's
calls. Nothing was downloaded; the run used only the files in `sources/`.

## 1. Results

- **Source inventory**: 60 properties — 7 BioSample own, 5 BioChemEntity, 37 Sample, 11 Thing. The full
  roster is `inventory/source_properties.tsv`; `inventory/source_properties.all.tsv` is identical because the
  owner asked for the full source scope (own + inherited).
- **Target inventory**: 42 ERC000053 fields — 10 mandatory, 3 recommended, 29 optional.
- **Mapping set**: `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv`, 89 rows:
  - 27 positive rows: `skos:exactMatch` 7, `skos:narrowMatch` 16, `skos:closeMatch` 2, `skos:broadMatch` 2.
  - 45 source no-match rows (`disposition: no-match`) and 17 target `external` no-match rows; no `gap` rows.
  - Positive dispositions: `direct` 3, `conditional` 23, `lookup` 1.
- **Validation**: `validate_sssom.py --config` exits 0: 0 conformance errors, 0 project errors, 3 expected
  warnings (TODO creator; missing author and reviewer). sssom-py was not installed (owner: no), so the reference
  validator was not run.
- **Coverage**: `mapping/coverage_report.md`. All ten mandatory target fields have a candidate: `organism part`
  (broad/conditional), `lifestage` (close/conditional), `project name` (exact/direct), `collected_by`
  (exact/conditional), `collection date` (exact/direct), `geographic location (region and locality)`
  (narrow/conditional), `habitat` (exact/conditional), `sex` (exact/conditional), `geographic location (country
  and/or sea)` (close/lookup), `collecting institution` (narrow/conditional). The recommended
  `specimen_voucher` is external; the recommended latitude/longitude are conditional.
- **Worked example**: `mapping/worked_example.md` (one illustrative record, every value routed or explicitly
  left empty).
- **Checklist**: `protocol/checklist_answers.yaml` passes `fill_checklist.py --check-only`;
  `protocol/GBH2026-mapping-checklist-filled.xlsx` and `protocol/protocol.md` are generated from it.
- **Review**: `review/review_record.md` — provisional (0 of 2), no promotion, empty author/reviewer ids,
  `semapv:UnspecifiedMatching`.
- **Snapshot**: `mapping/versions/0.1.0/`; rebuilt from its own config and byte-compared (see section 6).

## 2. The owner's written answers (not my calls)

Source scope own + all inherited; strictness level 2; conditional rows **assert**; target scope ERC000053 field
list only, no second set for ENA sample-object fields; inherited properties × 0.75; no reviewers named; converter
notes not wanted; do not install sssom-py. These are recorded as the owner's in `protocol/use_case.md` and the
protocol/answers. The brief also says nobody will answer questions, work only in this folder, download nothing,
and never invent names/ORCIDs/review outcomes.

## 3. Calls I made on the owner's behalf

1. **Licence**: no licence was chosen, so the set uses `https://w3id.org/sssom/license/unspecified` and
   Pre-mapping C9 is "no" with a note. Manifest licences stay `TODO: check the licence` because the run was
   offline and I did not check them.
2. **Set id and publication**: `mapping_set_id` is a provisional, unregistered
   `https://w3id.org/gbh2026/mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053`; no hosting/publishing
   happened. Checklist Hosting/Maintenance are `deferred`.
3. **Target CURIEs**: ERC000053 has no per-field IRIs, so I minted `ERC000053:<field_name>` under the checklist
   XML URL plus `#` and added an `ena-checklist:` prefix for `object_source`. Recorded in the set comment (3).
4. **Target values**: `lifestage` (23 values), `symbiont` (Y/N), country/sea (294) and GAL (55) are
   `TEXT_CHOICE_FIELD` lists. I read the values from `sources/ENA_ERC000053.xml` directly (the extractor gives
   only `n_values`). This decided the `closeMatch`/`lookup`/`external` calls.
5. **Strictness applied**: level 2 throughout. `exactMatch` rows with a value-type difference carry a
   "Level 2 exactMatch" note; free-text-to-list conversions are `closeMatch`; components are `narrowMatch`.
6. **Anatomical part**: `anatomicalStructure` and `anatomicalSystem` are both `broadMatch` to `organism_part`,
   because the target also covers "substance arising from an organism" (a kind the source does not list), so
   the target is wider. Structure has precedence over system. This was a close call; see owner question Q6.
7. **Typed identifiers**: under "assert" I wrote two project key contracts in `protocol/conventions.md`:
   `identifier` PropertyValue `propertyID = specimen_id` → `specimen_id`, and `propertyID = tolid` (or an
   `id.tol.sanger.ac.uk` URL) → `tolid`. Both are `narrowMatch`, conditional, base 0.50. Unlabelled identifiers
   are never routed by shape.
8. **Declined further key contracts**: `GAL_sample_id`, `specimen_voucher`, `bio_material`, `proxy_voucher`,
   `proxy_biomaterial` and `culture_or_strain_id` stay `external`. The source has no voucher/collection type
   label and their target formats are INSDC-specific; inventing five more propertyID conventions would supply
   all the meaning. This is the sharpest ambiguity in the "assert" rule; see section 5.
9. **Start/end**: the four latitude/longitude start/end fields are joint conditional `narrowMatch` rows from
   `locationOfOrigin.geo.line` (a `GeoShape` line), only after the submitter confirms the point order is the
   sampling-event order. A single point, an area or several paths feed none. Base 0.50.
10. **Original / earlier event**: `original_collection_date` and `original_geographic_location*` stay
    `external`. The target defines them as an earlier zoo/botanic-garden/culture-collection event; BioSample has
    one collection date and one origin location, which already feed the ordinary fields. One value cannot feed
    both.
11. **Generic relation**: `relationship` stays `external` because its value is the relationship kind, which the
    source link does not carry (submitter input, not a transfer). `isRelatedTo` instead feeds `sample_same_as`
    and `sample_symbiont_of` with a linked Sample + submitter confirmation + INSDC accession
    (`narrowMatch`, conditional, 0.50); `isPartOf` feeds `sample_derived_from` (0.55). These are linked-item
    identifiers, never the record's own identifier.
12. **Roles**: `maintainer` feeds `sample coordinator` and its affiliation (conditional, 0.50, submitter confirms
    the role); `collector` feeds `collected_by` (exact) and `collecting institution` (narrow, 0.65, from the
    collector's affiliation or the collector Organization itself). One agent per role.
13. **Project name**: `studyTitle` (exact, direct) has precedence over `project.name` (exact, conditional) for
    `project name`. The precedence is stated in both rows.
14. **Country**: `closeMatch` + `lookup` to the INSDC list (not `exactMatch`), because the source may be a name,
    an ISO code or a Country object.
15. **Depth**: `external`. `GeoCoordinates.elevation` is height above sea level, not depth below the local
    surface, so it is not a candidate.
16. **Transport**: `additionalProperty` is a no-match row even though it is a key/value carrier; a written key
    convention would be transport, not a mapping. This follows the skill's pitfall.
17. **Review**: no reviewers were named, so the review record is pending (0 of 2), the Review sheet is
    `deferred`, and no promotion was attempted. An AI check counts as 0.
18. **Mapping metadata**: date `2026-12-10` (the run date); tool `pi coding agent` (bifrost provider, model
    `deepseek-v4.1-flash-at-hzdr`) from the environment; `creator_label` is a TODO and no ORCID was invented.
19. **Python**: the default `python3` has no PyYAML, so every script ran with `/usr/bin/python3 -I`, which does.
    No packages were installed.
20. **No converter notes / test records**: the owner did not want them, so neither `mapping/test_records.tsv` nor
    a converter-notes file exists. Value-handling rules (multi-values, conflicts, formats) are deliberately not
    in the mapping rows.
21. **Source identity notes**: the builder records page/JSON-LD/ markup disagreements in row comments (e.g. the
    `bioschemastypesdraftshttp:` vs `https://` declared IRIs, and the `scientificName` range conflict). I did
    not "fix" them.
22. **No subset**: the owner's source scope is all properties, so `inventory/source_properties.tsv` is the full
    roster; no in-scope trimming was needed.
23. **Target scope**: no second set for ENA sample-object fields. Source properties that belong there
    (`scientificName`, `taxonomicRange`) are no-match rows whose comments say where the values go.
24. **No prior art**: offline, nothing supplied, so `protocol/prior_art.md` records the status as unknown, not
    "none".

## 4. What is still open

- `creator_label` is a TODO; there is no human curator or ORCID.
- `author_id`, `reviewer_id` are empty; no review has happened (0 of 2).
- `license` is the unspecified placeholder; Pre-mapping C9 is "no".
- Manifest licences are TODO; no licence was checked offline.
- Hosting/maintenance are undecided; all their checklist cells are `deferred`.
- The eight questions in `protocol/owner_questions.md` are unanswered.

## 5. Unclear or missing in the skill

1. **"Assert" and typed identifiers.** The skill says: "Under 'assert', a convention that is not written yet is
   not a reason for `external` when the carrier's definition fixes the kind: write it." Read literally, this
   requires a key contract for *every* typed identifier target (`specimen_voucher`, `bio_material`,
   `GAL_sample_id`, …), because `identifier` fixes the kind. But the same section says a key contract must state
   kind, issuer and referent and that a project-written convention caps the score at 0.60. Writing five
   arbitrary contracts would make the mapping look complete while resting entirely on invented labels. I
   limited the contracts to two plausible ones and kept the rest external, naming the candidates. The skill
   could say explicitly that a curator may decline to write a contract when the source offers no basis for the
   label, and that such a target stays external.
2. **Generic relation whose target value is the relation kind.** The skill covers a generic link feeding a
   *field for a specific relation* (e.g. "exhibited alongside") and a linked item's *identifier*, but not a
   target field whose value is the kind of relation itself (ERC000053 `relationship`). I read "a value the
   submitter types in separately is submitter input, not a transfer" and kept it external. An explicit example
   would help.
3. **`organism_part` "or substance".** The subsumption rule is clear once noticed, but the "same concept" test
   for a target that adds a kind in a parenthetical ("part of organism's anatomy or substance") is easy to
   miss. A short note under "Decided by the declared scope" would help: a parenthetical kind the source does
   not have makes the target broader, even when the head noun matches.
4. **Ordered path through a nested geometry.** The skill's ordered-path example uses a `track` property; here the
   path is only reachable as `locationOfOrigin → Place.geo → GeoShape.line`. The "follow every type the range
   allows" instruction does cover it, but a sentence naming `GeoShape.line` as the schema.org ordered path would
   make the check concrete.
5. **Target inventory value lists.** `extract_ena_checklist.py` reports `n_values` but not the values; the
   skill says to read the values in the target definition, so this is consistent, but a `--values` output or a
   `values` column would make the closeMatch/lookup decisions reproducible without hand-parsing the XML.
6. **Inherited property declarations.** The supplied JSON-LD only contains BioSample and Sample declarations, so
   for the BioChemEntity and Thing properties `ranges_jsonld` is empty and the page's ranges are the only
   evidence. The inventory contract allows this (`ranges_html`), but the skill's "the declared range is the
   machine-readable one (JSON-LD)" could be read as requiring JSON-LD for every row. I treated the empty
   JSON-LD as "not declared in the supplied machine-readable files" and used the page, recording it in the
   inventory.
7. **Checklist C8 / Top sheet document version.** The workbook's expected values say URI for "hosting location"
   and "document version", but a version is not a URI. I wrote `0.1.0` and a local path. This is a workbook
   quirk, not a skill bug, but worth noting.
8. **No sssom-py.** The owner said no; the skill's pre-mapping question default is to go on with
   `validate_sssom.py` only, which is what I did. The reference validator was not available, so the "0 errors"
   result is from the project validator, not sssom-py.
9. **`mapping_set_id` registration.** The skill notes it should be registered at w3id; offline, I could only
   mark it provisional in the set comment. The checklist Hosting answers reflect that nothing is published.
10. **No `compare_sets.py` run.** No review produced a minor route, so there is only one version; the version
    comparison tools were not needed. The snapshot is still rebuild-checked.

## 6. Reproduce / verify

From this folder:

```sh
S=.claude/skills/sssom-crosswalk-mapping/scripts
/usr/bin/python3 -I $S/manifest.py check sources/manifest.tsv
/usr/bin/python3 -I $S/build_sssom.py mapping/set_config.main.yaml
/usr/bin/python3 -I $S/validate_sssom.py mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv \
    --config mapping/set_config.main.yaml
/usr/bin/python3 -I $S/coverage_report.py --config mapping/set_config.main.yaml \
    --example mapping/worked_example.md --out mapping/coverage_report.md
/usr/bin/python3 -I $S/fill_checklist.py --template GBH2026-mapping-checklist.xlsx \
    --answers protocol/checklist_answers.yaml \
    --cells .claude/skills/sssom-crosswalk-mapping/assets/checklist_cells.yaml --check-only
```

The snapshot `mapping/versions/0.1.0/` was rebuilt in a temporary directory from its own copied config with
`build_sssom.py`, and the resulting SSSOM file was `cmp`-identical to the snapshot's copy.
