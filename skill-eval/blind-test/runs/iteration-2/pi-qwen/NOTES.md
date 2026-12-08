# NOTES.md — curator's calls and open issues

This run is non-interactive (per BRIEF.md): nobody could be asked. The owner's decisions are recorded as
theirs in `protocol/use_case.md` and the set configs (scope, level 2, SKOS direction/format, weighting
× 0.75 for inherited properties). Everything below is **my call** on the owner's behalf, or a place where
the skill was unclear or missing. The owner should check each item.

## Calls I made for the owner

1. **Second mapping set (sample object).** The owner scoped the target to "all ERC000053 fields", but the
   use case is "turn BioSchemas markup of a sample into an ENA sample submission". An ENA sample
   submission is not only checklist attributes: the sample object carries TAXON_ID (required by
   SRA.sample.xsd), SCIENTIFIC_NAME, COMMON_NAME, TITLE, DESCRIPTION and @alias. I built a second set
   (`mapping/set_config.core.yaml`, `mapping/curation.core.tsv`,
   `mapping/bioschemas-biosample-0.2-draft_to_ena-sample-object.sssom.tsv`) covering those 6 fields,
   derived from the pinned XSDs (requiredness from the XSD: `SAMPLE_NAME` and `TAXON_ID` required, the
   rest optional). If the owner wants the checklist alone, set B can be dropped; set A is untouched.
   Recorded in `protocol/use_case.md` (Scope).
2. **Licence: CC-BY-4.0** for both mapping sets. The BioSchemas type page is CC-BY-SA (footer, version
   unstated); the BioSchemas specifications repo and the ENA checklist licence are not verifiable
   offline (manifest notes). CC-BY-4.0 is the common mapping-community default; the owner may choose
   otherwise (checklist C10/Hosting C3 then follow).
3. **`mapping_set_id`.** No identifier is registered; I minted provisional w3ids
   (`https://w3id.org/gbh2026/bioschemas-biosample-0.2-draft_to_ena-erc000053` and
   `https://w3id.org/gbh2026/bioschemas-biosample-0.2-draft_to_ena-sample-object`) and said in each set's
   comment (7) that they are provisional and unregistered.
4. **Target CURIE prefix `ERC000053`** → `https://www.ebi.ac.uk/ena/browser/view/ERC000053#`, local part =
   the checklist field NAME. The checklist declares no per-term IRIs, so these are minted by this project
   (set comment (3)). `ENA_ERC000053.xml`'s checklist id `ERC000053` is used for `object_source`
   (`ERC000053:CHECKLIST_SET`).
5. **`ENASAMPLEXSD` prefix** → `SRA.sample#` (a project-minted placeholder for the SRA sample XML
   namespace, which the XSD does not declare a real one for — its `targetNamespace` is only `SRA.common`;
   the sample schema imports it). Local parts are element paths (`SAMPLE/SAMPLE_NAME/TAXON_ID`,
   `SAMPLE/@alias`).
6. **Subject identifiers.** I kept the IRIs the sources declare: BioSample's 7 own properties under the
   declared draft namespace `https://discovery.biothings.io/ns/bioschemastypesdrafts/` (the BioSample
   JSON-LD's own context), the 37 Sample properties under
   `http://discovery.biothings.io/ns/bioschemastypesdrafts/` (the Sample 0.3-DRAFT JSON-LD declares the
   same namespace with the **http** scheme — a real inconsistency in the sources, preserved, not fixed),
   and the 5 BioChemEntity + 11 Thing properties under `http://schema.org/` (not declared in the given
   JSON-LD; the type page links them to schema.org). Real-world markup with `"@context":
   "https://schema.org"` would expand even the draft properties to `http://schema.org/<name>`; the
   builder appends identity notes to every affected row, and the set comment (3) explains the prefixes.
7. **`object_source_version`.** The ENA checklist has no version number, so the version is the retrieval
   date (2026-12-08) + pointer to the sha256 in `sources/manifest.tsv` (provenance rule for unversioned
   targets).
8. **`mapping_tool` / model name.** I named the drafting agent and model in the header
   (`pi coding agent, model vllm/Qwen/Qwen3.8-27B`) from the session environment; if the owner wants the
   tooling described differently, the header changes.
9. **Checklist "Top sheet" participant cells** (names, institutions, ORCIDs/RORs, roles, document
   locations for Review/Hosting/Maintenance) are `deferred` with notes saying *who decides* (the
   use-case owner), because a non-interactive run must not invent people. The mapping phase cells are
   filled (platform, date 2026-12-08, output file, ~2 h compute).
10. **Review C5–C8 answered "other"** (with notes), not "yes": no independent review happened in this
    run, so the reviewer-decided questions are open; the machine checks (validator exit 0, coverage) are
    stated in the notes. C9 route is `deferred`. Overall review status: **provisional (0 of 2)**
    (`review/review_record.md`).
11. **`additionalProperty` key convention.** The skill's pitfalls warn against mapping a generic
    carrier to every field. I did not assert any row from `additionalProperty` (or
    `identifier`/`alternateIdentifier`/`sameAs`/`isRelatedTo`/`isPartOf` to typed INSDC fields); instead
    each no-match row documents the candidate convention (e.g. "a value typed as a ToLID → tolid; a
    value that is an INSDC sample accession → sample_same_as") and keeps the target `external`.
12. **Event rules.** `dateCollected` feeds `collection_date` by default and `original_collection_date`
    only when the record documents an earlier collection of *this same specimen or its source material*
    (zoo/botanic garden/culture collection) and the submitter confirms; same for the
    `original_geographic_location*` fields. Fractional seconds in a `dateCollected` value go to the
    submitter (the target regex cannot store them) — never silently truncated.
13. **`project → project_name` as relatedMatch (not exactMatch):** the sample's own project is not
    necessarily the sequencing project ENA asks for; the referent must be confirmed per record, and the
    value is the name component of a ResearchProject object.
14. **`collector → collecting_institution` as relatedMatch:** the institution is a component of the
    collector (Organization, or Person.affiliation), so it is component extraction, not a hierarchy
    predicate.
15. **`scientificName → TAXON_ID` (set B) as a positive lookup row** (relatedMatch, 0.80): the concept is
    the same (the taxon of the sampled organism) but the target takes an NCBI ID that must be resolved by
    lookup, so it is a `lookup` row rather than no-match/external. An unregistered name yields no value
    and goes to the submitter.
16. **Protocol document location (Pre-mapping C3, Hosting C4/C5):** "deferred/in a specific resource" —
    the protocol lives in this project folder (`protocol/`) until the owner publishes it.
17. **Maintenance/hosting cells:** recorded as `deferred` / "no mechanism yet" / "no committment" with
    notes, because nothing has happened yet (skill: record what happened, not what is hoped).

## Where the skill was unclear or missing

1. **No guidance on `subject_type` for draft BioSchemas properties.** The template suggests `rdf property`;
   I used it for both sets (the subjects are all `rdf:Property` in the given JSON-LD). If the owner
   prefers no `subject_type`, it is a one-line config change.
2. **The `subject_type` header value also types the `sssom:NoTermFound` sentinel rows** (a known pitfall
   the skill mentions). I put the type in the header (as the template does), which means NoTermFound rows
   inherit `subject_type: rdf property`; the skill only warns "put the type on rows instead" without
   saying when. Both files validate; if the owner wants row-level types only, the config key is removed.
3. **`geographic_location_region_and_locality`** is mandatory but BioSchemas `locationOfOrigin` can be a
   GeoCoordinates with no place name. The skill does not say how a mandatory field with a *conditional*
   source should be reported; I report it `conditional` in the coverage report and route non-Place values
   to the submitter. The worked example shows a record where it is genuinely empty.
4. **`lifestage`'s 23 values include not-applicable/missing codes** (e.g. `missing: control sample`).
   There is no BioSchemas property that carries those codes, so they are only reachable from the
   submitter; I noted this in the `isControl` no-match row (a `missing:` code records missingness, not a
   sample's control status).
5. **Checklist Review C9 dropdown** is split by Excel at the comma inside the "minor changes" item; the
   skill's note covers the answer value, but the *note* wording ("re-enter mapping, protocol version
   bumped to X") is not specified — I used "decides the use-case owner after a review" since no review
   happened.
6. **Weighting and `base_confidence` bands interact:** with × 0.75, any inherited row at base 0.60–0.66
   ends up below 0.50 after weighting (e.g. `locationOfOrigin → original_geographic_location_latitude`,
   0.65 → 0.488). The rubric says weighted values below 0.50 are "expected and not a reason to drop the
   row", but the curation floor is 0.50 on `base_confidence`. I kept base ≥ 0.50 everywhere and let the
   builder produce the low weighted values. If the owner would rather not have sub-0.50 weighted rows,
   the affected rows should be dropped or their evidence re-weighed — a curation decision, not mine to
   make silently.
7. **No `predicate_label` values** are written (not required by SSSOM 1.0; the validator passes). The
   skill does not say whether to include them; I followed the builder's output.
8. **`fill_checklist.py` "Top sheet" notes** merge the notes of all phase cells sharing a row into one
   cell with `B2: … | C2: …` prefixes; that is the tool's behaviour, not a format I chose.

## Reproducibility

- All commands (extractors, build, validate, coverage, checklist) are standard-library Python 3 run as
  `/usr/bin/python3 -I` (the default `python3` in this environment lacks PyYAML; `/usr/bin/python3` has
  it, per the skill's pre-flight).
- `tools_gen_curation.py` (project root) regenerates both curation TSVs from the curated rows with
  coverage self-checks; the curation tables themselves are the source of truth for the build.
- `mapping/versions/0.1.0/` is an immutable snapshot: rebuilding from its own config reproduces both
  `.sssom.tsv` files byte-identically (verified with `cmp`).
