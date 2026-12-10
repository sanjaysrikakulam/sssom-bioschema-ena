Built the **BioSchemas BioSample 0.2-DRAFT → ENA ERC000011** crosswalk and filled the GBH2026 workbook. The SSSOM 1.0 validator reported **0 errors**, the snapshot rebuilt byte-for-byte, and all 81 workbook answers were verified after saving.

The crosswalk accounts for all **60 BioSample properties and 30 ERC000011 fields**. It contains 40 positive mappings: 33 `narrowMatch`, 3 `exactMatch`, 3 `broadMatch`, and 1 `closeMatch`.

Both mandatory fields have conditional mappings. **Collection date** comes from `dateCollected` when the value fits ENA’s accepted format. **Country or sea** comes from `locationOfOrigin` when the collection country or sea is identifiable and matches the ENA list. The optional `germline` field requires an external annotation.

- [SSSOM mapping](/tmp/work-ixSSMSep/mapping/biosample-0.2-draft_to_erc000011.sssom.tsv) · [Curation TSV](/tmp/work-ixSSMSep/mapping/curation.main.tsv) · [Validation log](/tmp/work-ixSSMSep/mapping/validation.txt)
- [Filled workbook](/tmp/work-ixSSMSep/protocol/GBH2026-mapping-checklist-filled.xlsx) · [Checklist answers](/tmp/work-ixSSMSep/protocol/checklist_answers.yaml) · [Coverage report](/tmp/work-ixSSMSep/mapping/coverage_report.md)
- [Decisions and evidence limits](/tmp/work-ixSSMSep/NOTES.md) · [Review record](/tmp/work-ixSSMSep/review/review_record.md)

The draft is **provisional, with 0 of 2 human reviews**. The mapping licence is unspecified, and the participant name, institution, and ORCID remain open.