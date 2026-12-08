# Triage of skill review 01 (Codex gpt-6.2-sol, read-only, on the uncommitted skill diff after blind-test iteration 1)

Report: `skill-review-01-codex.md`. Prompt: `skill-review-01-prompt.md`. Verdict: "ship after fixes". Each finding
was checked against the files before deciding.

| # | Finding (rank) | Decision | Change |
|---|---|---|---|
| 1 | `manifest add` drops extra columns, mishandles a BOM, blanks an incompatible header, erases licence/note on re-add (major) | **Accepted** (tests first) | Reads UTF-8 with or without BOM; rejects a file without the six standard columns or with ragged rows, unchanged; keeps extra columns; keeps licence, note and extras on replacement unless given; writes atomically. 2 tests. |
| 2 | `manifest add` path policy: `./a.txt` duplicates, absolute and `../` paths, self-reference, impossible dates (major) | **Accepted** (tests first) | Paths are normalised and must stay inside the manifest's folder; the manifest cannot list itself; `--retrieved` must be a real date. 2 tests. |
| 3 | Carrier rule reads as "assert a row whenever a key exists"; conflicts with opt-in transport and `external` voucher rows (major) | **Accepted** | Rule now applies to in-scope mappings with a documented selector and the right referent; defines selectors (declared key, published namespace, written project convention); the 0.60 cap is on the base; opt-in transport and invented roles stay `external`. |
| 4 | Exact/close check conflates representation and value loss; would flag allowed object → label and UTC conversions; applies to sentinel rows (major) | **Accepted** | Question 3 is now "meaning preserved at the chosen level": representation changes are documented, only target-relevant loss goes to the submitter; check is for positive rows only. |
| 5 | `developmentalStage → lifestage`: does a confirmed referent count, and what happens to unmappable values (major) | **Accepted for the skill; reference issue noted** | Rubric: a per-value confirmable condition keeps the predicate at levels 1–2, and the transformation must say what happens to values that fail it or fit no allowed value. The 1.4.2 row has no explicit fallback for a stage that fits none of the 23 values: logged for the next set version (`adjudication.md`, "Points raised about the reference"). |
| 6 | Snapshot command requires `review/review_record.md` before it exists (major) | **Accepted** | SKILL.md and process.md add that extra only once the record exists. |
| 7 | ENA scope overstates mandatory fields; can widen a bounded scope (major) | **Accepted** | SKILL.md: ask; only TAXON_ID is named as required; build the core set as a call only when the task does not bound the target to the checklist; otherwise say where the value goes in the no-match comments. |
| 8 | Paired-field rule gives no-match rows a "condition"; earlier events can also be confirmed by the submitter (minor) | **Accepted** | Positive rows state when a value selects the variant; no-match rows explain missing evidence; submitter confirmation counts for an earlier collection. |
| 9 | `--dump` covers only inline-list dropdowns; an empty `<v/>` crashes; test too weak (minor) | **Accepted** | Empty values read as `""` (test with a minimal workbook); help text says "inline-list dropdowns"; the dump test asserts the full ordered option list. Range-backed lists stay unsupported (the GBH2026 workbook has none). |
| 10 | Template still embeds `subject_type`, event semantics, and a narrow version rule (minor) | **Accepted** | `subject_type` marked optional; the events point is "leave out if not applicable"; the version is raised for any change to a released set. |

Also added before the review finished (not seen by it): a cap of 0.89 on rows whose comment names a difference
(rubric, base_confidence bands). Reference 1.4.2 has no row at 0.90 or above.
