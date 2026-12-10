# NOTES

Set: BioSchemas BioSample 0.2-DRAFT → ENA ERC000053, version 0.1.0, **provisional (0 of 2 reviews)**. All rows are AI-drafted
(`semapv:UnspecifiedMatching`, empty `author_id`/`reviewer_id`); `creator_label` is a TODO; no names, ORCIDs or review outcomes were invented.

## Result
- Inventories: 60 source properties (7 own, 5 BioChemEntity, 37 Sample, 11 Thing; counts re-checked against the page's four "Properties from" sections), 42 target fields (10 mandatory, 3 recommended, 29 optional).
- 90 rows: 26 positive (exactMatch 4, closeMatch 1, broadMatch 2, narrowMatch 18, relatedMatch 1), 43 source no-match, 21 target external/gap (14 external, 7 gap).
- `validate_sssom.py`: 0 errors, 3 expected warnings (TODO creator label; no author; no reviewer). sssom-py not installed (owner said no), so `sssom validate` was not run.
- All 10 mandatory fields have a positive (conditional) row. Strongest: sex, collection_date, collected_by, habitat (exactMatch); lifestage (closeMatch). organism_part (broad), collecting_institution, region_and_locality, country, project_name (narrow/selector rows, 0.60–0.70) need submitter checks.
- Snapshot `mapping/versions/0.1.0/` rebuilt in a temp dir from its own config: byte-identical (`cmp`). Source manifest check OK (licences still `TODO`).
- Files: `mapping/curation.main.tsv`, `mapping/set_config.main.yaml`, `mapping/biosample-0.2-draft_to_ena-erc000053.sssom.tsv`, `mapping/coverage_report.md`, `mapping/worked_example.md`, `protocol/*` (incl. `checklist_answers.yaml`, filled workbook `GBH2026-mapping-checklist-filled.xlsx`, `protocol.md`, `conventions.md`), `review/review_record.md`, `inventory/*`.

## Calls I made on the owner's behalf (please check)
1. Defaults where nobody could be asked: licence unspecified (Pre-mapping C9 `no`); reviewers none (pending); converter notes none; mapping_set_id is an unregistered placeholder under example.org; `bsbiosample` / `enachecklist` prefixes and the `ERC000053:` namespace (checklist URL + `#`) are minted by me.
2. "Originally collected" in `locationOfOrigin` read literally (the sample's own collection place) → ordinary `geographic_location_*` fields. The reading "earlier collection of a specimen in a zoo/garden" would go to `original_*`; those four fields stay `external` (no source evidence of an earlier event).
3. `anatomicalStructure`/`anatomicalSystem` → `organism_part` as **broadMatch** (target also covers "substance arising from an organism"); system is the lower-scored fallback.
4. `collectionMethod` → `sample_collection_method` as **narrowMatch** (source also covers "conditions" of acquisition). Could be argued as exactMatch at level 2.
5. `project` → `project_name` narrowMatch (selector: submitter confirms it is the sequencing project) rather than exactMatch; `studyTitle` → `project_name` relatedMatch at 0.50 as fallback. Weakest evidence in the set.
6. Selector rows asserted per the owner's choice: `collector` (Person.affiliation) → `collecting_institution`; `sameAs` → `sample_same_as` (INSDC-record URLs only); `isRelatedTo`/`hasPart`/`isPartOf` (Sample values) → `relationship`; four start/end rows from a GeoShape `line` that the submitter confirms is the event path (0.50); `identifier`/`alternateIdentifier` → `tolid` via a project-written key contract (`propertyID = "ToLID"`, in `protocol/conventions.md`, 0.50). Not asserted anywhere else: other identifier targets (specimen_id, vouchers, bio_material, gal_sample_id) stay `gap`/`external` because no kind/issuer contract exists; `additionalProperty` is left unmapped as a generic carrier.
7. Weighting: 0.75 applied only to inherited properties; the 7 own BioSample properties are unweighted. Weighted confidence can fall below 0.50 (expected).
8. Source properties belonging to the ENA sample object (name, description, scientificName, taxonomicRange) are no-match with a pointer to that object; no second set (owner's choice).
9. `external` vs `gap`: `external` where the submitter or lab clearly holds the value; `gap` where the origin is unresolved (identifier/voucher fields, host/parent sample references).
10. Prior art recorded as **unknown** (offline). INSDC country list and the voucher code lists are not pinned, so those value checks are named but not evidenced.
11. Checklist workbook: phases not yet done (Review, Hosting, Maintenance) are `deferred` with notes; Pre-mapping C20 is `other` (AI-drafted, no human in the loop yet); Hosting C6, Maintenance C4/C5 are `no` (nothing exists); Maintenance C2 `no mechanism yet`. Participant names/ORCIDs/institutions are `deferred`.

## Unclear or missing in the skill
- The skill never says which predicate a no-match row carries; the builder demands `skos:exactMatch` there, which reads oddly in the output (the sentinel `sssom:NoTermFound` is what carries the meaning).
- Builder floor: `base_confidence` must be ≥ 0.50, while the rubric says to mention sub-0.50 candidates only in no-match comments. Fine, but the two statements live in different files.
- `object_source` must be a CURIE but no rule says how to mint one for a checklist without a namespace; I minted prefixes. `process.md` and SKILL.md give the `ERC...:` namespace only as an example in a comment.
- A source cannot have both a positive and a no-match row, so partial coverage (e.g. `identifier` positive for tolid but generic for the others) cannot be shown; the other targets' external rows carry that information instead.
- Rubric: "writing a whole object as its name is exactMatch (test 2)" and "referent differs only for some records → selector" pull in different directions for `project` → `project_name`; I followed the referent check.
- Top-sheet and per-phase cells are mostly people/date fields; the skill gives no guidance on whether an AI agent may be entered as participant. I left names `deferred` and wrote "AI agent" only as a role.
- The inventory flags `range_conflict` for several properties (e.g. scientificName: JSON-LD Text|DefinedTerm, page adds TaxonName); the builder adds this to row comments only where relevant, I did not resolve them.
- `manifest.py add` leaves licences `TODO`; I did not check licences offline.
- `.agents/skills` is a symlink to `.claude/skills`; I used the latter.
