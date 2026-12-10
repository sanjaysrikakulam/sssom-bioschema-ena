# NOTES — designer's calls and open questions

This run is non-interactive (BRIEF.md: "nobody will answer questions"). Every decision the skill
would have asked the owner for is made here, clearly marked as **my call**, for the owner to check.
The owner's own decisions (BRIEF.md 1–9) are kept and are never re-made.

## Calls made on the owner's behalf

1. **Second set for the ENA sample-object core fields.** The brief scopes the target to
   "all ERC000053 fields" but does not say the target is bounded to the checklist. The skill says:
   if the scope is not bounded, build the core set (TAXON_ID, SCIENTIFIC_NAME, COMMON_NAME, TITLE,
   DESCRIPTION, `alias` — `assets/ena_sample_core_fields.tsv`, from the pinned webin-xml XSDs) and
   record the call. → Built `biosample-0.2-draft_to_ena-sample-core.sssom.tsv` (v0.2.0, 62 rows:
   4 positive, 56 no-match, 2 external). If the owner bounded the scope to the checklist, this set
   can be dropped; the main set's no-match comments already say where those values live.

2. **Licence.** Not stated in the brief. → CC BY 4.0 for the mapping sets, protocol and notes
   (recorded in both set configs' `license` and in checklist Pre-mapping C9/C10). The BioSchemas
   type page itself is CC BY-SA; ENA checklist content is used as metadata only. Change at review
   if the owner prefers otherwise.

3. **`mapping_set_id`.** No minting authority is available offline. → Placeholder DOIs
   `https://w3id.org/doi/10.5281/zenodo.000000` (main) / `...000001` (core), explicitly flagged
   PROVISIONAL and not registered in each set's `comment` (point 7) and in the workbook.

4. **Creator/author.** No human has checked every row, so `creator_label` is a TODO placeholder
   and `author_id`/`reviewer_id` are empty; the validator's TODO and RDA FAIR warnings are
   expected and left visible (provenance rules). No names or ORCIDs invented.

5. **Justification.** `semapv:UnspecifiedMatching` (AI-drafted rows; the set comment names the
   intended SSSOM 1.1 values `semapv:LLMBasedMatching`/`AgentBasedMatching`). `--promote` was not
   run (needs a human curator ORCID + review record naming two people — neither exists).

6. **Conditional rows: the owner chose "assert" (BRIEF 5).** I wrote the selector conventions the
   rows rely on in `protocol/conventions.md` (C1 typed identifiers from `Thing.identifier`; C2
   relation kinds for `isRelatedTo`/`hasPart`/`isPartOf`; C3 ordered line for start/end; C4 agent
   routing; C5 earlier collection event; C6 country/sea from `locationOfOrigin`). Rows whose
   evidence is a project-written convention carry `base_confidence ≤ 0.60` (the C1 typed-id rows
   are 0.50: the convention is the only selector).

7. **Strictness level 2** (owner's, BRIEF 3) is recorded in the protocol, in Pre-mapping C19 and
   in both set header comments (point 12).

8. **Reviewer/hosts of the workbook Top sheet.** No human participants exist for this run; the
   agent is named as participant without an ORCID, and Review/Hosting/Maintenance dates, names and
   ORCIDs are `deferred` with notes naming the use-case owner as the decider.

9. **Workbook "nature/hosting" cells.** Delivered locally (`C6: to be determined later`,
   `C7: Locally`, `C8: not applicable (local hackathon deliverable)`), with notes.

10. **`object_source` values.** `ERC000053:checklist` (main) and `ENASAMPLEXSD:SAMPLE` (core): the
    SSSOM slot needs a CURIE; the prefixes are documented in the `curie_map` of each set (the
    checklist has no version, so `object_source_version` carries the retrieval date + manifest hash
    pointer, per the provenance rules).

11. **Predicates and scores I decided from the rubric** (the owner fixed the *method*, not the
    rows). Notable calls an independent reviewer should look at first:
    - `anatomicalStructure → organism_part` **broadMatch** (the target also admits *substances* an
      `AnatomicalStructure` is not; the "excludes cells" clause filters values, per rubric test 4).
    - `environmentalSystem → habitat` **broadMatch** (the target admits any location description,
      not only ecosystem categories).
    - `sampleProcess → sample_collection_method` **narrowMatch** (the collection method is a kind
      of the source's methods; acquisition-relevant content only).
    - `studyTitle → project_name` **narrowMatch** (the study IS the project; the target takes the
      name only).
    - `dateCollected → collection_date` **exactMatch** with the earlier-event routing written into
      `value_transformation` (convention C5).
    - `locationOfOrigin` → the four `geographic_location_*` fields **exactMatch** (component of the
      origin, representation-level re-encoding at level 2), and → `latitude_start`/`longitude_start`/
      `latitude_end`/`longitude_end` **narrowMatch 0.55, joint** (only a confirmed ordered line,
      owner decision 8).
    - `contributor → collected_by` **narrowMatch 0.55** (generic agent property, confirmed
      collector role; "0.55 when only some of a broader property's values qualify").
    - `identifier → tolid/specimen_id/gal_sample_id` **narrowMatch 0.50** (convention C1, the only
      selector).
    - `sampleType → organism_part` **narrowMatch 0.55** (kind selection from a deliberately broad
      property).

## Things in the skill that were unclear or missing (for the skill's maintainers)

1. **`object_source` for a target with no IRI.** The template says "must be a CURIE, not a URL",
   but the example (`datacite: https://schema.datacite.org/...#`) is a URL-shaped namespace. The
   skill does not say how to mint the prefix when the target (an ENA checklist, an XSD) has no
   per-term IRIs. I minted `ERC000053` and `ENASAMPLEXSD` under documented namespaces (the
   provenance rules only require documenting the minting). A one-line example in the skill would
   help.
2. **Which cells of the GBH2026 Top sheet are "per phase".** `assets/checklist_cells.yaml` lists
   B–F × rows 2–8 as the answer cells, and the question column A gives Date / Participant name /
   Institution / Participant id / Participant role / Document location / Document version. The
   mapping to phases is inferable (B=Premapping, C=Mapping, D=Review, E=Hosting, F=Maintenance) but
   not stated; I followed it.
3. **`fill_checklist.py --dump` prints `Top sheet!B1 Premapping` etc.** — the phase headers are
   row 1 of the Top sheet, which made the column→phase mapping obvious; documented here for the
   next run.
4. **The Review C9 dropdown quirk** (Excel splits the minor-route list at the comma) is documented
   in `references/checklist_questions.md` and worked as written.
5. **No network check for sssom-py.** `setup_sssom_py.sh` would download; the brief forbids
   downloads, so `validate_sssom.py` (schema-driven, SSSOM 1.0.0) was the validator of record. The
   skill's note that sssom-py fills a missing `mapping_set_id`/`license` before validating (so only
   `validate_sssom.py` catches those) means the two validators are not interchangeable — worth
   stating on the skill's front page, not just in process.md.
6. **`coverage_report.py` "joint" rating.** Joint rows count at their weakest disposition; for the
   four Marine-Event fields (all `conditional` + `joint`) the status is `conditional`, which is
   correct, but the report does not surface that all four must be filled together — the row
   `value_transformation` says it. A "joint partners" column in the report would help submitters.
7. **Inventory `category` for source groups.** The extractor uses the type page's "Properties from
   X" groups; the weighting only needs `inherited`, so the exact group name is cosmetic. No issue,
   just noting the coupling.

## What still needs a human

- Two independent reviewers (the decision is **provisional (0 of 2)** — see
  `review/review_record.md`; the brief provides no reviewer for this run, and a self-check counts
  as 0 of 2).
- A human curator with an ORCID to check every row, then `build_sssom.py --promote`.
- A real `mapping_set_id` (replace the placeholder DOIs) and a hosting location at publishing time.
- The TODO `creator_label` in both set headers.
