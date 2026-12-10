Built the BioSchemas BioSample 0.2-DRAFT → ENA ERC000056 crosswalk and filled the GBH2026 workbook. The local SSSOM 1.0 validator reported **zero errors**, the versioned snapshot rebuilt byte-for-byte, and all 81 workbook answers were verified by readback.

The crosswalk accounts for all **60 source properties and 273 checklist fields**. Its 106 positive rows cover 95 target fields, with 4 `exactMatch`, 101 `narrowMatch`, and 1 `closeMatch`. Of the remaining target fields, 174 have identified external sources and 4 are unresolved gaps.

Both mandatory fields have conditional mappings. **Collection date** comes from `dateCollected`. **Country or sea of collection** comes from an explicit country or sea value in `locationOfOrigin` that matches the pinned ENA list.

- [SSSOM crosswalk](/tmp/work-NYL8n7eM/mapping/biosample-0.2-draft_to_ERC000056.sssom.tsv) · [Curation TSV](/tmp/work-NYL8n7eM/mapping/curation.main.tsv) · [Validation log](/tmp/work-NYL8n7eM/mapping/validation.txt)
- [Coverage report](/tmp/work-NYL8n7eM/mapping/coverage_report.md) · [Worked example](/tmp/work-NYL8n7eM/mapping/worked_example.md)
- [Filled workbook](/tmp/work-NYL8n7eM/protocol/GBH2026-mapping-checklist-filled.xlsx) · [Checklist answers](/tmp/work-NYL8n7eM/protocol/checklist_answers.yaml) · [Decisions and limitations](/tmp/work-NYL8n7eM/NOTES.md)

The set remains **provisional, with 0 of 2 human reviews**. The mapping licence is unspecified and the set identifier is unregistered. Participant name, institution, and ORCID remain open.