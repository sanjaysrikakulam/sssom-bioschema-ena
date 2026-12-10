# NOTES: BioSchemas BioSample 0.2-DRAFT → ENA ERC000053

## Where things are
| What | File |
|---|---|
| Curation table (the decisions) | `mapping/curation.main.tsv` (written by `tools/write_curation.py`, which only serialises the rows) |
| Built mapping set (SSSOM/TSV) | `mapping/bioschemas-biosample-0.2_to_ena-erc000053.sssom.tsv` (92 rows) |
| Set config | `mapping/set_config.main.yaml` |
| Validator run (0 errors, 3 expected warnings) | `protocol/validator_run.txt` |
| Coverage report, worked example | `mapping/coverage_report.md`, `mapping/worked_example.md` |
| Snapshot (self-contained, rebuild byte-identical) | `mapping/versions/0.1.0/` |
| Inventories | `inventory/source_properties.tsv` (60), `inventory/target_fields.tsv` (42) |
| Source manifest (sha256, URL, date, licence) | `sources/manifest.tsv` |
| Protocol | `protocol/use_case.md`, `prior_art.md`, `decisions.md`, `conventions.md`, `protocol.md` (generated) |
| Checklist answers / filled workbook | `protocol/checklist_answers.yaml`, `protocol/GBH2026-mapping-checklist-filled.xlsx` |
| Review record | `review/review_record.md`: provisional, 0 of 2 |

Summary: 46 positive rows (exactMatch 5, closeMatch 1, broadMatch 2, narrowMatch 38), 39 source properties with
no target, and 7 target fields left `external` (filled by the submitter). Each of the 10 mandatory fields has at least
one positive row. All of these rows are conditional except country, which needs a lookup. Inherited properties are
weighted ×0.75, so many `confidence` values fall below 0.50; the rubric says that is expected.

## Calls I made on the owner's behalf (please check)
1. **Licence of the mapping set:** I chose none. The set uses `https://w3id.org/sssom/license/unspecified` and Pre-mapping C9 is "no".
2. **One-off or maintained (Pre-mapping C6):** "to be determined later". Hosting, protocol sharing and feedback cells are `deferred`.
3. **Manual or automated (C20):** "other": the rows were drafted by an AI agent, and human review is still pending.
4. **Two readings of `locationOfOrigin`** ("the location from which the sample was *originally* collected"): I took the
   literal reading. It is the place this sample was collected, so it feeds the ordinary geographic fields (latitude/longitude,
   country, region and locality, elevation, Marine Event start/end). The `original_*` fields (zoo, botanic garden or
   culture-collection specimens) get earlier-event rows only when the record or the submitter shows an earlier
   collection. One value never feeds both.
5. **`developmentalStage` ("when the sample was created") → `lifestage` ("at the time of collection"):** I treated these as
   the same sampling event at level 2. If creation and collection differ, the submitter decides. Predicate: closeMatch, because free text or an age
   is converted to a 23-value list.
6. **Project key contracts** (`protocol/conventions.md`): `PropertyValue.propertyID = "tolid"` and `"GAL_sample_id"` on
   `identifier`/`alternateIdentifier`. Rows that use them are capped at 0.50. I wrote **no** contract for identifiers of
   related objects (`specimen_id`, `specimen_voucher`, `bio_material`, `proxy_voucher`, `proxy_biomaterial`). Those
   fields stay `external`, and each comment names its candidate.
7. **Published selectors I relied on:** the BioSamples/identifiers.org `biosample` namespace (→ `sample_same_as`,
   `sample_derived_from`), Cellosaurus (cellType → `culture_or_strain_id`) and UBERON (sampleType → `organism_part`).
8. **Generic roles asserted with submitter confirmation** (the owner chose "assert"). `maintainer`/`contributor` →
   sample coordinator (+affiliation); `contributor` → identified_by (+identifier_affiliation), barcoding_center and GAL.
   `isRelatedTo` → relationship, sample_symbiont_of and sample_derived_from. `isPartOf` → sample_derived_from. All are
   narrowMatch at 0.50–0.55.
9. **`dateCreated` → `collection_date`:** asserted as a fallback (narrowMatch, 0.50), used only when the submitter confirms that
   creation was the collection.
10. **`studyTitle` → `project_name`:** narrowMatch fallback (0.55), on the reading that the study coincides with the sequencing project only for some records.
11. **`collectionMethod` → `sample_collection_method`:** narrowMatch. The source also records "conditions", so the target is the narrower field.
12. **`anatomicalStructure`/`anatomicalSystem` → `organism_part`:** broadMatch, because the target also covers
    "substance arising from an organism". The precedence order is structure, then system, then sampleType.
13. **`additionalProperty`:** not mapped. It is a generic key/value carrier (transport only), and mapping it would make gaps look covered.
14. **`depth`, `symbiont`:** `external` (submitter). No source property carries them, and GeoCoordinates has no depth.
15. **Prior art:** recorded as "unknown". The run was offline and no existing crosswalk was supplied.
16. **IDs:** I minted `ERC000053:<field name>` under `https://www.ebi.ac.uk/ena/browser/api/xml/ERC000053#`. The
    `mapping_set_id` (w3id) is provisional and not registered.
17. **Source licences in the manifest:** I recorded a licence only where the file itself states one. The BioSchemas page is
    CC BY-SA 4.0 (from its footer), and the ENA XSDs are Apache-2.0. Everything else stays `TODO` (the schema.org pages
    link to terms.html, which was not pinned).
18. **Snapshot 0.1.0** was regenerated once before release to add `protocol/conventions.md` and `decisions.md`, because the rows cite them.
    Nothing had been shared before that.
19. Workbook person cells (name, institution, ORCID, role) are `TODO`. Review, hosting and maintenance cells are `deferred`,
    each with a note. Nothing was invented.

## Open items for people
- Participant name, institution, ORCID and role (Top sheet, and `creator_label` in the set config).
- Two independent human reviewers. Until both have reviewed, the set stays `semapv:UnspecifiedMatching`, so don't run `--promote`.
- Licence, hosting and maintenance decisions. Source licences still marked `TODO` in `sources/manifest.tsv`.
- A prior-art search with network access.
- sssom-py was not run. The owner said not to install it.

## Unclear or missing in the skill
- **Pre-mapping C7/C9/C11 dropdowns vs `deferred`:** the skill says to use `"deferred"` + note, and `--check-only`
  accepts it, but `deferred` is not one of the workbook's dropdown values. Excel may flag those cells as invalid.
- **Top sheet with no named human:** the skill does not say whether person cells should be `TODO` (as for
  `creator_label`) or `deferred`. I used `TODO` for the Premapping/Mapping columns and `deferred` for the later phases.
- **Where to keep the "validator run" output:** no location is suggested. I saved it to `protocol/validator_run.txt`.
- **Snapshot extras:** the skill's snapshot command doesn't mention `protocol/conventions.md`, which rows cite when
  key contracts are used, so it is easy to leave out (see call 18).
- **Weighting × inherited-heavy types:** BioSample inherits 53 of its 60 properties, so ×0.75 pushes most rows' `confidence`
  below 0.50 even when the evidence is good. The rubric says this is expected, but it isn't obvious how consumers should
  read a `confidence` below the 0.50 assertion floor.
- **Same source property feeding an ordinary field and its earlier-event variant** (`dateCollected` → collection_date and
  original_collection_date; `locationOfOrigin` → both location families): the rubric allows it with a routing rule,
  but the builder and validator can't check that the rule is stated. That is left to the reviewers.
- **Inherited BioChemEntity properties** have no declared JSON-LD in the pinned files (only `pending.schema.org` links on
  the page), and the `Grant` definition (range of `funding`) is not pinned. Neither affected a positive row.
- **Mapping C8 "time taken":** there is no guidance for AI runs. I recorded "one agent session, compute time not measured".
- **Sea names:** `geographic location (country and/or sea)` can't get a sea name from any source component. The skill
  has no pattern for a field whose value list is only partly reachable, so I noted it in the row comment.
