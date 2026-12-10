# NOTES.md — run notes

Run: fully offline, single AI agent (pi coding agent, model `vllm/Qwen/Qwen3.8-27B`), 2026-12-10.
Interpreter: `/usr/bin/python3` (3.12.16, PyYAML 6.0.1) — the default `python3` (3.12.16) has no
PyYAML, so per the skill's pre-flight I switched to `/usr/bin/python3` for every script call.
No packages were installed; sssom-py was not installed (owner's answer), so validation is
`validate_sssom.py` only.

## Owner's recorded answers (from BRIEF.md)
strictness level 2 · conditional rows: assert · target scope: ERC000053 field list only (no
second set for the ENA sample object, for now) · weighting: inherited × 0.75 · no reviewers
named · no converter notes · no sssom-py · source scope: own + all inherited properties.
All of these are implemented; see `protocol/use_case.md` for the table.

## Calls made on the owner's behalf
All are detailed, with "where to look" and lettered options, in
`protocol/owner_questions.md` (the decisions-to-confirm file the skill asks for; in a run
nobody can answer, it doubles as the run notes). Summary:

| # | Call | Recorded as |
|---|---|---|
| D1 | licence left `unspecified` (C9 "no") | designer's call |
| D2 | provisional, unregistered `mapping_set_id` | designer's call |
| D3 | identifier key conventions C1–C9 (ToLID, specimen id, GAL id, INSDC accession, voucher, material, proxy voucher, proxy biomaterial, strain) | designer's call, rows capped at 0.60 |
| D4 | link-relation conventions C10–C12 (isPartOf/hasPart → sample_derived_from; isRelatedTo → sample_symbiont_of) | designer's call, rows 0.55 |
| D5 | event routing C13 (dateCollected → collection_date vs original_collection_date) | designer's call |
| D6 | agent role conventions C14–C15 (coordinator, collecting institution) | designer's call, rows 0.60/0.55 |
| D7 | asserted `cellType → organism_part` (narrowMatch 0.70) although the field "excludes cells"; flagged for review | designer's call |
| D8 | asserted `scientificName → organism_part` as a precedence-backed fallback (anatomical value wins when both present) | designer's call (literal reading, rubric "two readings") |
| D9 | `project_name` left external (sequencing project ≠ research project referent) | designer's call |
| D10 | Marine Event start/end left external (no ordered-path property on the source side) | designer's call |
| D11 | `geographic_location_country_andor_sea` left external (no source property names a country/sea; list check is converter work) | designer's call |
| D12 | source-file licences recorded per evidence, TODOs left where not stated | designer's call |
| D13 | review pending (0 of 2), people `TODO`, no promotion | forced by owner's "no reviewers" |

## Anything in the skill that was unclear or missing
1. **`fill_checklist.py` note granularity vs its own docs.** `references/checklist_questions.md`
   says "the sheet has one notes cell per row (column G). Key notes by answer cell as on the
   other sheets; `fill_checklist.py` writes all notes of one row into its G cell" — i.e. a row's
   notes may be keyed by any answer cell of that row. But `check_answers()` (and thus
   `--check-only`) demands a note for *each* `deferred`/`other` cell individually. On the Top
   sheet, whose answers are per-cell (B2…F8), that means 21 separate notes for the deferred
   Review/Hosting/Maintenance blocks. The script's behaviour is stricter than the reference
   text; I followed the script (one note per deferred cell). If the reference text is the
   intent, `check_answers` could accept a note on any cell of the row.
2. **`base_confidence` vs the 0.60 cap for per-record-confirmed roles.** The rubric caps
   *project-written key conventions* at 0.60 and gives "selected kind or confirmed role 0.50–0.60
   (0.60 when the source is already the target's kind of link and only a qualifier is missing,
   0.55 when only some of a broader property's values qualify)". For the confirmed-role rows
   (contactPoint/maintainer) I used 0.60 when the role makes the property the right kind of
   agent, and 0.55 for maintainer→coordinator (a responsibility role reading as coordinator);
   for the confirmed-relation link rows (isPartOf/hasPart/isRelatedTo) I used 0.55 because only
   some values of the broader property qualify. This is a defensible reading of the band, not a
   rule violation, but the rubric does not pin which sub-value of the band a *role* confirmation
   gets when the property is generic on both sides.
3. **`organism_part` "excludes cells" vs the `cellType` row.** The skill's rubric has no
   explicit rule for "assert" + a field whose own description excludes the candidate's kind.
   I asserted it at the floor-adjacent score with an explicit flag (D7) rather than leaving it
   no-match, because under "assert" a target whose only candidate is conditional gets that row
   ("Conditional rows"); the exclusion is recorded in the row comment and the review record.
4. **No second set for the ENA sample object.** The owner bounded the target to the field list
   "for now", so the usual second set (`require_subject_coverage: false`) was not built; the
   no-match comments name where those values go (e.g. TAXON_ID). The `assets/ena_sample_core_fields.tsv`
   was not needed. Not a gap, but noting that the layout `mapping/set_config.core.yaml`
   remains to be created when the owner lifts the bound.
5. **`xsd_paths.py` not needed** (same reason as 4).
6. **Inventory `n_values` for `lifestage`.** The extractor records the count of the choice
   field's options (21); the actual option list is only in the XML. Per the skill I read the
   values in the target definition before deciding (the "missing: control sample" option drives
   D7/the isControl row).
7. **Identity note for Sample-0.3 properties.** The Sample 0.3 JSON-LD declares e.g.
   `dateCollected` under `http://discovery.biothings.io/ns/bioschemastypesdrafts/` while the
   BioSample 0.2 page links it under `https://…`; the builder's identity note on those rows
   records both forms, as the skill requires ("record all three forms rather than 'fixing' them").
   Note the *own* BioSample properties are declared under https in the 0.2 JSON-LD, so they get
   no note — the two namespaces are different namespaces, not a conflict, and the inventory
   keeps each property under the namespace its declaring document uses.

## Reproducibility
- `sources/manifest.tsv` passes `manifest.py check` (22 files, sha256).
- `mapping/curation.main.tsv` → `build_sssom.py` → `mapping/biosample-0.2-draft_to_erc000053.sssom.tsv`
  (91 rows) → `validate_sssom.py --config` exit 0 (0 errors; 3 expected warnings: TODO creator,
  missing author, missing reviewer — correct until a human signs).
- Snapshot `mapping/versions/0.1.0/` rebuilds **byte-identical** (copied to a temp dir, rebuilt
  from its own config, `cmp` clean).
- Checklist answers pass `fill_checklist.py --check-only`; the filled workbook was read back
  (all dropdown cells hold valid dropdown values) and `protocol/protocol.md` was generated.
- The generator script that emitted the curation table is kept out of the project (it was a
  scratch tool); the curation TSV is the source of truth and the snapshot carries a copy.
