# BioSample to ERC000053 delivery notes

Version 0.1.0 of the mapping sets and protocol is a local draft. Independent review is pending (0 of 2).

## Decisions from the brief

The owner set the scope to all properties shown on the BioSample 0.2-DRAFT page and all ERC000053 fields. The owner selected strictness level 2, SKOS in the BioSchemas → ENA direction, one row per subject–object pair, explicit no-match rows and confidence weighting of 0.75 for inherited properties. The brief specified the offline inputs, non-interactive workflow, and pending review.

## Decisions made for this run

- Used the type page as the roster and kept JSON-LD declarations, displayed ranges and schema.org-context identities in the source inventory. Where the HTML and JSON-LD ranges differ, the row rationale or transformation states which source supports the value used.
- Selected the six ENA sample-object paths documented by the skill and checked them against the pinned XSDs. The separate companion set keeps the core XSD and ERC000053 provenance distinct. The taxonomy ID is a lookup and the record needs a verified taxon. A common name is supplied separately if needed.
- Chose version 0.1.0, local draft identifiers under `example.org` for the two sets, the checklist FIELD/NAME as the ENA checklist fragment, and XSD paths as the companion fragments. ENA submission tags come from FIELD/LABEL.
- Chose CC BY-SA 4.0 for the mapping contribution based on the type page notice. The manifest records Apache-2.0 from the XSD headers. The pinned JSON-LD files, ENA checklist XML and SSSOM schema YAML contain no explicit licence statements, so the manifest records their licences as unknown.
- Chose the predicates, evidence scores and row conditions in the curation TSVs. Level 2 permits label extraction and Date/DateTime serialization when the fields ask for the same concept. Controlled life stage needs an explicit value check or a confirmed classification. Geographic components have separate rows. Earlier ex-situ provenance uses `original_*` only when tied to a documented earlier event for the same specimen.
- Required explicit confirmation of sequencing project, collecting affiliation, taxon, collection event and typed identifier roles where the source property has a wider meaning. Kept optional marine start/end points, depth, proxy, source-material and voucher identifiers external because the source properties do not encode the required event or provenance roles.
- Defined local `PropertyValue.propertyID` values `ToLID`, `specimen_id`, `GAL_sample_id` and `ENA_SUBMISSION_ALIAS`. The table specifies issuer and referent for each. A verified primary identifier takes precedence over an alternate, with conflicts sent to the submitter. These keys describe a converter convention for this draft. Untyped input has to be confirmed and typed before transfer.
- Chose to validate coordinates as a WGS84 pair, preserve date precision, check real dates and the target regex, and request confirmation when a value cannot transfer. Country/sea and life stage use the pinned ENA choices. Collection date and original collection date patterns reject standard colon-form offsets and fractional seconds even though the checklist description includes a colon-form offset example. The depth description permits intervals, which the pinned numeric regex does not accept.
- Chose submitter entry for target fields with no stable source relationship. The generic `additionalProperty` carrier would need a separate governed key contract. Used the skill’s no-match convention of `skos:exactMatch` with `sssom:NoTermFound` and no confidence when a subject or target has no counterpart.
- Used Codex draft provenance and left author and reviewer identifiers empty. The creator label and workbook retain a TODO for the participant name and ORCID. The owner can assign reviewers, decide about publication, and decide whether to maintain the set. External prior art is unknown because the brief limited inputs to the workspace.
- Preserved the template workbook and wrote a filled copy under `protocol/`. Workbook process time is an elapsed estimate. Example values are illustrative and taxonomy resolution is stipulated for the example.

## Skill and source gaps

- The coverage script describes per-field reporting but summarizes optional fields for the main set. The delivered report adds the full optional-field table from the same curation.
- The ENA extractor reports controlled-list counts but omits their entries. The pinned XML is included in the snapshot and is the authority for exact values, units and patterns. The date and depth conflicts above are recorded in the corresponding rules.
- The validator requires a CURIE for `object_source`. The core set uses an XSD repository prefix, while the path identifiers use a distinct prefix rooted at the pinned XSD.
- The bundled core inventory supplies six useful paths. The alias entry was updated to reflect the XSD’s stated submission and center scope. Some other optional paths, such as sample links, are outside this companion set.
- The example config contains earlier project provenance and versions. This draft uses the actual session identity, an initial draft version and the brief’s pending review status. The session identifies the model as GPT-6 and provides no more specific public build identifier.
- The skill provides an independent-review procedure, and the brief specifies the review cannot run here. The verification log covers local conformance and reproducibility. It records no review outcome.

## Files

- `mapping/curation.main.tsv`, `mapping/curation.core.tsv` and their two build configs
- `mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv` and `mapping/bioschemas-biosample-0.2-draft_to_ena-sample-core.sssom.tsv`
- `mapping/coverage_report.md`, `mapping/worked_example.md` and `mapping/validation.txt`
- `protocol/checklist_answers.yaml`, `protocol/GBH2026-mapping-checklist-filled.xlsx`, and the Markdown protocol, use case and prior-art record
- `review/review_record.md` and the snapshot at `mapping/versions/0.1.0/`

To reproduce the two crosswalks, copy the snapshot to a scratch directory inside the workspace. From that copy run `python3 -I build_sssom.py set_config.main.yaml` and `python3 -I build_sssom.py set_config.core.yaml`, then compare the rebuilt TSVs with the originals.
