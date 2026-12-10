# Notes: calls made for the use-case owner, and gaps in the skill

The run was non-interactive and offline. Where the skill says "ask the owner", the brief either already
answered the question or the call below was made by the curator and is marked as a designer's call.

## Decisions that are the owner's, not mine

- **Scope:** all 60 BioSample 0.2-DRAFT properties (own + inherited) to all 42 ERC000053 fields
  (BRIEF.md decision 1). No source or target entity was left undecided.
- **Weighting:** inherited properties × 0.75, computed by the builder; no weighted number was typed
  (BRIEF.md decision 2).
- **Strictness level 2:** name + definition + value types (BRIEF.md decision 3). Recorded in
  `protocol/use_case.md`, Pre-mapping C18 note, and header comment point (12).
- **Conditional rows: assert** stated, checkable selectors as `relatedMatch`, with base <= 0.60 where a
  project-written convention supplies the selector (BRIEF.md decision 5). Recorded in
  `protocol/conventions.md` before the first row.
- **Format and direction:** SKOS predicates, source -> target, one row per subject-object pair, explicit
  `sssom:NoTermFound` rows, SSSOM/TSV (BRIEF.md decision 4).

## Designer's calls I made on the owner's behalf

1. **Interpreter.** `python3 -I` (the default `~/miniforge3/envs/delegate/bin/python3`) has no
   PyYAML. I used `/usr/bin/python3 -I` (PyYAML 6.0.1) for every script, as the skill's pre-flight allows.
   Nothing was installed or downloaded.
2. **No reference validator.** Neither `.venv/bin/sssom` nor `sssom` exists, and the run is offline with a
   "do not download" instruction. I did not install sssom-py. The set was checked with
   `validate_sssom.py` (0 errors, 3 expected warnings); the missing reference run is recorded in
   `mapping/validation.sssom-py.txt`. The skill says to ask the user; nobody could be asked.
3. **Target scope is bounded to ERC000053.** The brief says "all ERC000053 fields", so I did **not** build
   the optional second set for the ENA sample-object core fields. `scientificName`, `taxonomicRange`,
   `description` and `name` have no-match comments saying that those values go to the sample object
   fields (`TAXON_ID`, `SCIENTIFIC_NAME`, `TITLE`, `DESCRIPTION`, `alias`), which are outside the
   checklist. This follows the skill's "if the scope is bounded, say in the no-match comments where such
   values go instead".
4. **Licence.** The owner has not decided (Pre-mapping C9 = "no"). SSSOM requires a URI in `license`, and
   a TODO there would be a validation error, so the set carries **CC BY 4.0** as a provisional designer's
   call. The owner must confirm or replace it; header comment point (7) and the checklist say so.
5. **`mapping_set_id`.** Provisional `https://w3id.org/gbh2026/mapping/bioschemas-biosample_to_ena-erc000053`;
   it is not registered with w3id or any registry. Registering it is a hosting decision. Header comment
   point (7) says it is provisional.
6. **Target identifiers.** ERC000053 fields have no per-term IRIs, so I minted `ERC000053:<field name>`
   under `https://www.ebi.ac.uk/ena/browser/view/ERC000053#`. Header comment point (3) says the project
   minted them.
7. **Source namespaces.** The two draft namespaces are kept exactly as declared:
   `bioschemastypesdrafts:` (https) for BioSample-owned properties and `bioschemastypesdraftshttp:`
   (http) for the Sample properties, plus `schema:` for BioChemEntity and Thing. Identity/range notes are
   left in row comments where the type page, JSON-LD and schema.org markup disagree.
8. **Earlier-event routing.** `dateCollected` and `locationOfOrigin` feed the ordinary fields by default
   and the `original_*` variants only when the record states a zoo/botanic/culture origin (condition in
   `protocol/conventions.md` S1). One value never feeds both variants. Base 0.60 for the original rows.
   This is the main place where a reviewer should check that the source's "originally collected" wording
   is being read as the ordinary collection event by default.
9. **Relation rows.** I asserted `isRelatedTo` -> `relationship` and `isRelatedTo` ->
   `sample_symbiont_of`, `isPartOf` -> `sample_derived_from`, `sameAs` -> `tolid` and `sameAs` ->
   `sample_same_as`. These are stated-kind / published-namespace selectors (S2, S3), base 0.55-0.60. I
   left `hasPart` as a no-match row rather than a second ambiguous route to `relationship`, because its
   description is identical to `isRelatedTo` and the source does not document a part/child direction.
10. **Typed identifier fields stay external.** `specimen_id`, `gal_sample_id`, `culture_or_strain_id`,
    `specimen_voucher`, `proxy_voucher`, `proxy_biomaterial`, `bio_material` have generic carriers
    (`identifier`, `alternateIdentifier`) but no source type label. I did **not** write a
    `PropertyValue.propertyID` key convention to cover them: the skill warns that such a project-written
    convention caps the score at 0.60 and that a generic carrier mapped to every field makes gaps look
    covered. The candidate carriers are named in the external comments; the submitter supplies the values.
    `tolid` and `sample_same_as` are the exception because a published URL namespace selects them.
11. **`sample_coordinator_affiliation` stays external.** `submitter` can identify the coordinator only
    conditionally, and the BioSample profile declares no affiliation property; extracting
    `Person.affiliation` would be an invented nested path. The external comment names the candidate.
12. **`additionalProperty` stays a no-match transport row.** It could carry `depth` or `elevation` under
    an agreed key, but a transport key does not establish the target meaning (skill transport exception).
13. **Date and tool provenance.** `mapping_date` is the system date 2026-12-09; the sources were retrieved
    2026-12-08. The rows were drafted by the pi coding agent; the model name/version was not exposed to
    the agent, so `mapping_tool` says that rather than inventing one. `creator_label` is a TODO, no ORCID
    was invented.
14. **Review.** No independent reviewer (human or model) was available. The set is **provisional (0 of
    2)**; `review/review_record.md` records that no review happened, with no fake reviewer or outcome.
    The Review, Hosting and Maintenance sheets are `deferred` with notes saying who decides. The
    justification remains `semapv:UnspecifiedMatching`; no `--promote` was run.
15. **Checklist people cells.** The Top sheet has no "not applicable" for participant name/ORCID/institution
    and the checker requires every cell. I answered `deferred` with a note for every unknown person,
    institution, ORCID/ROR and every later-phase cell. No names or identifiers were invented.

## Things in the skill or the workbook that were unclear or missing

- **PyYAML under `python3 -I`.** The skill's pre-flight says to use another local interpreter if PyYAML is
  missing; the default interpreter here has no PyYAML, `/usr/bin/python3` does. Fine once found, but the
  "stop and report" sentence in `references/process.md` could be read as forbidding the switch; the
  SKILL.md text is clearer. I followed SKILL.md.
- **No sssom-py and no way to ask.** The skill says to ask the user to install it or confirm going on
  without it. A non-interactive offline run cannot ask. I went on with `validate_sssom.py` and recorded
  it; the skill could name this fallback explicitly for non-interactive runs.
- **The checklist has no cell for the strictness level or the conditional-row policy.** The skill says to
  put them in the Pre-mapping C18 note and the set comment; the workbook has no dedicated row. I did that,
  but a reader of the workbook alone sees them only in C18's note.
- **`license` is required by SSSOM but the workbook lets the owner leave it undecided.** There is no
  "TODO" URI form, and `validate_sssom.py` rejects a non-URI. The skill's provenance rule says the source
  manifest licence stays TODO; it does not say what to do for the set `license` when the owner has not
  decided. A provisional value plus a note is the only workable route I found.
- **Top-sheet completeness.** `fill_checklist.py --check-only` requires every Top-sheet cell even when no
  participant exists. `deferred` plus a note is the only accepted way to say "unknown"; there is no
  "not applicable" option for name/ORCID. This is a workbook design gap, not a checker bug.
- **Curation TSV quoting.** `build_sssom.py` reads the curation by splitting on tabs, not with a CSV
  parser. A CSV writer that quotes fields containing `"` produces cells that keep the quote characters.
  The curation file must be written as raw tab-separated text; I did, and removed all ASCII double quotes
  from the cell text. Worth stating in `references/inventory_format.md` or the builder docstring.
- **`n_values` is only a count.** The target inventory does not carry the allowed values themselves; the
  curator must open the XML for `lifestage` (23), `geographic_location_country_andor_sea` (294), `gal`
  (55) and `symbiont` (2). The skill says to read the values, but a scripted value extract would make the
  closed-list rows less error-prone.
- **Range conflicts in the source inventory.** `scientificName`, `associatedPhenotype`, `alternateIdentifier`,
  `keywords`, `instrument`, `environmentalSystem`, `sampleType`, `sampleProcess`, `isRelatedTo`, `hasPart`
  and `isPartOf` have `range_conflict=true` between JSON-LD and the type page. The builder appends a range
  note, but the mapping is property-level, so the conflict does not change any predicate here. A reviewer
  should still know that the source's own ranges disagree.
- **Two reviewers.** The narrative guide requires two independent assessments; with no reviewer tool
  available the result is provisional (0 of 2). The skill allows "provisional (0 of 2)" in
  `references/provenance_rules.md`, but the review phase's command examples assume a reviewer executable
  (e.g. `codex exec`) exists. A no-review path could be documented as a first-class outcome.

## Files worth opening first

- `protocol/use_case.md` and `protocol/conventions.md` for the scope and the selector conventions.
- `mapping/curation.main.tsv` for the 89 decisions (26 positive rows, 45 source no-match rows, 18
  external target rows).
- `mapping/coverage_report.md` for the mandatory-field status.
- `mapping/worked_example.md` for one successful and one failing record.
- `protocol/protocol.md` and `protocol/GBH2026-mapping-checklist-filled.xlsx` for the checklist.
- `review/review_record.md` for the pending review.
