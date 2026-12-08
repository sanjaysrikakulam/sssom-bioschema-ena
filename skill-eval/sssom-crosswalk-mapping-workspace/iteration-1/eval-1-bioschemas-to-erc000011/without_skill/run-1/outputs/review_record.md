# Review record (self-check): BioSchemas BioSample 0.2-DRAFT -> ENA ERC000011

| item | value |
|---|---|
| File reviewed | `bioschemas_biosample_to_ena_erc000011.sssom.tsv`, mapping_set_version 0.1.0, 12 rows |
| Protocol reviewed | `pre_mapping_answers.tsv` + SSSOM YAML header + `mapping_decisions.yaml` |
| Reviewer | The AI agent that produced the mapping. This is not independent. The GBH2026 framework needs at least 2 independent reviewers, and none has reviewed it yet. |
| Date | 2026-12-08 |
| Review inputs | the pinned files in `inputs/` (sha256 in `inventory_provenance.tsv`), `source_inventory.tsv`, `target_inventory.tsv`, `coverage_report.md`, `validation_report.txt` |

## Method
1. Machine checks: `scripts/validate_sssom.py` re-parses the raw JSON-LD, HTML and XML. It checks SSSOM shape, CURIEs, enums, cardinality and labels, and confirms that every in-scope property and every mandatory field has a row. Result: PASS. I also ran it on 10 deliberately broken copies, and every one FAILED as it should (see `validation_report.txt`).
2. Row-by-row reading: I compared each source definition with the target definition and checked the SKOS direction. `A skos:broadMatch B` means B is broader. `A skos:narrowMatch B` means B is narrower.
3. Rejected candidates: I looked for an ERC000011 field that could fit each unmapped property and wrote the rejected fields into the row comments.

## Row-by-row findings
| # | mapping | self-check verdict |
|---|---|---|
| 1 | scientificName -> NoTermFound | Correct for the checklist. host_scientific_name and lab_host name a host, not the sampled organism. **Use-case gap:** ENA needs the organism (SCIENTIFIC_NAME + TAXON_ID) in the sample XML outside the checklist, so a converter must handle it separately. |
| 2 | sex exactMatch sex | OK. Same definition. Only the value form differs: send the term label as text. |
| 3 | developmentalStage closeMatch dev_stage | OK. Not exact, because the source also allows an age as QuantitativeValue. |
| 4 | anatomicalStructure closeMatch tissue_type | **Judgement call.** By the definitions alone, skos:narrowMatch is defensible, because the source covers organs as well as tissues. closeMatch was chosen because tissue_type is ERC000011's only anatomical-part field and is used for organs in practice. Reviewers should decide. |
| 5 | dateCollected exactMatch collection_date | OK. ISO 8601 values pass the regex. The field is mandatory, so a missing-value term is needed when there is no date. |
| 6 | collector exactMatch collected_by | OK at concept level. Person/Organization objects become a name string. |
| 7-9 | locationOfOrigin narrowMatch country/sea, region+locality, lat_lon | **Judgement call.** This is a facet split (1:n, one row each, as the framework requires). Using narrowMatch for a part of a location value is a little loose. The alternative would be relatedMatch. The country row needs normalisation to the INSDC list (294 values) and covers a mandatory field. |
| 10 | environmentalSystem broadMatch isolation_source | OK. The direction is right: isolation_source (physical, environmental or geographic source) is broader than the habitat/ecosystem. |
| 11 | identifier -> NoTermFound | **Judgement call.** A reviewer may prefer `skos:relatedMatch bio_material` (or specimen_voucher) for biobank-held samples. Rejected because schema:identifier identifies the sample record, while those fields identify the source material in a typed `inst:coll:id` form. |
| 12 | name -> NoTermFound | Correct for the checklist. ENA takes the sample alias and TITLE outside the checklist. |

## Other issues found (none blocking)
- **Namespace inconsistency in the source:** the BioSample JSON-LD uses `https://discovery.biothings.io/ns/bioschemastypesdrafts/`, while the Sample JSON-LD uses `http://...`. The SSSOM file uses https throughout, which is noted in the header comment. If the hosted IRIs settle on http, the curie_map needs updating.
- **HTML vs JSON-LD range differences:** for scientificName, the HTML adds TaxonName. For environmentalSystem, the HTML lists Text only, while the JSON-LD lists Text, URL and DefinedTerm. Neither changes a mapping. Both are recorded in `source_inventory.tsv`.
- **Locally minted target IRIs:** `erc000011:<NAME>` expands to `https://www.ebi.ac.uk/ena/browser/view/ERC000011#<NAME>`. This is not an official ENA identifier.
- **Justification:** `semapv:ManualMappingCuration` is used, but an AI agent did the curation. A human curator should confirm each row and add creator_id/reviewer_id, or the justification should be changed.
- **License:** CC0 is a placeholder. The BioSchemas page is CC BY-SA, so check whether share-alike applies (pre-mapping C9).
- **Unmapped-row convention:** NoTermFound rows use `skos:exactMatch`, which reads as "no exact match found". Each comment adds that no close candidate exists either.

## Review sheet answers (GBH2026 workbook, sheet "Review")
| cell | item | answer | note |
|---|---|---|---|
| C2 | 1st output file | bioschemas_biosample_to_ena_erc000011.sssom.tsv v0.1.0 | |
| C3 | People | (none independent) | self-check by the producing agent only |
| C4 | date | 2026-12-08 | |
| C5 | is the mapping in the agreed format | yes | SSSOM/TSV, validator PASS |
| C6 | were all concepts mappable | no | 3 of 10 (scientificName, identifier, name) have no ERC000011 field. Both mandatory fields are mapped. |
| C7 | were all mappings accurate | other | no errors found by self-check; 3 judgement calls (rows 4, 7-9, 11) left for reviewers |
| C8 | is the use case addressable | yes | for the checklist part. The organism and alias must come from outside the checklist. |
| C9 | feedback loop | (not selected) | Needs 2 independent reviewers. Self-check recommendation: "if yes -> hosting" if reviewers accept rows 4, 7-9 and 11 as they stand. Otherwise "minor changes -> update protocol, re-enter mapping". |

## Self-check decision
I found no blocking issues, and the file is ready for independent review. It is **not validated** in the GBH2026 sense until two independent reviewers have reviewed it.
