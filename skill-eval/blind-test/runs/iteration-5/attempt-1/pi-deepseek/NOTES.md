# Notes: calls, self-checks and gaps

## What was produced

- `mapping/curation.main.tsv` → `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv`
  (89 rows: 30 positive — 7 `exactMatch`, 2 `closeMatch`, 21 `narrowMatch` — plus 46 source properties
  with no ERC000053 target and 13 target fields with no source).
- `mapping/curation.core.tsv` → `mapping/bioschemas-biosample-0.2-draft_to_ena-sample-core.sssom.tsv`
  (7 rows: 6 positive — 3 `exactMatch`, 1 `narrowMatch`, 2 `relatedMatch` — plus `COMMON_NAME` external).
- Both sets pass `validate_sssom.py --config` with **0 errors** (3 expected warnings each: TODO creator label,
  missing author, missing reviewer). Rebuilt from the `0.1.1` snapshot with `cmp` byte-identical.
- `mapping/coverage_report.md`, `mapping/worked_example.md`, `mapping/test_records.tsv` (66 test lines).
- `protocol/checklist_answers.yaml` passes `fill_checklist.py --check-only`;
  `protocol/GBH2026-mapping-checklist-filled.xlsx` and `protocol/protocol.md` generated from it; the workbook was
  read back and the dropdown validations are intact.
- Snapshots `mapping/versions/0.1.0/` (first build) and `mapping/versions/0.1.1/` (current); comparison reports in
  `mapping/comparison/0.1.0_vs_0.1.1/`.

## Calls I made on the owner's behalf

The owner's decisions in `BRIEF.md` were kept as theirs: all 60 source properties and all 42 ERC000053 fields in
scope; inherited properties weighted ×0.75; strictness level 2; conditional rows asserted; the ordered predicate
tests; generic roles/relations only with a confirmed role; locations/start-end rules; and the three explicit
exclusions. The following are my calls (also in `protocol/conventions.md` and `protocol/use_case.md`):

1. **Second set for the ENA sample-core fields.** The brief scopes the target to ERC000053, but the source has
   `scientificName`, `name`, `description` and identifier values that have no checklist field and are needed for an
   ENA submission. The skill asks for a separate set when the target field list is only part of a submission
   object. I built the 6-field ENA sample-core set (`TAXON_ID`, `SCIENTIFIC_NAME`, `COMMON_NAME`, `TITLE`,
   `DESCRIPTION`, `alias`) with its own config. Main-set no-match comments say where those values go. This is the
   biggest scope call; the owner should confirm it.
2. **Licence CC BY 4.0** for both sets (`https://creativecommons.org/licenses/by/4.0/`), because no licence was
   decided. The owner should confirm or change it.
3. **`mapping_set_id`** is a provisional `https://w3id.org/gbh2026/...` IRI; it is not registered. The owner or
   publisher must register it.
4. **Minted CURIEs**: `ERC000053:` and `ENASAMPLEXSD:` namespaces were minted from the checklist field `NAME` and
   the XSD paths, because neither has per-field IRIs. The two source namespaces are kept exactly as the JSON-LD
   declares them (`https` for BioSample own terms, `http` for the Sample file's terms).
5. **`require_subject_coverage: false` for the core set.** The core set is target-scoped; full source coverage is
   in the main set. Without this, the core set would need 60 no-match rows unrelated to its 6 target fields.
6. **`external` rather than `gap`** for all 13 unmapped target fields. Each has no source property that establishes
   the target; the submitter must supply the value. I used `gap` nowhere because the origin of each field was
   resolved as "outside the source", not "unresolved". The comments name a candidate where one exists
   (`isRelatedTo`, `gal`, `dateCollected`) and say why it is not asserted.
7. **Earlier-event location rows are asserted.** `locationOfOrigin` can fill `original_geographic_location*` only
   when the record documents zoo/botanic-garden/culture-collection provenance; otherwise it fills the ordinary
   fields. I added the routing to the ordinary rows in `0.1.1`. `original_collection_date` is external: the source
   date is the sample's collection date, not an earlier date, and `dateCollected` must not feed both events.
8. **Predicate calls** (all at level 2, documented in each comment):
   - `anatomicalStructure` → `organism_part` is `closeMatch`, not exact: the target excludes cells while
     `AnatomicalStructure` includes them, and the target includes substances that are not anatomical structures.
   - `developmentalStage` → `lifestage` is `closeMatch` (free text → fixed 12-value life-stage list; the other 11
     list values are missing-data markers).
   - `locationOfOrigin` → coordinates/region/country/elevation are `narrowMatch` (components of the nested
     `GeoCoordinates`/`Place`/`PostalAddress`); `country` is a component even though a list conversion is also
     needed, because component (test 3) comes before list overlap (test 5).
   - `identifier` → `specimen_id` and `tolid`, and `alternateIdentifier` → `gal_sample_id`, are `narrowMatch`
     because the value's kind is selected from a generic carrier; the project-written key contracts are recorded
     and capped (0.50–0.60).
   - `submitter` → coordinator/affiliation and `collector` → `collecting_institution` are `narrowMatch` with a
     confirmed role (owner decision 7), not `exactMatch`.
   - `project` → `project_name` and `studyTitle` → `project_name` are `exactMatch` (an object written as its name
     is a whole-value re-encoding); they are alternatives with `studyTitle` first.
   - `isRelatedTo` feeds `sample_symbiont_of`, `sample_same_as` and `sample_derived_from` only (confirmed relation
     kind); it does not feed `relationship` (the kind is submitter input) or the voucher/biomaterial fields (other
     objects).
9. **Pre-mapping C4 = "yes"** (existing similar mapping), with C5 explaining that the MIxS/GSC → ENA checklist
   lineage is not a BioSchemas crosswalk. A strict reading of "existing mappings for this use case" could say
   "no"; I chose the informative answer.
10. **Hosting/feedback** are recorded as not decided (deferred), with the use-case owner as the decider. The only
    "plan" answers are Pre-mapping C11 (`on github`) and Hosting C3 (`CC (cretative commons)`), which follow from
    the licence call and the intended repository; no repository exists yet.
11. **`mapping_provider`** is `https://w3id.org/gbh2026/`; the validator requires a URI, so the prose form was not
    usable.
12. **No `sssom-py`.** It is not installed and the brief forbids downloads, so validation used
    `validate_sssom.py` only (the skill's documented fallback). `sssom validate` has not been run.
13. **No independent review.** The brief says there is no reviewer for this run. `review/review_record.md` records
    **provisional (0 of 2)**; no reviewer name, ORCID or outcome was invented. The review prompt is ready at
    `review/mapping-review-01-prompt.md`.
14. **Mapping date** `2026-12-09` and **mapping_tool** name the agent and model
    (`pi` coding agent, `blablador/deepseek-v4.1-flash-at-hzdr`) rather than a person.

## Self-check findings fixed before the final snapshot

- The ordinary location rows (`geographic_location_latitude/longitude`, region/locality, country, elevation) did
  not state that a documented original-collection-site value is routed to `original_geographic_location*` only.
  I added that routing and the elevation exception, bumped both sets and the protocol to `0.1.1`, rebuilt and
  snapshotted. `0.1.0` is kept for comparison; no predicate or score changed.
- The anatomicalStructure `value_transformation` had a trailing empty `||` entry; removed.
- All exact/close rows were checked against the three questions (same referent, whole value, meaning preserved).
  The only reservations are documented in the comments: `collection_date` regex rejects some ISO time forms
  (submitter), `organism_part` excludes cells (submitter), `lifestage` is a fixed list (submitter).

## Things in the skill that were unclear or missing

- **Second-set coverage.** The skill says "every entity on both sides decided" and also "put a target outside the
  main target in a separate set". For that second set it does not say whether `require_subject_coverage` should be
  true. I set it false; a rule would help.
- **`mapping_provider`.** The config template lists the header slots but not `mapping_provider`; the validator
  requires it to be a full URI (`uri_slot_not_uri` otherwise). The template comment should say so.
- **`external` vs `gap`.** The skill defines both but gives no decision rule. I used `external` for "the submitter
  supplies it from outside the source" and reserved `gap` for an unresolved origin; none remained. An explicit
  test would remove the ambiguity.
- **Test records across sets.** The template's `field` column does not say which mapping set a line belongs to; I
  used `SCIENTIFIC_NAME`/`TAXON_ID`/`TITLE`/`DESCRIPTION`/`alias` for the core set and ERC000053 field names for
  the main set. A `set` column or a documented convention would help.
- **Location at level 2.** The rubric says a component (test 3) comes before value-set overlap (test 5), but it
  does not discuss a component that also needs a list conversion (country). I applied test 3 (`narrowMatch`) and
  lowered the score (0.72); the rubric's "component 0.70–0.80 with a list conversion" band supports this.
- **Review route with no reviewer.** The skill says to record "provisional (0 of 2)" but the Review sheet's C9
  dropdown expects a route; I used `deferred` with a note, which `--check-only` accepts.
- **Checklist C4 "existing mappings".** "Similar" is not defined; see call 9.

## Open TODO placeholders

- `creator_label` is `TODO: participant name`; no ORCID/ROR was supplied. The validator warns about this.
- No `author_id`/`reviewer_id`; no review has happened. The validator warns; this is correct until a human signs.
- The workbook's participant name, institution and ID cells are `deferred`/`TODO` with notes (nothing invented).
- Licence and `mapping_set_id` need the owner's confirmation/registration.
