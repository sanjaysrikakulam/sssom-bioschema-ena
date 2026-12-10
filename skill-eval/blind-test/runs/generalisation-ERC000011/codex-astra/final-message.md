Built the [BioSample 0.2-DRAFT → ERC000011 crosswalk](/tmp/work-1PjhBR1U/mapping/biosample_to_erc000011.sssom.tsv) and filled the [GBH2026 checklist workbook](/tmp/work-1PjhBR1U/protocol/GBH2026-mapping-checklist-filled.xlsx). The local validator reported **0 errors and 3 provenance warnings**. The source manifest passed, the snapshot rebuilt byte-for-byte, and all 81 workbook answers matched the saved answers.

The crosswalk accounts for all 60 source properties and 30 target fields. Its 46 positive mappings comprise 3 `exactMatch`, 3 `broadMatch`, and 40 `narrowMatch` assertions. Both mandatory fields have **conditional** coverage:

| Mandatory ENA field | BioSample source | Required evidence |
|---|---|---|
| Collection date | `dateCollected` | The specimen’s collection date in a representation ENA accepts |
| Geographic location (country and/or sea) | `locationOfOrigin` | An explicit country or sea that can be represented by a listed ENA name |

`germline` is the only target field requiring external input. The submitting laboratory must establish it. Forty source properties have no checklist counterpart.

**Review remains provisional (0 of 2 human assessments).** Participant name, institution and ORCID remain open. I left the licence unspecified and the set identifier provisional. [NOTES.md](/tmp/work-1PjhBR1U/NOTES.md) records those decisions, the semantic conventions and the limits of the offline evidence.

[Curated rows](/tmp/work-1PjhBR1U/mapping/curation.main.tsv) · [Coverage report](/tmp/work-1PjhBR1U/mapping/coverage_report.md) · [Validation output](/tmp/work-1PjhBR1U/mapping/validation.txt) · [Checklist answers](/tmp/work-1PjhBR1U/protocol/checklist_answers.yaml)