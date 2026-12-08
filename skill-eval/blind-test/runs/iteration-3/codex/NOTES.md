# Decisions and limits

## Calls made during the run

- Delivered one checklist crosswalk. The brief defined the target as ERC000053, so the XSDs serve as evidence for where taxonomy, title, description and sample links belong in a full submission. The source property roster follows the supplied BioSample page, with declared JSON-LD IDs and ranges retained alongside page and markup evidence.
- Assigned version 0.1.0 to both the mapping and protocol. Used an unregistered example.org set IRI and minted local ERC000053 fragment identifiers from the XML field names. The XML labels carry the attribute tags.
- Chose CC BY-SA 4.0 for the newly authored mapping material, following the license shown on the supplied BioSchemas type page. The source manifest records the XSDs' embedded Apache 2.0 notices and the HTML page's license. The separate JSON-LD, checklist XML and SSSOM schema license terms remain TODO because their supplied files carry no explicit license notice. The use-case owner can verify those terms before public redistribution.
- Used the rubric's evidence bands for base confidence and kept all positive rows conditional. Conflicting single values, unresolved references and unverified event or role assignments go to the submitter. Original-collection rows require evidence of a separate earlier collection of the same specimen. Generic source locations cannot populate marine start or end coordinates without boundary evidence. Each coordinate pair is joint.
- Used selectors grounded in the supplied checklist for the issued ToLID and ENA accessions, with submitter verification of the issuer, referent or registration. For ToLID, prefer a verified primary identifier and use a verified alternate when the primary supplies none. Conflicting verified values need resolution. Generic property bags and undocumented role or identifier conventions remain external.
- Treated all unmatched checklist fields as external because their descriptions identify information a submitter can supply. The example uses fictional sample and collector records. Prior art status is unknown outside the supplied offline materials.
- Prepared local delivery and left hosting, public feedback and maintenance decisions with the use-case owner. Review is pending and provisional (0 of 2), as directed. The use-case owner must supply the human participant name, institution if applicable, and ORCID. Author and reviewer identifiers remain absent pending human curation and review.

## Skill and source details

- The workflow's references to validating “both sets” are applicable when a second target set is in scope. This brief bounds the target to one checklist.
- The checklist filler uses Python's standard library and PyYAML. Its dropdowns accept a documented `deferred` value for later phases. The original workbook is retained, and the filled copy sits under `protocol/`.
- The skill report script lists mandatory and recommended fields individually and summarizes optional fields by count. The delivered report includes an additional optional-field table so all 42 fields can be inspected individually.
- The ENA date descriptions show a signed ISO offset such as `+00:00`, but the supplied regex rejects a colon-delimited offset. Conditional rules apply the pinned regex and allow lossless conversion to UTC. The depth description permits intervals, while the supplied numeric regex does not match them. Depth remains submitter-supplied.
- The skill's snapshot script includes the build inputs and allows extra files to be copied by basename. This snapshot includes the raw sources, source manifest, workbooks, verification log and scripts needed for rebuilding the TSV and workbook. The Codex build identifier and a declared release version for the skill scripts were unavailable, so their identities are recorded by name and the snapshot hashes the shipped scripts.
- The validator reported zero errors and three warnings for pending creator attribution, author and reviewer. The validator checks SSSOM and project structure. The worked examples exercise the source and target constraints offline and remain illustrative until independent review.

## Rebuild the snapshot

From a disposable copy of `mapping/versions/0.1.0/`, run:

```bash
sha256sum -c SHA256SUMS
python3 -I manifest.py check manifest.tsv
python3 -I build_sssom.py set_config.ERC000053.yaml
python3 -I validate_sssom.py biosample-0.2-draft_to_ERC000053.sssom.tsv --config set_config.ERC000053.yaml
python3 -I fill_checklist.py --template GBH2026-mapping-checklist.xlsx --answers checklist_answers.yaml --cells checklist_cells.yaml --xlsx-out GBH2026-mapping-checklist-filled.xlsx --md-out protocol.md
```
