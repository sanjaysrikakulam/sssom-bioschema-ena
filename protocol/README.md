# protocol/

## What this folder is
The "pre-mapping" record of the GBH2026 process (the mapping framework this project follows): what the mapping is for,
what already exists, the rules the mapping follows, and the answers to the framework's checklist.

## What's inside
| File | What it is | How to read it / what to expect |
|---|---|---|
| `use_case.md` | What the mapping is for and who would use it. | Read the Context section first. |
| `prior_art.md` | The search for existing mappings, with what was found and why it does not serve this use case. | A table: what was found, and why it does not fit. |
| `conventions.md` | The rules any user of the mapping must follow, numbered P1, P2, ... (for example P5: which collection event a field describes; P9: the strictness level). Not BioSchemas or ENA rules: they belong to this crosswalk. | Read the intro, then P5 and P9. The mapping rows refer to these by number. If a rule changes, the protocol version is raised. |
| `checklist_answers.yaml` | The answers recorded for the GBH2026 checklist, cell by cell. Only what really happened is recorded; unknown items say `TODO` or `deferred`. | A text file. This is the one to edit. |
| `protocol.md` | The answers as readable tables, with the protocol version at the top. | Generated from the YAML by `fill_checklist.py`: do not edit. |
| `GBH2026-mapping-checklist-filled.xlsx` | The framework's checklist workbook with the answers filled in. | Open in a spreadsheet. Generated from the YAML: do not edit. |

Placeholders such as `TODO: participant name` are real gaps: the participant's name, ORCID and institution are not filled in.

## Start here
1. Read `use_case.md`.
2. Read `conventions.md` (at least P5 and P9).
3. Skim `protocol.md` to see the checklist state.

## See also
[mapping/](../mapping/README.md), [review/review_record.md](../review/review_record.md), [AGENTS.md](../AGENTS.md)
