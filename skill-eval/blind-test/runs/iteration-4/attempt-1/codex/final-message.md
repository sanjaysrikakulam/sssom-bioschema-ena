Built the **BioSample 0.2-DRAFT → ENA ERC000053** crosswalk and filled the GBH2026 checklist. The crosswalk records a decision for all 60 source properties and 42 target fields. The bundled SSSOM 1.0 validator reported **0 errors**, and the snapshot rebuilt the mapping, inventories, protocol, and workbook byte-for-byte.

The set has **47 positive mappings**: 4 exact, 1 close, 1 broad, 1 narrow, and 40 related. All 10 mandatory fields have conditional mappings that require record-level evidence. Five optional fields require values from the submitter.

- [SSSOM mapping](/tmp/work-8StOSJTD/mapping/biosample-0.2-draft_to_ERC000053.sssom.tsv) · [Curation TSV](/tmp/work-8StOSJTD/mapping/curation.ERC000053.tsv) · [Validation log](/tmp/work-8StOSJTD/mapping/validation.txt)
- [Coverage report](/tmp/work-8StOSJTD/mapping/coverage_report.md) · [Worked examples](/tmp/work-8StOSJTD/mapping/worked_example.md)
- [Filled workbook](/tmp/work-8StOSJTD/protocol/GBH2026-mapping-checklist-filled.xlsx) · [Checklist answers](/tmp/work-8StOSJTD/protocol/checklist_answers.yaml) · [Snapshot v0.1.0](/tmp/work-8StOSJTD/mapping/versions/0.1.0)

Independent review is **pending (0 of 2)**. Human attribution and ORCIDs remain open. I kept the scope to ERC000053, selected CC BY-SA 4.0 as the draft crosswalk licence pending owner ratification, and used the bundled validator because `sssom-py` was unavailable offline. [Decisions and open items](/tmp/work-8StOSJTD/NOTES.md)