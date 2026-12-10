# protocol/

## What this folder is
The pre-mapping record of the GBH2026 process (the mapping framework this project follows, described in
`../narrative_guide.txt`): what the mapping is for, what already existed, the rules the mapping follows, and the
answers to the framework's checklist. Current protocol version: **1.8.1**. It is raised whenever a rule changes.

## What's inside
| File | What it is | How to read it |
|---|---|---|
| `use_case.md` | What the mapping is for and who would use it. | Read the Context section first. |
| `prior_art.md` | The search for existing mappings: what was found and why it does not serve this use case. | One table. |
| `conventions.md` | The mapping rules, numbered P5 to P12 (for example P5: which collection event a field describes; P9: the strictness level). They belong to this crosswalk, not to BioSchemas or ENA. P1 to P4, and a short summary of all twelve, are in [docs/approach.md](../docs/approach.md#the-protocol-in-short). | Read "Scope", then P5 and P9. Mapping rows refer to the rules by number. |
| `checklist_answers.yaml` | The answers to the GBH2026 checklist, cell by cell. Only what really happened is recorded; unknown items say `TODO` or `deferred`. **This is the file to edit.** | A text file. |
| `protocol.md` | The same answers as readable tables, with the protocol version at the top. Generated from the YAML by `fill_checklist.py`: do not edit. | Skim the tables. |
| `GBH2026-mapping-checklist-filled.xlsx` | The framework's checklist workbook (`../GBH2026-mapping-checklist.xlsx`) with the answers filled in. Generated from the YAML: do not edit. | Open in a spreadsheet. |

Placeholders such as `TODO: participant name` are real gaps: the participant's name, ORCID and institution are not
filled in yet.

## Start here
1. Read `use_case.md`.
2. Read `conventions.md` (at least P5 and P9).
3. Skim `protocol.md` to see the state of the checklist.

## See also
[mapping/](../mapping/README.md), [review/review_record.md](../review/review_record.md), [AGENTS.md](../AGENTS.md)
