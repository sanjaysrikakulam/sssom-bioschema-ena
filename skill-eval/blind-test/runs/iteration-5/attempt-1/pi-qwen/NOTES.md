# NOTES — calls made on the owner's behalf, and skill gaps

This run was non-interactive (BRIEF.md: "nobody will answer questions. Where the skill says to ask the
owner, make the call yourself and record it as your own call."). Everything below is a **designer's
call**, kept distinct from the owner's decisions 1–9 in `BRIEF.md` (which were kept, not re-asked).

## 1. Calls made on the owner's behalf

1. **sssom-py not installed.** The skill's pre-flight says to check for the reference validator and, if
   missing, *ask the user* to install it (`scripts/setup_sssom_py.sh`) or confirm going on without it.
   No downloads are allowed in this run, so I went on with only `validate_sssom.py` and say so here, in
   the protocol (`use_case.md`) and in the set header (`mapping_tool`). `validate_sssom.py` implements
   the SSSOM 1.0 conformance rules from the pinned schema plus the project rules, so the set is
   validated; the sssom-py cross-check remains an open extra.
2. **Conditional rows: "assert".** The owner's decision 5 already answers the skill's pre-mapping
   question, so it is recorded as the owner's; I did not re-ask.
3. **Strictness level 2.** Owner's decision 3; recorded in the protocol, the Pre-mapping C18 note and
   the set header comment (12).
4. **Licence: CC BY 4.0** for the mapping set. The owner never decided; I chose the standard open
   licence for a hackathon deliverable and marked it as my call in the checklist (C9 note, Hosting C3
   note). The owner may change it.
5. **mapping_set_id**: provisional, unregistered IRI
   `https://w3id.org/gbh2026/hackathon/biosample0.2-erc000053`, minted by this project (stated in the
   set header, point 7). Registration is a hosting step (deferred).
6. **Minted target IDs** under the `erc000053:` prefix (namespace
   `https://www.ebi.ac.uk/ena/checklists/ERC000053/`) because the checklist XML has no per-field IRIs
   (set header point 3; the skill's provenance rules require saying so).
7. **Event rules (convention C1)**: which collection event the ordinary fields describe, which object
   the `original_*` fields describe, and the routing order (record names the event → earlier field;
   silence → ordinary field; conflict → submitter). Written by me in `protocol/conventions.md`; the
   owner's decisions 5 and 8 bound the shape of the answer.
8. **Agent-role conventions (C2)**: the fallback chain for `collected_by`/`collecting_institution`
   (collector → submitter → maintainer → contributor → contactPoint, each only on record/submitter
   confirmation) and the same for `identified_by`/`identifier_affiliation`. The *rule* (confirm + no
   more specific property) is the owner's decision 7; the *chain order* is mine.
9. **Relation-kind conventions (C3)**: which stated kinds route to `sample_derived_from`
   ("derived from"/"subsample of", supersample == derivation source), `sample_symbiont_of` ("symbiont
   of") and `relationship` (parental/child/sibling/other as text). The *requirement* that a kind be
   stated is the owner's decision 7; the *mapping of kinds to fields* is mine.
10. **Typed-identifier convention (C4)**: which identifier values count for `sample_same_as` (published
    INSDC accession pattern + a stated "equivalent sample" referent). The published pattern is external
    evidence; the referent statement is required by the target's definition; the written contract is
    mine (hence the 0.55/0.60 scores).
11. **Location rules (C5)**: single point → ordinary lat/long; one confirmed ordered `GeoShape.line` →
    start/end (the owner's decision 8 states exactly this; C5 only fixes the source path).
12. **Country list (C6)**: exact, case-sensitive match against the 294 pinned INSDC values; no
    normalisation, no "closest entry".
13. **Interpretation of `organism_part` for cell values**: the target says "excludes cells", yet it is
    mandatory, and BioSample has no other part field — so the `cellType` row (a selected kind) and the
    `anatomicalStructure` row (the complementary selected kind) both target `organism_part`, with a
    submitter-picks rule when a record has both. The alternative reading (cell values have *no* field at
    all, and the mandatory field simply stays empty) is flagged in `review/review_record.md` for the
    reviewers. This is the most judgment-heavy decision in the set.
14. **`elevation` left external** rather than a `locationOfOrigin.geo.elevation` component row: the
    target's elevation is of the *sampling site* from mean sea level, the source's is of the *location
    point* (units may differ, e.g. ft); no written convention equates them, so per the rubric (no
    stated-and-checkable condition → no positive row) the field is `external` with the candidate named.
    Flagged for the reviewers.
15. **`studyTitle` → `project_name` as closeMatch 0.60**: a study title is a project name only where the
    study *is* the sequencing project; the definitions do not establish that, so the row rests on a
    recorded interpretation. Flagged for the reviewers.
16. **`hasPart` gets no row** (not even conditional): a "subsample of this sample" link points at a
    *child* object, while all of ERC000053's pointer fields reference parent/equivalent/host objects;
    a stated "child" kind can be routed through the `isRelatedTo` rows instead (owner decision 7).
17. **`sameAs` gets no row** (noted on its no-match row): the source does not establish the
    target's referent (INSDC-registered equivalent samples) and the URL→accession extraction is a
    weaker selector than the typed-identifier case.
18. **Review recorded as pending (0 of 2)**: no independent reviewer per the task; `creator_label`
    TODO, no ORCIDs, justification stays `semapv:UnspecifiedMatching`; the filled review prompt is at
    `review/mapping-review-01-prompt.md`.
19. **Test records and worked example**: synthetic marine sediment sample, invented names and
    accessions (clearly fake: `ERS12345678`, "M. Tournier", "Ifremer" — no real data or real people
    are claimed).

## 2. Things in the skill that were unclear or missing

1. **No explicit instruction for the checklist's `subject_source`/`object_source` CURIEs when the
   source is a BioSchemas type.** I used `bioschemastypesdrafts:BioSample` (a declared class IRI) and
   `ERC000053:ERC000053` (the minted checklist identifier). Both validate; the latter's namespace is the
   minted one.
2. **The skill's `extract_bioschemas_type.py` inventories a property under the namespace its JSON-LD
   declares.** BioSample 0.2-DRAFT declares `https://…` while its parent Sample 0.3-DRAFT declares the
   `http://` scheme, so one type's properties appear under two prefixes
   (`bioschemastypesdrafts` / `bioschemastypesdraftshttp`); BioChemEntity and Thing properties are
   declared in neither JSON-LD and fall back to `schema:`. The skill's pitfall list anticipated the
   http/https split but not that *the same type page* yields three prefixes; the curation table follows
   the inventory IDs exactly (the builder would refuse any other form).
3. **`disposition` for a plain copy**: the rubric says `direct` is for "unconditional copies or
   re-formatting" but a positive row whose *value* may be absent (optional field) is still a plain copy;
   I read "can fail" as "the value can fail the condition/conversion", so `collectionMethod →
   sample_collection_method` is `direct` while rows with real conditions are `conditional`.
4. **`combination` for rows that are alternatives in fact but the only candidates in practice** (e.g.
   the `dateCollected` pair, where the "alternative" partner is the earlier-event row of the *same*
   source): I used `alone` where only one row feeds the target and `alternative` only where several
   rows genuinely feed it, writing the precedence in `value_transformation` either way.
5. **Joint rows and cardinality**: the four start/end fields are not asserted (external), so the
   `joint` pattern only appears for the agent name/affiliation pairs; the builder's cardinality
   (n:1 / 1:n / n:n) is computed, not curated — nothing to keep consistent by hand.
6. **Checklist dropdown spellings**: the workbook's own misspellings ("cretative", "committment",
   "indefinitiely") must be kept verbatim; the Review C9 minor-route is split into two dropdown items
   by Excel's comma handling (the skill's reference documents this; I deferred C9 anyway).
7. **`n_values` for TEXT_CHOICE_FIELD**: the extractor counts `TEXT_VALUE` elements; the values live in
   nested `VALUE` elements, so I read the actual lists (lifestage 23, symbiont 2, country 294, GAL 55)
   from the XML directly, as the skill says the curator must ("read the values themselves").
8. **The ENA checklist has no version number**: `object_source_version` uses retrieval date + sha256
   pointer, per the skill's provenance rules.
9. **sssom-py unavailable**: the skill assumes it *or* an explicit confirmation; in a run with no
   network and no one to ask, I proceeded without it and recorded that (see call 1).

## 3. Open items for the owner / reviewers

- sssom-py cross-validation (needs a network or an offline wheel).
- Human curation of every row + two independent reviews, then `build_sssom.py --promote` with real
  ORCIDs (the builder refuses to promote without them).
- Register the `mapping_set_id` and choose a permanent host (Hosting/Maintenance sheets are deferred
  with notes).
- The three interpretation flags in `review/review_record.md` (organism_part cell values; elevation;
  studyTitle→project_name).
- Decide whether to assert the start/end rows from a confirmed `GeoShape.line` (currently external per
  the owner's decision 8, which states *where* such values may come from but does not assert the rows;
  the condition is fully written down on the external rows so the decision is one flag flip).
