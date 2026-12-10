# Run notes: calls made on the owner's behalf

This run followed the `sssom-crosswalk-mapping` skill end to end for BioSchemas **BioSample 0.2-DRAFT** ->
ENA **ERC000053**. The brief supplied the owner's answers; nobody could be asked during the run, so the calls
below are mine (the curator/agent), not the owner's. They are listed for the owner to confirm.

## What was produced

| File | What it is |
|---|---|
| `inventory/source_properties.tsv` | 60 source properties: 7 own BioSample + 53 inherited (BioChemEntity 5, Sample 37, Thing 11) |
| `inventory/target_fields.tsv` | 42 ERC000053 fields: 10 mandatory, 3 recommended, 29 optional |
| `mapping/curation.main.tsv` | 91 curation rows: 22 positive, 47 source no-match, 22 target external |
| `mapping/set_config.main.yaml` | set config, weighting x0.75, metadata, extension slots |
| `mapping/bioschemas-biosample-0.2-DRAFT_to_ena-ERC000053.sssom.tsv` | built SSSOM 1.0 set, 91 rows, version 0.1.0 |
| `mapping/worked_example.md` | one record, each value's target field or why it stays empty |
| `mapping/coverage_report.md` | per-target status, mandatory/recommended table, unmapped source list |
| `mapping/versions/0.1.0/` | snapshot of outputs and every input; rebuild is byte-identical |
| `protocol/checklist_answers.yaml` | GBH2026 checklist answers (passes `--check-only`) |
| `protocol/GBH2026-mapping-checklist-filled.xlsx` | filled workbook, read back and checked |
| `protocol/protocol.md` | protocol generated from the answers |
| `protocol/use_case.md`, `prior_art.md`, `conventions.md`, `owner_questions.md` | protocol documents |
| `review/review_record.md` | pending record, provisional (0 of 2) |
| `sources/manifest.tsv` | 23 pinned files, sha256 checked |

## The owner's answers (kept, not re-asked)

Strictness level 2; conditional rows **assert**; target scope ERC000053 only; inherited properties x 0.75; no
reviewers named; no licence chosen; no converter notes; sssom-py not installed and not to be installed.

## Calls I made

### C1. Interpreter

The default `python3` has no PyYAML; I used `/usr/bin/python3` (3.12.3, PyYAML 6.0.1) for every skill script, as
the skill's pre-flight says. Nothing was installed or downloaded.

### C2. Licence and set id

- Licence: none chosen by the owner. The set uses `https://w3id.org/sssom/license/unspecified`, the value sssom-py
  fills in; Pre-mapping C9 is `"no"` with a note. The owner decides the final licence.
- `mapping_set_id` is provisional:
  `https://w3id.org/gbh2026/mappings/bioschemas-biosample-0.2-draft_to_ena-erc000053`. It is not registered with
  w3id. The set comment says so.

### C3. Target scope and no second set

The brief bounds the target to ERC000053, so no second set was built for the ENA sample-object fields. The
no-match comments for `scientificName`, `taxonomicRange` and `studyID` say where those values live instead
(TAXON_ID/SCIENTIFIC_NAME, study accession). This is the brief's answer, recorded, not a new question.

### C4. Prior art

No human-made crosswalk was supplied and the run was offline. Pre-mapping C4 is `"unknown"` with the note that
ENA webin documentation and the BioSchemas specification are not crosswalks. No comparison with another crosswalk
was possible.

### C5. Target fields that stay external

23 of 42 target fields have no source property. Most are voucher/specimen/collection identifiers, sampling-event
start/end positions, lab and coordinator data, or measurements (elevation, depth). They are marked `external`
(the value has a known origin outside the source), not `gap`, because the comment names the origin: the submitter,
INSDC, the collection, the measurement system or the lab record. `specimen_voucher` (recommended) is external for
the same reason.

### C6. No key contract for identifiers

I did **not** write a `PropertyValue.propertyID` key contract for `identifier` / `alternateIdentifier`. Those
carriers identify the sample record; `specimen_id`, `tolid`, the vouchers, `bio_material` and
`culture_or_strain_id` identify the physical specimen, a linked object or a value issued by an outside register
(convention 6). Routing a record identifier to them would violate the "Linked items" rule. A ToLID contract is
possible in principle (the target names the issuer), but no source type label is published and data providers are
not known to use one; the conservative external treatment is designer's call D8. They stay external with the
carrier named.

### C7. `additionalProperty` is transport

It is a `PropertyValue` list with any key and any value. No key convention was written and it feeds no target; the
no-match row says why (convention 5, "Transport").

### C8. Event routing for `dateCollected` and `locationOfOrigin`

The target has ordinary and original collection variants. I asserted the ordinary rows and, under "assert", the
original rows too, with a routing rule: ordinary by default; original only when the record/submitter documents a
zoo, botanic-garden or culture-collection origin elsewhere; one value feeds one variant. This affects
`original_collection_date`, `original_geographic_location`, `original_geographic_location_latitude` and
`original_geographic_location_longitude`. It is designer's call D2 in `protocol/owner_questions.md`.

### C9. Component rows from `locationOfOrigin`

`locationOfOrigin` feeds seven target fields as components of a Place/geo value: country/sea, region and locality,
latitude, longitude (ordinary), and the original general/latitude/longitude variants. Latitude and longitude rows
are `joint` (one point supplies both). Country must match the 294-value INSDC list; the row is `narrowMatch` and
`conditional`. Free-text values that do not resolve are submitter work.

### C10. `anatomicalSystem` -> `organism_part`

`anatomicalStructure` is the clean exact row. I also asserted `anatomicalSystem` as a narrow conditional row
(a system is a larger anatomical unit than a part), base 0.55. Designer's call D1.

### C11. `collector` -> `collecting_institution`

`collected_by` takes the collector itself. `collecting_institution` takes the collector's institution: an
Organization collector's name, or a Person's `affiliation` name; the target's address part must be supplied or
confirmed. Narrow, base 0.60, weighted to 0.45. Designer's call D3.

### C12. `collectionMethod` -> `sample_collection_method`

The source covers "conditions and methods"; the target asks for the method only. I narrowed the predicate and made
the row conditional on the value being a method (base 0.65). Designer's call D4.

### C13. Generic relation rows

Under "assert", `isRelatedTo` -> `relationship`, `isRelatedTo` -> `sample_symbiont_of` and `isPartOf` ->
`sample_derived_from` are narrow conditional rows (base 0.55), each requiring the record or submitter to state the
relation kind and, for the two sample references, an INSDC accession. `sample_same_as` stays external because
`sameAs` identifies the same item, not another equivalent sample. Designer's call D5.

### C14. `project_name` alternatives

`studyTitle` (same-concept text, base 0.78) takes precedence over `project.name` (component, base 0.70). Both are
`alternative` rows for the same target. ENA treats a study as the submission project; designer's call D6.

### C15. Review and provenance

No reviewer was named and no review happened, so:

- the set stays `semapv:UnspecifiedMatching` with empty `author_id`/`reviewer_id`;
- `review/review_record.md` is **provisional (0 of 2)**;
- the Review, Hosting and Maintenance sheets are `deferred` with notes;
- `--promote` was not run (it needs two real people and ORCIDs).

The validator's expected warnings are left visible: `creator_label` contains TODO and RDA FAIR minimum metadata
warns about a missing author and reviewer. These are honest placeholders until a person signs.

### C16. Checklist answers that are not owner answers

C6 "to be determined later" (maintenance), C7 "Locally" (hosting), C11 "not applicable" (protocol sharing),
C20 "human-in-the-loop" and the Mapping sheet's time estimate are my calls from the hackathon context. They are
marked as such in the notes column of the workbook where a note is allowed.

## Anything unclear or missing in the skill

1. **Python pre-flight and `-I`.** The skill says to use another local interpreter if PyYAML is missing; that
   worked, but the quick-start command `python3 -I -c "import yaml"` fails in this environment while `/usr/bin/python3`
   succeeds. A note that the interpreter choice should be carried through every command (not just the check) would
   help.
2. **Ordinary vs original event variants.** The rubric gives the loan "previous loan" example for earlier events,
   but not a case where a target has an ordinary and an "original" field driven by *specimen provenance* rather
   than a repeated event. I treated the zoo/garden origin as the earlier/other event and asserted it under
   "assert"; the rubric could say whether a provenance condition counts as an event selector.
3. **External vs gap for voucher/specimen identifiers.** The disposition definitions are clear, but a target that
   asks for "the physical specimen's identifier" while the source has a generic record identifier could be read as
   `external` (the collection supplies it) or `gap` (the source has a candidate the owner did not assert). I chose
   `external` and named the carrier, following "a target field with a named source candidate that the owner chose
   not to assert is external". A worked example of this exact case would remove the ambiguity.
4. **Component vs whole value for `Place`.** The target splits a Place into country, region/locality and
   coordinates. The rubric's component examples are prices and versions; it does not show a structured Place split
   across four target fields. I treated each part as a component (`narrowMatch`) and the two coordinates as `joint`.
   A short example would confirm the cardinality/combination reading.
5. **Workbook column duplication.** The checklist dump shows the answer cells and the question text; the notes
   column is shared by several Top sheet cells, so one row's G cell concatenates D/E/F notes. That is documented and
   worked, but it is easy to mis-key a note to the answer cell rather than the notes cell.
6. **Snapshot extras.** The skill says to add every project document a row cites; it does not say whether the filled
   workbook and generated `protocol.md` should be snapshotted too. I snapshotted the answer YAML and the protocol
   documents, not the generated workbook (an output, not an input).

## Reproducibility check

A copy of `mapping/versions/0.1.0` was rebuilt from its own `set_config.main.yaml`; the SSSOM output was
**byte-identical** (`cmp`) to the snapshot. `validate_sssom.py` exits 0 with 0 conformance errors (3 expected
warnings: TODO creator label, missing author, missing reviewer). `manifest.py check sources/manifest.tsv` passes.
The workbook was regenerated from the answers and read back cell by cell.
