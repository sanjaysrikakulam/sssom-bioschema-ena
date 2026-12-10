Built the **BioSchemas BioSample 0.2-DRAFT → ENA ERC000053** crosswalk and filled the GBH2026 checklist workbook. The offline validator reported **0 errors**. The versioned snapshot rebuilt a byte-identical SSSOM TSV, and all 81 workbook answers and their notes passed read-back.

- [SSSOM mapping](/tmp/work-zgmeSYSP/mapping/biosample-0.2-draft_to_erc000053.sssom.tsv) · [Curation TSV](/tmp/work-zgmeSYSP/mapping/curation.main.tsv) · [Validation log](/tmp/work-zgmeSYSP/mapping/validation.log)
- [Filled workbook](/tmp/work-zgmeSYSP/protocol/GBH2026-mapping-checklist-filled.xlsx) · [Checklist answers](/tmp/work-zgmeSYSP/protocol/checklist_answers.yaml) · [Protocol](/tmp/work-zgmeSYSP/protocol/protocol.md)
- [Coverage report](/tmp/work-zgmeSYSP/mapping/coverage_report.md) · [Worked example](/tmp/work-zgmeSYSP/mapping/worked_example.md) · [Decisions and tool limitations](/tmp/work-zgmeSYSP/NOTES.md)

The mapping decides all **60 source properties and 42 target fields**. Its 51 positive rows comprise 43 `narrowMatch`, 3 `exactMatch`, 3 `broadMatch`, 1 `closeMatch`, and 1 `relatedMatch`.

All **10 mandatory fields are conditional**. Those are organism part, lifestage, project name, collected by, collection date, region and locality, habitat, sex, country and/or sea, and collecting institution. A source record can still leave a mandatory value empty, as the worked example shows for collecting institution. The optional `depth` field requires an external site measurement.

**Version 0.1.0 is provisional, with 0 of 2 independent human reviews.** The mapping licence is unspecified, the set identifier is provisional, and human participant names and ORCIDs remain pending. The notes document the event-routing rules and provisional identifier conventions used in this draft. [Review record](/tmp/work-zgmeSYSP/review/review_record.md)