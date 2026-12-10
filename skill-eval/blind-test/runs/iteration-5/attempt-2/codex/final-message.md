Built and verified the BioSample 0.2-DRAFT → ENA ERC000053 crosswalk. It records a decision for all **60 source properties** and **42 target fields**. All **10 mandatory ENA fields** have conditional mappings. Depth requires submitter input.

The crosswalk has 50 positive mappings: 6 exact, 41 narrow, 2 broad, and 1 close. The bundled SSSOM 1.0 validator reported **zero errors**, the versioned snapshot rebuilt byte-for-byte, and all 81 workbook answers were verified against the filled workbook.

- [SSSOM crosswalk](/tmp/work-oCyI5onW/mapping/biosample-0.2-draft_to_erc000053.sssom.tsv) · [Curation TSV](/tmp/work-oCyI5onW/mapping/curation.erc000053.tsv) · [Validation log](/tmp/work-oCyI5onW/mapping/validation.txt)
- [Filled GBH2026 workbook](/tmp/work-oCyI5onW/protocol/GBH2026-mapping-checklist-filled.xlsx) · [Checklist answers](/tmp/work-oCyI5onW/protocol/checklist_answers.yaml)
- [Coverage report](/tmp/work-oCyI5onW/mapping/coverage_report.md) · [Worked examples](/tmp/work-oCyI5onW/mapping/worked_example.md) · [Versioned snapshot](/tmp/work-oCyI5onW/mapping/versions/0.1.0)
- [Curator decisions and open items](/tmp/work-oCyI5onW/NOTES.md)

Independent review is pending (**0 of 2**). The participant name and ORCID remain open, and the provisional CC BY-SA 4.0 licence awaits owner confirmation. The reference `sssom-py` validator was unavailable in the offline environment.