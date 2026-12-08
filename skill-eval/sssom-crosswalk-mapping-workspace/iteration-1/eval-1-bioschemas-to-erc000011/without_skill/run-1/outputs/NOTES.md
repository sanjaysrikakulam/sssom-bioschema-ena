# NOTES: what was done (no skill used)

## Outputs
| file | what |
|---|---|
| `bioschemas_biosample_to_ena_erc000011.sssom.tsv` | SSSOM/TSV with YAML header. 12 rows: 7 properties mapped (locationOfOrigin split into 3 rows) and 3 explicitly unmapped as `sssom:NoTermFound` |
| `mapping_decisions.yaml` | the curated decisions (predicate, confidence, rationale, rejected candidates). This is the only hand-written input to the build |
| `source_inventory.tsv` | 61 BioSample properties (10 in scope). Each row gives its IRI, origin (BioSample / Sample / schema:Thing), definition, JSON-LD and HTML ranges, and any discrepancies |
| `target_inventory.tsv` | all 30 ERC000011 fields with group, mandatory/optional, type and constraint (2 mandatory) |
| `inventory_provenance.tsv` | sha256 of the 4 parsed input files (they match `inputs/SHA256SUMS`) |
| `coverage_report.md` | mandatory fields: 2/2 mapped. In-scope properties: 10/10 mapped or explicitly unmapped |
| `pre_mapping_answers.tsv` | the "Pre-mapping" sheet (C3-C22) and "Mapping" sheet (C3-C9) answers, drop-down values checked against the workbook's own data validations, each tagged with its status (stated by user, derived, or PROPOSED) |
| `review_record.md` | self-check review, row-by-row verdicts, and the "Review" sheet answers |
| `validation_report.txt` | validator output, a builder determinism check and 10 negative controls |
| `scripts/` | `dump_xlsx.py` (stdlib xlsx reader), `extract_inventories.py`, `build_sssom.py`, `validate_sssom.py` |

Rebuild: `python3 -I scripts/extract_inventories.py ../../../../inputs .` then `python3 -I scripts/build_sssom.py .`, then `python3 -I scripts/validate_sssom.py bioschemas_biosample_to_ena_erc000011.sssom.tsv <inputs>`, all run from `outputs/`.

## Steps
1. Verified the input checksums. Read the narrative guide and dumped the xlsx with a stdlib zip/XML reader, including its drop-down lists (data validations), because openpyxl was not available.
2. Inventories: parsed the HTML spec table, both JSON-LD files and the checklist XML. `identifier` and `name` appear only in the HTML table (inherited from schema:Thing), so they are given `schema:` IRIs.
3. Decisions: read each in-scope definition against all 30 field definitions and wrote them to the YAML file. A deterministic builder then fills labels and types from the inventories and computes mapping_cardinality.
4. Validation: wrote my own SSSOM 1.0 shape and coverage validator (sssom-py was not installed). It re-derives the coverage rules from the raw inputs, not from my inventories. I saw it fail on 10 broken copies before trusting its PASS.
5. Wrote the pre-mapping answers and the self-check review.

## What was hard
- **The ERC000011 checklist has no fields for organism, sample name or identifier.** Those live in the ENA sample XML outside the checklist. That meant leaving `scientificName`, `name` and `identifier` unmapped, and resisting tempting false friends: host_scientific_name, bio_material and specimen_voucher. The use-case gap is flagged.
- **Choosing SKOS predicates where the source is wider than the target.** These were anatomicalStructure vs tissue_type, developmentalStage (which allows an age) vs dev_stage, and the 1:n split of locationOfOrigin into country, locality and lat_lon. I left these as judgement calls for the reviewers.
- **Identifiers:** the source namespace differs between files (https vs http). ENA checklist fields have no IRIs, so I minted `erc000011:` IRIs. The mapping_set_id is an example.org placeholder because no hosting location has been decided.
- **Process items the inputs cannot answer:** license, hosting, the use-case URI, ORCIDs, and the 2 independent reviewers the framework requires. These are marked PROPOSED or pending, not invented.
- **Reading the xlsx without openpyxl:** a shared-strings and data-validation parser was needed to get the drop-down options.
- Python's stdlib XML parser was used on the pinned, checksum-verified XML (defusedxml was not available). No DTD or entities are present.

Roughly 25 tool calls were used, so there is no REMAINING.md.
