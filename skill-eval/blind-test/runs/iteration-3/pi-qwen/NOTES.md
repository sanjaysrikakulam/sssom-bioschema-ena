# NOTES — calls made on the owner's behalf, and skill gaps

Run: 2026-12-08, non-interactive (per BRIEF.md: "you run non-interactively; nobody will answer
questions. Where the skill says to ask the owner, make the call yourself and record it as your own
call."). Interpreter: `/usr/bin/python3 -I` (the `python3` on PATH lacks PyYAML; the skill's
pre-flight says to use another local interpreter).

## Owner's decisions, kept as given (not my calls)

1. Scope: 60 source properties (own + all inherited) × 42 target fields, every entity decided.
2. Weighting: inherited properties `confidence = base_confidence × 0.75`, applied by the builder.
3. Strictness level 2 (name + definition + value types; form-only type differences noted, not
   disqualifying). Recorded in the protocol, Pre-mapping C18 note, and set header comment.
4. Format: SKOS, subject = BioSchemas property → object = ENA field, one row per pair, explicit
   `sssom:NoTermFound` rows, SSSOM/TSV.

## Calls I made for the owner (check these)

| # | Call | What I did | Why |
|---|------|-----------|-----|
| 1 | **Licence** | CC-BY-4.0 (`license` slot, Pre-mapping C9/C10, Hosting C3) | The owner chose no licence. The validator requires one (RDA T-Rec 2.1). CC-BY is the least-restrictive sensible default for a reusable mapping; flagged "owner to confirm" everywhere it appears. |
| 2 | **mapping_set_id** | `https://w3id.org/gbh2026/2026/biosample-erc000053`, marked **provisional and NOT registered** in the set comment (point 7) | A set needs an IRI; minting/registring a real one would overstep, so it is a clearly-flagged placeholder. |
| 3 | **Target scope = checklist only** | No second set for the ENA sample-object core fields (TAXON_ID, SCIENTIFIC_NAME, TITLE, DESCRIPTION, alias); no-match comments name the sample object as where those values go | The owner bounded the target to "all ERC000053 fields" (decision 1). The skill says to ask about a second set; the owner's scope decision is the answer, so I recorded it as theirs (protocol/use_case.md, Scope) and noted the placement of out-of-scope values in the comments. |
| 4 | **`collected_by` (mandatory) → external, not a mapping from `collector`** | No positive row; the external row names `collector` as the candidate and the `collector` no-match row cross-references it | The target asks for a NAME (persons **or** institute); the source is a typed Person/Organization whose name is not guaranteed (URL / nameless Person), and the target's two-roles-in-one-field cannot be expressed by one object→name conversion. Rather than assert a lossy 0.55 row, the field is submitter-supplied with the candidate named — the rubric's "name the candidate in the no-match row" case. The owner may prefer a project convention ("write the collector's name") + a conditional row; that is a one-row change. |
| 5 | **`collecting_institution` (mandatory) → external, not from `collector`** | Same reasoning: the institution is a *different part* of the Person/Organization object than its name (the rubric's affiliation/component case → not a whole-value re-encoding), and the target's "Institute Name, Institute Address" format is not derivable. |
| 6 | **`geographic_location_country_andor_sea` (mandatory) → external** | No source property carries a country name; deriving one from a Place/Text value is an undeclared lookup (no Place→country crosswalk). Named in the row. |
| 7 | **`sample_coordinator` / `sample_coordinator_affiliation` / `identified_by` / `identifier_affiliation` → external** | Person-role fields with no matching source role; mapping maintainer/contributor to them would be an **invented role convention** (an explicit pitfall). Candidates named in the comments (maintainer for coordinator; no candidate for the taxonomic identifier). |
| 8 | **`organism_part` fed by both `anatomicalStructure` and `scientificName`** (alternative, conditional) | The checklist defines organism_part as "part of organism's anatomy **or substance** … excludes cells"; `anatomicalStructure` ("organ or tissues") is the natural feed; `scientificName` only when it happens to name the part (rare — usually it is a species name, which goes to the out-of-scope TAXON_ID). Each row's condition selects it; conflict → review. |
| 9 | **`lifestage` ← `developmentalStage` as `closeMatch` + `lookup`** (not exact) | Free Text/QuantitativeValue/DefinedTerm → 23-value controlled list: the rubric's lossy-conversion case; no declared crosswalk; plus the source frames the stage as "when the sample was created" (a culture-process stage), so an organism-life-stage condition is needed. Score 0.55 (floor). |
| 10 | **`project_name` ← `studyID`** (conditional exactMatch, 0.55) | Study and project are the same organizing unit in ToL/INSDC practice (same concept at level 2), but the target wants a NAME and the source value is an ID — most values fail the condition and go to the submitter. `studyTitle` is a no-match (one decision per target; that row names studyID as the chosen candidate). |
| 11 | **Marine Event fields (latitude_start/end, longitude_start/end) ← `locationOfOrigin`**, relatedMatch, **joint** | The "Marine Event" group delimits one sampling event's extent; BioSample has no start/end distinction. Documented conditions: point location → both endpoints identical; documented start/end event → the respective endpoints; partial fill → review. Joint because the four fields are valid only together. |
| 12 | **`original_collection_date` ← `dateCollected`** (conditional, 0.55) | Paired earlier-event field, decided explicitly as the skill requires: same collection-date concept (exactMatch at level 2 — the "original" clause is a scope clause, not a different event), but the condition (the record documents an earlier collection of THIS specimen: zoo/culture collection/field parent) must hold per value, and the source has no dedicated property for it. |
| 13 | **`original_geographic_location` ← `itemLocation`** (relatedMatch, conditional, 0.55) | Different *moment* for the same physical object (current holding place vs. earlier origin) → relatedMatch per the rubric's earlier-event rule; strong condition (held elsewhere AND textual origin description) and required reformatting to the target's `|` structure. Its coordinate companions stay external (no source property for earlier-location coordinates). |
| 14 | **`bio_material` ← `itemLocation`** (relatedMatch, conditional, 0.55) | A biocollection id is a value *selected from* the generic Place carrier, and BioSchemas declares no such selector — a project-written convention, which the rubric caps at the 0.55 floor. |
| 15 | **`sample_derived_from` ← `isPartOf`** (relatedMatch, conditional, 0.55) | Containment vs. derivation of the sequenced material is a referent difference that a per-value confirmation must bridge (the rubric's "link to a related object must be confirmed"); the target's INSDC-accession format is an extra constraint. |
| 16 | **Generic carriers left unmapped** (`identifier`, `sameAs`, `additionalProperty`, `alternateIdentifier`, `isRelatedTo`, `hasPart`) | No declared selectors for the typed target fields; asserting rows would overclaim (the rubric: "no selector at all → don't assert; make the target external and name the candidate"). Candidates named in the no-match comments (specimen_id/gal_sample_id/tolid for identifier, etc.). |
| 17 | **Provenance**: `semapv:UnspecifiedMatching`, `creator_label` TODO, no author/reviewer, review = 0 of 2, decision **provisional** | The rows are AI-drafted; no human checked them; the BRIEF forbids inventing names/ORCIDs/outcomes. The validator's TODO + FAIR author/reviewer warnings are left visible on purpose. |
| 18 | **Prior art**: Pre-mapping C4 = `unknown` | Offline run — no live registry search possible; the prior-knowledge review is in protocol/prior_art.md and the cell note says so. |
| 19 | **Checklist people cells** (Top sheet B/C/D/E/F rows 3–5, Mapping C6, Review C3) = `deferred`/TODO with notes | Names and ORCIDs cannot be invented; every deferred/other answer has a note saying who decides (the owner). |
| 20 | **ENA sentinel values** (not applicable / not collected / missing* …) | Treated as target-side conventions the source cannot express: the value_transformation rules say the submitter uses them; they are never generated by a converter from a BioSchemas value. |
| 21 | **Mapping-sheet cells** | C5 platform = pi agent + skill scripts + /usr/bin/python3; C7 date = 2026-12-08; C8 time = "one LLM session (~1 h wall-clock, local machine)"; C9 first output file = the v0.1.0 path. Hosting/Maintenance sheets: `deferred` with notes (nothing has been published or maintained yet — recording what happened, not what might). |
| 22 | **`mapping_set_version` 0.1.0, protocol version 1.0** | First release of both; bump-before-rebuild will apply to any fix round after review. |

## Curation judgment calls worth a second look (the debatable rows)

- `scientificName → organism_part` (0.55): kept because the target's "or substance" wording admits
  a name-as-part value; the condition fires rarely. Drop it and organism_part becomes a single-row
  target (anatomicalStructure only).
- `dateCollected → original_collection_date` (0.55): the source genuinely has no earlier-event
  property; the row exists so the paired field is *decided* (skill requirement) and the evidence
  standard is written down, not because the converter can usually fire it.
- `sex` (0.80): the cell-line referent caveat comes from the DefinedTerm range, which in practice
  is rare; the score reflects the documented caveat, not a likely failure.
- `studyID → project_name`: the strongest "is this really exact?" candidate — the ID-vs-name
  condition is the honest way to keep it exact; a reviewer may prefer no row (project_name external).
- Weighted confidences: 0.55 base → 0.413 after × 0.75. Below the 0.50 floor *by design* — the
  floor applies to base_confidence (evidence), and the owner's weighting rule is applied afterwards
  (rubric: "a weighted confidence below 0.50 is expected and is not a reason to drop the row").

## Skill: unclear or missing

1. **`object_source` must be a CURIE, but ENA checklists have no natural prefix.** The validator
   rejects a bare `ERC000053` and a URL. I solved it by defining the prefix `ERC000053` as the ENA
   browser-view *namespace* (`https://www.ebi.ac.uk/ena/browser/view/`) so that
   `object_source: ERC000053:ERC000053` and the field ids `ERC000053:<NAME>` share one prefix.
   That works but is a bit awkward (the prefix is named after one checklist and is reused per
   checklist); the skill could document a canonical convention for ENA checklists (or any target
   without per-term IRIs).
2. **`manifest.py add` cannot record files outside the manifest folder** (it refuses `../`). The
   checklist workbook lives one level above `sources/`, so I appended its row by hand (with a
   `../` path) — `manifest.py check` accepts it. Either `add` should accept `../` paths with the
   same safety check, or the layout should allow the workbook inside `sources/`.
3. **No second set was needed** (owner bounded the target), so the "separate set for out-of-main
   targets" path (object_source propagation) was not exercised.
4. **`subject_type: rdf property`** — the template suggests it and the SSSOM enum accepts it. It is
   easy to miss that, although given in the config, the builder writes it on real subject rows only
   (sentinel rows get an empty subject_type) — which is exactly the desired behaviour per the
   NoTermFound-typing pitfall, but the template's "leave out if not applicable" hint does not make
   the row-scoping explicit.
5. **Curation TSV has no quoting** (tabs/line breaks forbidden inside cells). Long transformation
   rules are fine, but a value containing a tab or newline is a build error with no escape —
   worth a one-liner in the template header (the builder's error message does say it).
6. **`fill_checklist.py` Top sheet date cells**: the example value in the template (I2) is an Excel
   serial (45412); a plain `YYYY-MM-DD` string is what the "expected values" column (H2) asks for
   and is what I used. The read-back check only compares against the answer file, so no issue
   arose, but a validator for the date *format* of Top-sheet cells would be a nice extra.
7. **Rubric vs. mandatory-target tension**: the rubric's own guidance ("a target whose only
   candidate is conditional gets that conditional row, not external") pushes toward asserting
   weak rows for mandatory fields; the "no selector → don't assert" rule pushes the opposite way
   for `collected_by`. I resolved it per-case (call #4/#5 above) — the skill could state explicitly
   which wins when a mandatory field's only candidate is a *different referent/part* (my answer:
   external, because the referent test is the first of the three and fails).
8. **`compare_sets.py` not needed** (no fix round — review is pending).
9. **`snapshot.py` rebuild-in-place**: rebuilding from a snapshot config overwrites the snapshot's
   own output file (paths are relative to the config). The skill's "copy to a temp dir … `cmp`"
   step works, but the snapshot dir is no longer pristine after the check. I hashed before/after
   instead. `snapshot.py` could copy the output aside, or the skill could say "hash before/after".
10. **`--promote` not run** (no human curator, no ORCIDs) — as required by the BRIEF and the
    provenance rules.

## Reproducibility

- `mapping/gen_curation.py` regenerates `mapping/curation.main.tsv` exactly (kept for audit).
- The snapshot at `mapping/versions/0.1.0/` rebuilds a byte-identical SSSOM file (verified by
  sha256 before/after a rebuild from the snapshot's own config).
