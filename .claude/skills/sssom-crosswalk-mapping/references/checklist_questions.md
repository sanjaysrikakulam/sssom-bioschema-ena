# GBH2026 mapping checklist: cells and dropdowns

`assets/checklist_cells.yaml` lists the answer cells; `fill_checklist.py --template <xlsx> --dump` prints all cells
and dropdown lists. Answers live in `protocol/checklist_answers.yaml` (`sheets: {Sheet: {Cell: "value"}}`,
`notes: {Sheet: {Cell: "note"}}`, keyed by the answer cell, not the notes column) and a top-level
`protocol_version: "X.Y.Z"` key. Dropdown answers must be the exact dropdown text, quoted. Use `"deferred"`
plus a note for anything that hasn't happened yet.

| Sheet | Cells | What |
|---|---|---|
| Top sheet | B–F × rows 2–8 | per phase (Premapping, Mapping, Review, Hosting, Maintenance): date, participant name, institution, ORCID/ROR, role, document location, document version |
| Pre-mapping | C3 use case link · C4 existing mappings (yes/no/unknown) · C5 why unsuitable · C6 one-off/maintained (one-off solution, maintained, to be determined later, other) · C7 hosting type (Github, Website, Locally, not applicable) · C8 hosting URL · C9 licence decided (yes/no/other) · C10 licence URL · C11 protocol sharing (publication, on website, on github, google doc, in a specific resource, not applicable) · C12 feedback plan · C13/C15 standard vocabulary as source/target (yes/no/other) · C14/C16 source/target URL · C17 output form (delimited text file, spreadsheet, pdf file, simple table, SSSOM) · C18 relationship terms (none, ad hoc, using a vocabulary, other) · C19 relationship vocabulary URIs · C20 manual/automated (manual, automated, human-in-the-loop, specific tool, other) · C21/C22 source/target concepts | protocol |
| Mapping | C3 source · C4 target · C5 platform/method · C6 people (ORCID) · C7 completion date · C8 time taken · C9 first output file | execution |
| Review | C2 file reviewed · C3 reviewers · C4 date · C5 agreed format? · C6 all concepts mappable? · C7 all mappings accurate? · C8 use case addressable? (yes/no/other) · C9 route ("if yes -> hosting", "If no - minor changes needed -> update protocol", "if no - major changes -> go to 'pre-mapping' and recreate protocol") | review |
| Hosting | C2 approved output · C3 licence (CC (cretative commons), SPDX, other) · C4/C5 how protocol/use case shared · C6 feedback active · C7 uploader · C8 upload date | publishing |
| Maintenance | C2 feedback mechanism (github, mailing list, web form, no mechanism yet, no mechanism planned, other) · C3 commitment (no committment, short term (1-2 years), long term (2+ years), indefinitiely, other) · C4/C5 feedback mechanism clear / processed (yes/no/other) | maintenance |

Top sheet notes: the sheet has one notes cell per row (column G). Key notes by answer cell as on the other sheets;
`fill_checklist.py` writes all notes of one row into its G cell, one note as it is, several as `D2: … | E2: …`.

People and dates when no person is named: for a phase that took place, the date it took place, and
`TODO: participant name`, `TODO: institution`, `TODO: ORCID` (never invented; an AI tool may be named next to the
TODO, e.g. in the role cell "mapping creator (AI-assisted)"); for a phase that has not happened, `"deferred"` with a
note. The Mapping sheet's people cell (C6) and the Hosting uploader and date (C7, C8) follow the same rule.

Review sheet while the human reviews are pending: C3 names the reviewers (or `"deferred"` + note), and the notes
say "provisional (n of 2)"; an AI check counts as 0.

Review C9 quirk: the template's list is `if yes -> hosting,If no - minor changes needed -> update protocol, reenter
'mapping' increment protocol version,if no - major changes -> ...`. Excel splits list validations at every comma, so
the minor route shows up as two items. Answer `"If no - minor changes needed -> update protocol"` and put "re-enter
mapping, protocol version bumped to X" in the note.

Every `deferred` answer, and every answer starting with `other`, needs a note in `notes:`. `--check-only` rejects
them otherwise, because a bare "deferred" tells a reader nothing about who decides or when.

The dropdown spellings ("cretative", "committment", "indefinitiely") are the workbook's own. Keep them, or
the dropdown check fails.
