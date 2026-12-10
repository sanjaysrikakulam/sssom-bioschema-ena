Built the **BioSample 0.2-DRAFT → ENA ERC000053** crosswalk and filled the GBH2026 checklist. The mapping records a decision for all 60 source properties and 42 target fields. The bundled SSSOM 1.0 validator reported **0 errors**, and the snapshot reproduced the mapping and workbook byte for byte.

The 49 positive rows comprise 41 `narrowMatch`, 4 `exactMatch`, 2 `broadMatch`, 1 `closeMatch`, and 1 `relatedMatch`. All 10 mandatory fields have conditional mappings: organism part, life stage, project name, collector, collection date, region and locality, habitat, sex, country or sea, and collecting institution. **Depth** is the only target field that requires external input.

- [SSSOM mapping](/tmp/work-nPjxzbuR/mapping/biosample-0.2-draft_to_erc000053.sssom.tsv) · [Curation TSV](/tmp/work-nPjxzbuR/mapping/curation.main.tsv) · [Validation log](/tmp/work-nPjxzbuR/mapping/validation.txt)
- [Filled workbook](/tmp/work-nPjxzbuR/protocol/GBH2026-mapping-checklist-filled.xlsx) · [Checklist answers](/tmp/work-nPjxzbuR/protocol/checklist_answers.yaml)
- [Coverage report](/tmp/work-nPjxzbuR/mapping/coverage_report.md) · [Worked examples](/tmp/work-nPjxzbuR/mapping/worked_example.md) · [Snapshot](/tmp/work-nPjxzbuR/mapping/versions/0.1.0)

Independent review is **pending, 0 of 2 assessments**. The participant name and ORCID remain open, and the optional `sssom-py` validator was unavailable offline. I recorded the provisional licence, identifier choices, and transfer conventions in [NOTES.md](/tmp/work-nPjxzbuR/NOTES.md).