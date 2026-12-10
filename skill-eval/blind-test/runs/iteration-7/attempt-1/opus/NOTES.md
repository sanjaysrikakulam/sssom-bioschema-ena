# NOTES: BioSchemas BioSample 0.2-DRAFT → ENA ERC000053 (run of 2026-12-10)

Done by an AI agent (Claude Code, model Claude Opus 5.5) with the `sssom-crosswalk-mapping` skill. Offline, no
downloads, no questions answered. Everything below that is not in "The owner's answers" of BRIEF.md is **my call**.

## Outputs
| What | Where |
|---|---|
| Curation table (source of truth for the build) | `mapping/curation.main.tsv` (96 rows); written with the editing aid `tools/write_curation.py` |
| Set config | `mapping/set_config.main.yaml` |
| SSSOM set | `mapping/bioschemas-biosample-0.2_to_ena-erc000053.sssom.tsv` |
| Validator run (0 errors, 3 expected warnings) | `mapping/validation_report.txt` |
| Coverage report, worked example | `mapping/coverage_report.md`, `mapping/worked_example.md` |
| Snapshot 0.1.0 (rebuilds byte-identical, checked with `cmp`) | `mapping/versions/0.1.0/` |
| Inventories | `inventory/source_properties.tsv` (60), `inventory/target_fields.tsv` (42) |
| Source manifest (23 files, sha256 OK) | `sources/manifest.tsv` |
| Protocol | `protocol/use_case.md`, `prior_art.md`, `decisions.md`, `conventions.md`, `owner_questions.md`, `protocol.md` |
| Checklist answers / filled workbook | `protocol/checklist_answers.yaml`, `protocol/GBH2026-mapping-checklist-filled.xlsx` |
| Review record | `review/review_record.md` (pending, provisional 0 of 2) |

Result: 56 positive rows (narrowMatch 49, exactMatch 4, broadMatch 2, closeMatch 1), 38 source properties with no
target, 2 target fields with no source (`depth`, `symbiont`: both optional, `gap`). All 10 mandatory fields and 3
recommended fields have at least one candidate row, but none is `direct`. All are conditional, and the country
field is a lookup. Inherited rows are weighted × 0.75.

## Calls I made on the owner's behalf
Detailed, with options and recommendations, in `protocol/owner_questions.md` (Q1–Q12). In short:
1. **Licence**: none chosen (`https://w3id.org/sssom/license/unspecified`, Pre-mapping C9 `no`).
2. **mapping_set_id**: a provisional, unregistered w3id IRI. **Target CURIEs** `ERC000053:<field>`: minted by
   this project (fields have no IRIs).
3. **Event routing (Q1)**: `locationOfOrigin`/`dateCollected` go to the ordinary collection fields by default and
   to the `original_…` fields only when an earlier zoo/garden/culture origin is documented.
4. **`locationCreated`/`dateCreated` as fallbacks** for the ordinary fields, with submitter confirmation (Q2).
5. **Project conventions C1–C6** (`protocol/conventions.md`), all mine, because the owner chose "assert". They cover
   identifier labels (`tolid`, `specimen_id`, `gal_sample_id`, `specimen_voucher`), linked-item identifiers, relation
   kinds for `isRelatedTo`/`isPartOf`, role confirmation for `contributor`/`maintainer`, event routing and
   coordinate pairing. Rows that rest on them are scored 0.50–0.60.
6. **`sample same as` only from `sameAs`**, never from the record's own INSDC accession (Q6).
7. **Predicate calls**: `organism part` broadMatch; `lifestage` closeMatch; `sample collection method`
   narrowMatch; `cellType → culture_or_strain_id` asserted at 0.50 (Q8, Q9, Q11).
8. **`depth`, `symbiont` as `gap`** rather than `external` (submitter) (Q10).
9. **Checklist**: Pre-mapping C6 `to be determined later`, C7 `Locally` (fact: only local files), C20 `other`
   (AI-drafted, human-in-the-loop planned), C13/C15 `yes`; hosting, maintenance and review cells `deferred` with notes;
   people `TODO` (never invented).
10. **Source licences**: recorded only where the file states one (Bioschemas page CC-BY-SA-4.0, ENA XSDs
   Apache-2.0). The others stay `TODO` in `sources/manifest.tsv`.
11. **Prior art**: `unknown` (offline, nothing supplied).

## Open TODOs for a person
- Participant name, institution, ORCID (workbook Top sheet, Mapping C6, set `creator_label`).
- Two reviewers. A human curator must check every row before `build_sssom.py --promote`.
- Licence of the set; hosting; maintenance; registration of `mapping_set_id`.
- Licences of 21 pinned sources (`TODO` in the manifest).
- Run sssom-py (`sssom validate`) once installing it is allowed. Only `validate_sssom.py` was run.

## Missing evidence (definitions not pinned)
Not supplied: BioSchemas `Phenotype` (range of `associatedPhenotype`), schema.org `TaxonName` (on the page for
`scientificName` but not in the JSON-LD), `Grant`, `MedicalCondition`, `CreativeWork`, `ImageObject`,
`Enumeration`, `Action`, `Event`. None of them leads to a candidate ERC000053 field, so no row depends on them. The
INSDC namespace URLs used in C2 (BioSamples, identifiers.org, ENA browser) and the ISO 3166 → INSDC country table
are not pinned either. Rows that use them say so.

## Source observations
- The type page shows the hierarchy "Thing > Sample > BioSample", but lists a "Properties from BioChemEntity" group.
  The JSON-LD declares `rdfs:subClassOf` both `Sample` and `schema:BioChemEntity`. I kept the page roster (60).
- Identity forms differ: BioSample terms are declared under `https://discovery.biothings.io/…`, Sample terms under
  `http://…` (JSON-LD), and real markup with the schema.org context expands everything to `http://schema.org/…`. Kept
  as declared. The builder writes identity/range notes into the row comments.
- schema.org `AnatomicalStructure` is defined as "Any part of the human body", which fits non-human BioSamples badly.

## Things in the skill that were unclear or missing
1. **`external` vs `gap`.** SKILL.md says external means "a known origin outside the source, e.g. the submitter or
   another system". Almost any unmapped field could then be `external` (submitter), which hides gaps. The rubric's
   examples use named systems. I used `gap` where no named system records the value (Q10). A sentence on whether
   "the submitter" alone qualifies would help.
2. **Checklist C20 (manual/automated)** has no value for "AI-drafted, human review pending". I used `other` + note.
   **C7 (hosting type)** does not say whether it is a plan or a fact. I answered the fact (`Locally`).
3. **Snapshot vs. workbook order.** Phase 3 snapshots before phase 5 generates the workbook, so the filled
   workbook is never in a snapshot. It is unclear whether it should be (I did not add it; the answers YAML is in).
4. **Mapping C8 "time taken"** gives no guidance for an AI run. I wrote "one agent session" and did not invent hours.
5. **Range types only on the page** (`TaxonName` for `scientificName`): the skill says to "follow" them in phase
   3, but gives no route when that type's definition is not supplied and the property is out of target scope anyway.
   I recorded it as missing evidence.
6. **Relation properties with identical definitions** (`isRelatedTo`, `hasPart`, `isPartOf` share one
   description). The rubric's "a property whose name gives the purpose counts as dedicated" helped, but it is not
   clear whether the name alone may establish part-of semantics strongly enough for a derivation row. I asserted
   `isPartOf → sample derived from` at 0.50 with a confirmation.
7. **Same-object identifiers.** The rubric's "Linked items" rule bars the record's own identifiers from fields
   identifying another object. "Sample same as" is borderline, because the equivalent sample may be this one (Q6).
   An explicit example would help.
8. The licence column of `manifest.py` has no guidance on SPDX vs. free text. I used SPDX ids.
9. Minor: the skill says to record the strictness level "in the note to Pre-mapping C18". Done; the C18 dropdown
   itself has no level values.
