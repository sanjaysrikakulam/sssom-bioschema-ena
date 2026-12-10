# Notes: calls made on the owner's behalf, and what was unclear

This run was non-interactive and offline. Decisions given in `BRIEF.md` are the owner's and are kept; everything
else I decided is listed here as a designer's call for the owner to check.

## A. Owner decisions kept (not calls)

- Scope: all 60 BioSample 0.2-DRAFT properties (7 own + 5 BioChemEntity + 37 Sample + 11 Thing) and all 42
  ERC000053 fields.
- Confidence: inherited properties × 0.75, computed by the builder, never typed.
- Strictness level 2 (name, definition and value types).
- SKOS predicates, source → target, one row per pair, explicit `sssom:NoTermFound` rows, SSSOM/TSV.
- Conditional rows: **assert** eligible selectors as `relatedMatch` with the condition in
  `value_transformation`; a project-written selector convention caps `base_confidence` at 0.60.

## B. Calls I made for the owner

1. **No second mapping set for ENA sample-object fields.** `BRIEF.md` bounds the target to all ERC000053 fields,
   so `scientificName` and `taxonomicRange` (and `studyID`) get no-match rows that say ENA records
   `SCIENTIFIC_NAME`/`TAXON_ID` in the sample object and the study accession in a study object. The skill says
   to build a second set only when the target is not bounded to the field list; here it is bounded. If the owner
   wants a submission-ready crosswalk, a second set for the ENA sample object (using
   `assets/ena_sample_core_fields.tsv`) is the next step.
2. **Python interpreter.** `python3 -I` has no PyYAML in this image; `/usr/bin/python3 -I` has PyYAML 6.0.1, so
   every script ran with that interpreter.
3. **sssom-py reference validator not installed.** `.venv/bin/sssom` and `sssom` are absent, and the run is
   offline/no-downloads, so I did not run `setup_sssom_py.sh`. Validation used `scripts/validate_sssom.py`
   against the pinned SSSOM 1.0.0 schema (0 errors). The owner should install sssom-py and run
   `sssom validate` before publishing; it also catches defaults that `validate_sssom.py` deliberately does not.
4. **Licence of the mapping set.** The SSSOM header requires a licence and the owner supplied none. I used
   `https://creativecommons.org/licenses/by/4.0/` as a **provisional designer's call** and said so in the set
   comment (point 7). The checklist answers record "no licence decided" because the owner has not decided. The
   owner must confirm or replace it before publishing. Source-document licences are in `sources/manifest.tsv`;
   the BioSchemas page is CC BY-SA 4.0, the ENA XSDs Apache-2.0, and the JSON-LD/checklist/schema licences are
   left `TODO` because the files do not state them and there is no network.
5. **Hosting, repository and feedback.** Nothing is published. Checklist hosting/maintenance cells are
   `deferred` or record "no mechanism yet"/"no committment". No repository URL is invented.
6. **Set identifier.** `mapping_set_id` is a provisional w3id URL
   (`https://w3id.org/gbh2026/mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053`) and is not registered.
7. **Identifier conventions (C1–C3).** The typed-identifier routing, the `sameAs` equivalence rule and the
   `isPartOf` parent rule are project-written. They are in `protocol/conventions.md`, cited in the rows, and the
   affected rows have `base_confidence` 0.55. They need the owner's confirmation: in particular C1 assumes
   providers use the listed `propertyID` strings. The type page lists `alternateIdentifier` as Text only while
   the JSON-LD also allows `PropertyValue`; the builder's range note records that difference, and C1 relies on
   the JSON-LD range. If only the page's Text range is authoritative, the C1 rows should be reduced to the
   "bare catalogue number confirmed by the submitter" condition.
8. **Only two physical-material pointer fields are asserted from generic identifiers.** `specimen_id` and
   `specimen_voucher` get `relatedMatch` rows from typed `identifier`/`alternateIdentifier` values. I did not
   extend the same convention to `tolid`, `culture_or_strain_id`, `bio_material`, `proxy_voucher`,
   `proxy_biomaterial` or `gal_sample_id`: mapping a generic identifier carrier to every pointer field would make
   gaps look covered (the skill's pitfall). Those stay `external` with the candidate and the missing evidence
   named. This is a judgement call; the owner can extend C1 if a provider convention exists.
9. **Marine start/end coordinates stay external.** A single `locationOfOrigin` cannot say start or end, and one
   value is never copied into both; I did not assert a start row because the record has no property that could
   document "this is the start". See convention C7.
10. **Earlier-event fields stay external.** `original_collection_date` and `original_geographic_location*` are
    for an earlier collection event of a specimen from a zoo/botanic garden/culture collection. `dateCollected`
    and `locationOfOrigin` describe this sample's own collection event; the source has no property for the
    earlier event. Convention C6.
11. **Generic relation fields stay external.** `relationship`, `sample_symbiont_of` and `symbiont` need a
    relation kind or host/symbiont role that `isRelatedTo` does not carry; there is no `PropertyValue` qualifier
    on it. The row comments name the candidate and who must supply the missing kind.
12. **`collector` → `collecting_institution` is a selector on the value's declared type.** Only Organization
    collectors yield an institution (convention C4); a Person collector's affiliation goes to the submitter.
13. **Precedence/pooling.** `project_name`: `project.name` before `studyTitle`. `collected_by`: one entry per
    collector, deduplicated. `specimen_id`: `identifier` before `alternateIdentifier`; `specimen_voucher`:
    `alternateIdentifier` before `identifier`. Conflicting verified values go to the submitter. All stated in
    the rows.
14. **People and dates.** No participant name, institution or ORCID was supplied. `creator_label` is a TODO,
    `author_id`/`reviewer_id` are empty, and the checklist cells are `deferred` with notes. Nothing is invented.
    Mapping/pre-mapping date is 2026-12-09 (system date); sources were retrieved 2026-12-08.
15. **Review status.** No independent reviewer was available. Review is pending, provisional **0 of 2**; my own
    self-check is not independent. `review/mapping-review-01-prompt.md` is ready to run.

## C. Things in the skill that were unclear or missing

1. **Checklist notes are per cell, not per row.** The `Top sheet` has one notes column G for five answer cells
   per row, but `fill_checklist.py --check-only` requires a note for every individual `deferred` cell. I had to
   give notes for B..F separately even though they are written into the same G cell (joined with cell refs).
   The cells YAML does not say this.
2. **"Ask the user" steps in a non-interactive run.** The skill tells you to ask about strictness and conditional
   rows and to ask whether to install sssom-py. `BRIEF.md` answers the first two; for sssom-py the brief says no
   downloads and no questions, so I recorded the call instead. The skill could say explicitly that a
   no-download run validates with `validate_sssom.py` only.
3. **What counts as an eligible selector when the record cannot carry the selector.** The rubric says a positive
   row needs a condition that can be stated and checked, and that untyped values are never routed. For
   `latitude_start`/`latitude_end`, `relationship` and `sample_symbiont_of` the condition ("the record documents
   the start/the relation kind") is checkable in principle, but the source has no property in which the record
   could document it. I treated that as "no positive row, target external". The skill could state that rule
   explicitly; it is currently implied by "name who checks" and the generic-relation example.
4. **`narrowMatch`, `closeMatch` or `relatedMatch` for a target that asks for a location as region plus
   locality.** `locationOfOrigin` → `geographic_location_region_and_locality` can be read as subsumption
   (the target's declared scope is narrower) or as extracting two components of a structured Place/address. In
   version 0.1.0 I used narrowMatch; on re-reading the rubric's "Pulling one component out of a structured value
   is relatedMatch, never broad/narrow" I changed it to relatedMatch in version 0.1.1 and kept 0.1.0 as history.
   A note in the rubric on representation requirements vs concept scope would still help.
5. **No-match rows use `skos:exactMatch`.** This is enforced by the builder/validator but is counter-intuitive
   (a no-match row with an exact-match predicate). It is documented only in the builder docstring and one
   header-comment point; it deserves a line in the curation template.
6. **The coverage report's "unmapped source" heading prints the object source CURIE**
   ("Source properties without a target in `ERC000053:ERC000053`") rather than a human label. Cosmetic only.
7. **Snapshot extras are stored by basename.** Two extras with the same basename collide; the skill mentions
   configs but not extras. I used unique basenames.
8. **No guidance on how much identity/range boilerplate to leave in row comments.** The builder appends the same
   identity note to every row (e.g. "markup using the schema.org context expands to http://schema.org/..."),
   which makes comments long. It is informative for the draft-namespace/schema.org conflict, so I left it.

## D. Result summary

- Version 0.1.1 is the current set (0.1.0 is the pre-correction history; the only row change is the
  `locationOfOrigin` → region-and-locality predicate, narrowMatch → relatedMatch).
- 91 rows: 21 positive (1 broad, 1 close, 6 exact, 1 narrow, 12 related) and 70 no-match rows (46 source
  properties without a target, 24 target fields without a source).
- 42 target fields: 18 with a positive candidate (16 conditional, 2 lookup), 24 external; all 10 mandatory and
  all 3 recommended fields have a positive candidate.
- 60 source properties: 14 with at least one positive row, 46 with a no-match row.
- Validation: `validate_sssom.py --config` exits 0 (0 conformance errors, 0 total errors; 3 expected warnings:
  TODO creator label, missing author, missing reviewer).
- Review: pending, provisional (0 of 2).
