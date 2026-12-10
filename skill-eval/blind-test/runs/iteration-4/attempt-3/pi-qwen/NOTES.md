# NOTES.md — designer calls and open items

Everything the task brief already decided (scope, weighting, strictness level 2, SKOS/direction/NoTermFound
form, and the "assert" choice for conditional rows) is the **owner's**; it is kept as-is in the protocol and
the set header. The rest of this file lists the decisions the skill says to ask the owner for, which nobody
could answer in this non-interactive run, so I made them as the **designer (curator)** and flag them for the
owner to check.

## Designer calls

1. **Single set, no ENA sample-object set.** The skill's pre-mapping step says to ask whether the part of the
   target that lives outside the checklist (the ENA sample object: `TAXON_ID`, `SCIENTIFIC_NAME`, `TITLE`,
   `alias`, `DESCRIPTION` — see the skill's `assets/ena_sample_core_fields.tsv`) should be mapped as a second
   set. The brief bounds the target to "all ERC000053 fields", so I did **not** build a second set. The
   no-match comments of `scientificName`, `name`, `description`, `taxonomicRange` say where those values go
   instead (the `SAMPLE_NAME`/`TITLE` elements of the ENA sample object). If the owner wants the sample-object
   set, it can be built from the same inventories in one mapping phase.
2. **Licence: CC-BY-4.0** for the mapping set itself (`license:` header slot). Nothing in the sources pins a
   different licence for a derived mapping; CC-BY-4.0 is the common default for BioSchemas/ENA-adjacent
   metadata. Source licences: ENA checklist and SRA XSDs are EBI/ENA data (the XSDs Apache-2.0 per the repo
   header); the BioSchemas pages/JSON-LD do not state a licence in the files I have — `sources/manifest.tsv`
   keeps those as TODO until checked.
3. **`mapping_set_id` is provisional and unregistered:**
   `https://w3id.org/gbh2026/biosample-0.2-draft_to_erc000053` (no DOI/w3id minted in this offline run).
   Noted in set comment (7).
4. **Event rules (protocol/conventions.md C3, C4).** Which event each date/location field describes:
   `collection_date` = this record's collection (the default event); an earlier collection of a lab-stock /
   culture specimen → `original_collection_date` under a stated condition (asserted, `relatedMatch`, 0.60, per
   the owner's "assert" choice — the target defines a field for that earlier event); the marine-event
   `*_start`/`*_end` fields stay `external` because BioSchemas locations carry no event start/end structure.
   One value never feeds both a start and an end, or both an ordinary and an earlier-event variant.
5. **Identifier key contract (C1, C2).** I wrote the selector conventions myself: a `schema:identifier` value
   starting with `TOLID` feeds `tolid`; an `alternateIdentifier`/`identifier` value matching the field's
   INSDC accession regexes feeds `sample_same_as`. Per the rubric these rest on project-written conventions,
   so both rows carry the 0.60 cap and score at 0.50 (the convention is the only selector). I deliberately
   did **not** route any other identifier kind (specimen_id, gal_sample_id, vouchers, strain id): BioSchemas
   has no type labels for them and untyped values are never routed, so those fields stay `external`.
6. **No sssom-py reference validator.** The skill's pre-flight says to check `.venv/bin/sssom` / `sssom` and,
   if absent, ask the user to install it or confirm going on with `validate_sssom.py` only. Neither exists in
   this environment, the brief forbids downloads and says nobody will answer questions, so I went on with
   `validate_sssom.py` alone (0 errors). Recorded here as required by the skill.
7. **No independent review; decision provisional (0 of 2).** The brief says there is no independent reviewer
   for this run and to record the review as pending without inventing names, ORCIDs or outcomes. The
   adversarial prompt is prepared (`review/mapping-review-01-prompt.md`) for a later reviewer;
   `review/review_record.md` records 0 of 2 and the pending status. `build_sssom.py --promote` was **not**
   run: justification stays `semapv:UnspecifiedMatching`, `author_id`/`reviewer_id` empty, and
   `creator_label` is a visible TODO.
8. **Prior-art search deferred to a networked run.** `protocol/prior_art.md` covers what is available offline
   (the three source documents declare no ENA mapping; known community mappings do not fit) and marks the
   live web/repo search as deferred. Pre-mapping C4 is "no" with a note.
9. **Interpreter.** `python3 -I` (the miniforge `delegate` env) lacks PyYAML and no other local interpreter
   has it under `-I` except `/usr/bin/python3`; I ran all skill scripts with `/usr/bin/python3 -I` as the
   skill's pre-flight prescribes when the default interpreter lacks PyYAML. No packages were installed.
10. **`subject_type: rdf property`** on the rows (the subjects are schema.org-style properties). Per the
    skill's pitfall, the type is put on rows, not as a header value that would also type the
    `sssom:NoTermFound` sentinel.
11. **Minted target prefix.** The ERC000053 XML declares no per-field IRIs, so target ids are minted as
    `ERC000053:<field NAME>` under the documented prefix `https://www.ebi.ac.uk/ena/browser/view/`
    (set comment (3) says the project minted them).
12. **Checklist people/institution cells deferred.** The Top sheet and Mapping/Review/Hosting/Maintenance
    "participant" cells are `deferred` with notes: the work was done by an AI agent (recorded in the name
    cells), no institution/ORCID is invented (provenance rules), and hosting/maintenance cells have not
    happened yet (owner decides).
13. **Mapping sheet C8 (time taken)** is recorded as "1 agent session (compute time; no human man-hours)" —
    honest compute reporting, not invented man-hours.
14. **`sex` disposition.** The row is `conditional` (not `direct`): a URL/DefinedTerm value that lacks a label
    cannot be written as a name, so the local path can fail and the value goes to the submitter.

## Anything in the skill that was unclear or missing

- **`n_values` in the target inventory counts `TEXT_VALUE` elements, not `<VALUE>` children.**
  `extract_ena_checklist.py` reads `f.iter("TEXT_VALUE")`, and the ERC000053 XML stores each allowed value as
  `<TEXT_VALUE><VALUE>adult</VALUE></TEXT_VALUE>`, so the extractor's `n_values` is the number of
  `TEXT_VALUE` wrappers (e.g. 23 for `lifestage`, 2 for `symbiont`) — correct here, but the column contract
  in `references/inventory_format.md` says "size of a TEXT_CHOICE_FIELD value list" and the values themselves
  (e.g. the actual 23 lifestage strings) are not in the inventory; I read them straight from the XML. A
  check that actually validates against the list (e.g. the `lifestage` conversion) must look at the XML, not
  the inventory. (The country list is 294 values — also read from the XML.)
- **`fill_checklist.py` has no `--check-only` output of *which* cells are missing.** It only prints "answers
  OK" or a list of errors; that is enough, but the process doc's phrasing ("Every expected cell must be
  answered") had to be checked against `assets/checklist_cells.yaml` to know the exact cell set (e.g. the
  Top sheet's 30 cells B–F × 2–8).
- **The skill says `coverage_report.py --config …core.yaml` for a second set**, but the "required outputs" of
  the brief list only the main set; there is no guidance for what the coverage report should *omit* when the
  second set is intentionally not built. I kept the single-set report and documented the omission in
  `use_case.md` (Scope) and NOTES call 1.
- **`compare_sets.py`/`diff_sssom.py`** are defined for comparing two versions; with only one version
  (0.1.0) there is nothing to compare. No issue, just noting the skill's "minor route" workflow could not be
  exercised.
- **`setup_sssom_py.sh`** exists but was not run (no network; the brief forbids downloads). The skill's
  "optional extra checks" section is therefore partially unexercised; `validate_sssom.py` is the only
  validator that ran.
- **`xsd_paths.py`** (for the ENA sample-object fields) was not needed because call 1 scoped the target to
  the checklist alone.
- **The skill's "worked checks" examples use a museum/library/retail domain**, not BioSchemas/ENA. The
  predicate and confidence rubric is domain-neutral and applied cleanly, but there is no worked example in
  the skill for a BioSchemas → ENA pair, so every row's referent/component/selector judgment was made from
  the raw definitions in this project's sources.
