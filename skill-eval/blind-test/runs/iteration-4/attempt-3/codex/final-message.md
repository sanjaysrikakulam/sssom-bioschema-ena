Built the **BioSample 0.2-DRAFT → ENA ERC000053** SSSOM crosswalk. It records a decision for all 60 source properties and all 42 checklist fields. The bundled SSSOM 1.0 validator reported **0 errors**, and the snapshot rebuilt the mapping, workbook, and protocol byte-for-byte.

The 93 rows include 52 positive mappings: 4 `exactMatch`, 1 `closeMatch`, 1 `broadMatch`, 1 `narrowMatch`, and 45 `relatedMatch`. All 10 mandatory fields are **conditional**: organism part, lifestage, project name, collected by, collection date, region and locality, habitat, sex, country or sea, and collecting institution. Depth requires external input.

- [SSSOM mapping](/tmp/work-2LNMso32/mapping/biosample_to_erc000053.sssom.tsv) · [Curation TSV](/tmp/work-2LNMso32/mapping/curation.erc000053.tsv) · [Validation log](/tmp/work-2LNMso32/mapping/validation.txt)
- [Coverage report](/tmp/work-2LNMso32/mapping/coverage_report.md) · [Worked examples](/tmp/work-2LNMso32/mapping/worked_example.md)
- [Filled GBH2026 workbook](/tmp/work-2LNMso32/protocol/GBH2026-mapping-checklist-filled.xlsx) · [Checklist answers](/tmp/work-2LNMso32/protocol/checklist_answers.yaml) · [Versioned snapshot](/tmp/work-2LNMso32/mapping/versions/0.1.0)
- [Notes and decisions](/tmp/work-2LNMso32/NOTES.md) · [Review record](/tmp/work-2LNMso32/review/review_record.md)

Review is **pending, 0 of 2 independent assessments**. The reference `sssom-py` validator was unavailable offline. Participant name and ORCID/ROR, human curator and reviewer metadata, and four source licences remain open. I used a provisional set ID and selected CC BY 4.0 for the original mapping contributions, subject to owner confirmation before public release.