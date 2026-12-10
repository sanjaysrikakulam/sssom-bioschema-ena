# NOTES

## Result
- `mapping/biosample-0.2-draft_to_ena-erc000011.sssom.tsv`: 80 rows. Positive rows: exactMatch 4, narrowMatch 14, broadMatch 3 (21 rows, 18 target fields). No-match: 47 source properties, 12 target fields (`external`).
- `validate_sssom.py`: 0 errors, 3 expected warnings (TODO creator, no author, no reviewer). sssom-py not installed (owner's answer), so `sssom validate` was not run.
- Rebuild from `mapping/versions/0.1.0` is byte-identical (`cmp`). Manifest OK.
- Mandatory fields: `collection date` ← dateCollected (exactMatch, conditional); `geographic location (country and/or sea)` ← locationOfOrigin (narrowMatch, conditional).
- Review: provisional (0 of 2). All rows `semapv:UnspecifiedMatching`; author/reviewer empty. Participant/institution/ORCID are `TODO`.
- Files: `inventory/`, `mapping/curation.main.tsv`, `mapping/set_config.main.yaml`, `mapping/coverage_report.md`, `mapping/worked_example.md`, `mapping/versions/0.1.0/`, `protocol/` (use_case, prior_art, conventions, checklist_answers.yaml, protocol.md, filled .xlsx, owner_questions.md), `review/review_record.md`.

## Calls I made on the owner's behalf
- Licence: unspecified. Prior art: unknown (offline). Maintained/hosting/feedback/protocol sharing: deferred or "not applicable".
- Checklist Pre-mapping C20 (manual/automated) answered `other`, explained: AI-drafted, no person in the loop.
- Mapping C8 (time taken) "not recorded".
- Conditional rows asserted (the owner's choice), so I wrote conventions C1–C6 (`protocol/conventions.md`): cellType → cell_line; contributor → identified_by; isRelatedTo/isPartOf → bio_material, culture_collection, specimen_voucher; taxonomicRange (taxonRank) → sub_species, variety, cultivar. All base ≤ 0.60, listed in `protocol/owner_questions.md`.
- Transport: additionalProperty, identifier, alternateIdentifier left no-match.
- isolation_source pooled from three broadMatch rows; developmentalStage → dev_stage as level-2 exactMatch despite the age option.
- Hosts/strain/isolate/serovar etc. marked `external` (submitter), not `gap`.
- scientificName has no target because the ENA sample object is out of scope (owner decision); recorded as a question.
- mapping_set_id is a provisional, unregistered w3id-style IRI; ids `ERC000011:<field>` are minted by this project.

## Skill: unclear or missing
- The target-side CURIE scheme is not specified: I needed both an `ena:` prefix (for object_source) and an `ERC000011:` prefix (the one the extractor emits).
- The skill does not say what to do with the source-side `Sample` JSON-LD: the BioSample page lists inherited Sample properties, and the extractor needed the Sample 0.3-DRAFT file as well. I used it, and it is hashed in the manifest.
- `build_sssom.py` accepts `inherited` weighting only by the inventory column; own-vs-inherited for Sample properties follows the page groups.
- The Top sheet notes require one note per deferred cell (18 repeats); a "row-wide deferred" shortcut would help.
- Whether a record's own `identifier` can feed identifier fields of the target is covered only by rubric prose; I decided it case by case.
- Checklist "time taken" and "sharing" cells have no "deferred"-style dropdown value; I used text and "not applicable".
- openpyxl is not available, so the workbook was checked by reading the XML for the written values, not cell by cell.
