Built and validated the **BioSchemas BioSample 0.2-DRAFT → ENA ERC000053** crosswalk. It records a decision for all 60 source properties and all 42 checklist fields.

The 91 rows include 21 positive mappings: 5 `exactMatch`, 1 `closeMatch`, 1 `broadMatch`, 1 `narrowMatch`, and 13 `relatedMatch`. The other 70 rows explicitly record 48 unmapped source properties and 22 checklist fields that need external input.

All 10 mandatory fields have **conditional** mappings: organism part, life stage, project name, collector, collection date, region and locality, habitat, sex, country or sea, and collecting institution. The coverage report lists the condition for each field.

- [SSSOM crosswalk](/tmp/work-0uvQnMBx/mapping/biosample-0.2-draft_to_ERC000053.sssom.tsv) · [Curation TSV](/tmp/work-0uvQnMBx/mapping/curation.ERC000053.tsv)
- [Coverage report](/tmp/work-0uvQnMBx/mapping/coverage_report.md) · [Worked examples](/tmp/work-0uvQnMBx/mapping/worked_example.md) · [Validation log](/tmp/work-0uvQnMBx/mapping/validation.txt)
- [Filled GBH2026 workbook](/tmp/work-0uvQnMBx/protocol/GBH2026-mapping-checklist-filled.xlsx) · [Checklist answers](/tmp/work-0uvQnMBx/protocol/checklist_answers.yaml) · [Version 0.1.0 snapshot](/tmp/work-0uvQnMBx/mapping/versions/0.1.0)
- [Decisions and limits](/tmp/work-0uvQnMBx/NOTES.md) · [Review record](/tmp/work-0uvQnMBx/review/review_record.md)

Validation returned **zero errors**. The relocated snapshot reproduced the TSV, workbook, and protocol byte for byte. I used provisional field identifiers and selected CC BY-SA 4.0 for the newly authored mapping material. Human attribution and independent review remain pending **(0 of 2)**.