Built the **BioSchemas BioSample 0.2-DRAFT → ENA ERC000053** crosswalk and filled the GBH2026 checklist workbook. The SSSOM 1.0 validator reported **0 errors**, the versioned snapshot rebuilt byte-for-byte, and all 81 workbook answers were verified after read-back. [Validation log](/tmp/work-qGzvetHz/review/validation.txt)

The crosswalk has 76 positive rows: 70 `narrowMatch`, 3 `broadMatch`, and 3 `exactMatch`. All 10 mandatory fields have conditional mappings: organism part, life stage, project name, collector, collection date, region and locality, habitat, sex, country or sea, and collecting institution. **Depth** is the only checklist field that requires an external value. [Coverage report](/tmp/work-qGzvetHz/mapping/coverage_report.md)

- [SSSOM crosswalk](/tmp/work-qGzvetHz/mapping/biosample-0.2-draft_to_erc000053.sssom.tsv) · [Curation TSV](/tmp/work-qGzvetHz/mapping/curation.main.tsv)
- [Filled workbook](/tmp/work-qGzvetHz/protocol/GBH2026-mapping-checklist-filled.xlsx) · [Checklist answers](/tmp/work-qGzvetHz/protocol/checklist_answers.yaml)
- [Decisions and skill notes](/tmp/work-qGzvetHz/NOTES.md) · [Worked example](/tmp/work-qGzvetHz/mapping/worked_example.md)

The set is **provisional, with 0 of 2 independent human reviews**. Participant name, institution, and ORCID remain open, and the mapping-set licence is unspecified. The notes document the draft decisions on collection-event routing, identifier labels, and role precedence. [Review record](/tmp/work-qGzvetHz/review/review_record.md)