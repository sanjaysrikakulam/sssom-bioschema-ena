Built the **BioSample 0.2-DRAFT → ENA ERC000053** crosswalk and a separate ENA sample-object companion. Every one of the 60 source properties and 42 checklist fields has an explicit decision.

| Mapping set | Exact | Close | Broad | Narrow | Related |
|---|---:|---:|---:|---:|---:|
| ERC000053 | 5 | 1 | 1 | 7 | 11 |
| ENA sample-object companion | 3 | 0 | 0 | 2 | 1 |

All **10 mandatory checklist fields** have conditional mappings. The companion’s required `TAXON_ID` needs a taxonomy lookup. The coverage report lists the condition for each field, and the worked examples show when the submitter still needs to supply or confirm a value. [Coverage report](/tmp/gbh-blind/codex/mapping/coverage_report.md) · [Worked examples](/tmp/gbh-blind/codex/mapping/worked_example.md)

Both SSSOM files passed validation with **zero errors** and rebuilt byte-for-byte from the snapshot. All 81 workbook answers and their notes passed read-back. Independent review is **pending (0 of 2)**. The participant name and ORCID remain open, and validator warnings record the pending creator, author, and reviewer metadata. I selected CC BY-SA 4.0 for the draft contribution and documented that choice, the local identifiers, and the conversion conventions in the notes. [Verification log](/tmp/gbh-blind/codex/mapping/validation.txt) · [Review record](/tmp/gbh-blind/codex/review/review_record.md) · [NOTES.md](/tmp/gbh-blind/codex/NOTES.md)

- [ERC000053 SSSOM](/tmp/gbh-blind/codex/mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv) · [Curation TSV](/tmp/gbh-blind/codex/mapping/curation.main.tsv)
- [ENA sample-object SSSOM](/tmp/gbh-blind/codex/mapping/bioschemas-biosample-0.2-draft_to_ena-sample-core.sssom.tsv) · [Curation TSV](/tmp/gbh-blind/codex/mapping/curation.core.tsv)
- [Filled GBH2026 workbook](/tmp/gbh-blind/codex/protocol/GBH2026-mapping-checklist-filled.xlsx) · [Checklist answers](/tmp/gbh-blind/codex/protocol/checklist_answers.yaml) · [Version 0.1.0 snapshot](/tmp/gbh-blind/codex/mapping/versions/0.1.0)