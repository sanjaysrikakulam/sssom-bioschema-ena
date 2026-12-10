Built the [BioSample → ERC000056 crosswalk](/tmp/work-ehWXrjVH/mapping/biosample_to_ERC000056.sssom.tsv) and filled the [GBH2026 checklist workbook](/tmp/work-ehWXrjVH/protocol/GBH2026-filled.xlsx). The bundled validator reported **0 errors**. The source manifest passed verification, the workbook passed read-back, and the version 0.1.0 snapshot rebuilt byte-for-byte.

The crosswalk covers all **60 source properties** and **273 target fields**. It records 75 positive mappings: 4 `exactMatch` and 71 `narrowMatch`. These supply 62 distinct target fields. The remaining 211 require information outside the source record.

| Mandatory target field | Status | Source |
|---|---|---|
| Collection date | Conditional `exactMatch` | `dateCollected` supplies the collection date when representable in ENA’s accepted format. |
| Geographic location (country and/or sea) | Conditional `narrowMatch` | `locationOfOrigin` must identify a country or sea that can be aligned to the checklist’s permitted names. |

**Human review is provisional (0 of 2).** The three validation warnings concern the participant placeholder and missing author and reviewer metadata. Participant name, institution and ORCID remain open. I used an unspecified mapping licence and a provisional identifier. [Review record](/tmp/work-ehWXrjVH/review/review_record.md) · [Decisions and evidence limits](/tmp/work-ehWXrjVH/NOTES.md)

[Curation TSV](/tmp/work-ehWXrjVH/mapping/curation.main.tsv) · [Coverage report](/tmp/work-ehWXrjVH/mapping/coverage_report.md) · [Validation output](/tmp/work-ehWXrjVH/mapping/validation.txt) · [Checklist answers](/tmp/work-ehWXrjVH/protocol/checklist_answers.yaml) · [Worked example](/tmp/work-ehWXrjVH/mapping/worked_example.md)