Built the **BioSchemas BioSample 0.2-DRAFT → ENA ERC000053** crosswalk and filled the GBH2026 checklist. The crosswalk accounts for all 60 source properties and 42 target fields. The bundled SSSOM 1.0 validator reported **0 errors**, the snapshot rebuilt byte-for-byte, and the regenerated workbook passed read-back.

The 62 positive rows comprise 53 `narrowMatch`, 4 `exactMatch`, 3 `broadMatch`, 1 `closeMatch`, and 1 `relatedMatch`. All 10 mandatory fields are **conditional**: organism part, life stage, project name, collector, collection date, region and locality, habitat, sex, country or sea, and collecting institution. Depth is the only field that requires an external value.

- [SSSOM crosswalk](/tmp/work-OY2J8lKM/mapping/biosample-0.2-draft_to_erc000053.sssom.tsv) · [Curation TSV](/tmp/work-OY2J8lKM/mapping/curation.erc000053.tsv) · [Validation log](/tmp/work-OY2J8lKM/mapping/validation.log)
- [Coverage report](/tmp/work-OY2J8lKM/mapping/coverage_report.md) · [Worked example](/tmp/work-OY2J8lKM/mapping/worked_example.md) · [Versioned snapshot](/tmp/work-OY2J8lKM/mapping/versions/0.1.0)
- [Filled workbook](/tmp/work-OY2J8lKM/protocol/GBH2026-mapping-checklist-filled.xlsx) · [Checklist answers](/tmp/work-OY2J8lKM/protocol/checklist_answers.yaml) · [Decisions and limits](/tmp/work-OY2J8lKM/NOTES.md)

Independent review is pending **(0 of 2)**. The set identifier is provisional, and the participant name, ORCID, and mapping licence remain open. Validation used the bundled validator because `sssom-py` was unavailable offline.