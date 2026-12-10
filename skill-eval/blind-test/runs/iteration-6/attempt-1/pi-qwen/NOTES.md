# NOTES.md — calls made on the owner's behalf, and skill gaps

The brief says nobody will answer questions, so every point the skill's process sends to the owner was
decided by the curator (an AI coding agent, "pi") and is recorded here as a **designer's call**, not as
the owner's decision. The owner's own answers from the brief are NOT listed here; they are recorded in
`protocol/use_case.md`.

## Designer's calls (for the owner to check)

1. **Licence of the mapping set** — the owner gave no licence. I used the SSSOM placeholder
   `https://w3id.org/sssom/license/unspecified` (both validators accept it) and answered Pre-mapping C9
   `no` with a note that the owner decides. Until a licence is chosen, the filled workbook's Hosting C3
   is `deferred`.
2. **`mapping_set_id`** — none was registered or given. I used a provisional, clearly-unregistered IRI
   (`https://www.ebi.ac.uk/bioschemas/biosamples-0.2-DRAFT_to_ERC000053`) and said so in set comment (7).
   A real, registered identifier should replace it before any hosting.
3. **Target field identifiers (minted CURIEs)** — the ENA checklist defines fields by `NAME`, not by
   IRI. I minted `ERC000053:<FIELD/NAME>` under the pinned checklist API URL namespace
   (`https://www.ebi.ac.uk/ena/browser/api/xml/ERC000053#`) and recorded this in set comment (3).
4. **Strictness level 2 with purpose clauses** — at level 2 I treated the target's purpose qualifiers
   ("with the intention of sequencing") and wording differences as *not* changing what is recorded. This
   is what makes `dateCollected → collection_date` an `exactMatch` and `environmentalSystem → habitat`
   an `exactMatch`. At level 3 these rows would be `closeMatch`.
5. **The location cluster** — `locationOfOrigin` ("the location from which the sample was
   **originally** collected") feeds the default collection-location fields (region+locality, country/sea,
   latitude, longitude, elevation) as **narrowMatch component rows (0.75 / 0.70)**, with an event-routing
   note, instead of `exactMatch` rows. My reading: the target's "geographical origin of the sample" is
   the same origin the source records, and each field is a component of the location value; the
   source's "originally" qualifier is exactly what the target's *original_* fields capture, so one value
   never feeds both an ordinary and an original field (the rubric's "one point never feeds both"). The
   `original_geographic_location` field additionally gets a selector row (0.60) requiring the record or
   submitter to show the specimen is from a zoo/culture collection. If the owner reads
   `locationOfOrigin` as "always the earlier event", the five component rows and the 0.60 row should be
   re-decided.
6. **Selector rows asserted** (the owner's "assert" choice, applied per the rubric):
   - `anatomicalSystem → organism_part` as `broadMatch 0.65` (a system is a kind of anatomical part;
     target covers the broader concept — test 4, the definitions alone give the counterpart, the check
     only confirms; NOT the 0.60 cap, because no project-written convention is needed).
   - `hasPart`/`isPartOf` → `relationship` (0.55): the relationship *kind* (child/parental) is confirmed
     by the record/submitter per claim.
   - `isRelatedTo` → `relationship` (0.50; kind must be stated by the record/submitter) and
     `isRelatedTo` → `sample_same_as` (0.55; equivalence confirmed; the field's regex is a guard).
   - `isPartOf` → `original_collection_date` (0.60) and → `original_geographic_location` (0.50):
     earlier-event variants via a supersample link, only on confirmation.
   - `sampleProcess` → `sample_collection_method` as `narrowMatch 0.50` (only collection-time
     preparation qualifies; the target is the narrower concept).
7. **Carriers with no asserted selector** — `additionalProperty`, `identifier` and
   `alternateIdentifier` were **not** mapped to `tolid`, `specimen_id`, `gal_sample_id` or the voucher
   fields: neither schema declares a type/issuer label and no project key contract exists (the owner
   asked for no converter notes, so none was written). Per the rubric, untyped values are never routed;
   the candidate carriers are named in the no-match comments instead. If the owner later wants a
   converter, a written key contract (kind, issuer, referent) would let these be asserted, capped at
   0.60.
8. **`elevation` mapped** — the target's elevation field is fed by a `locationOfOrigin` component row
   (0.70) because the pinned GeoCoordinates definition declares `elevation` (Number/Text, meters for
   bare numbers). The nested type was pinned, so "definition not pinned" was not needed.
9. **Reviewers** — none named (owner's answer). The review is recorded as pending,
   **provisional (0 of 2)**, in `review/review_record.md`; the Review sheet cells are `deferred` with
   notes; the rows keep `semapv:UnspecifiedMatching` with empty `author_id`/`reviewer_id`; no
   `--promote` run.
10. **Participants/ORCIDs** — no human was named, so the Top sheet names the agent (no invented
    names), ORCID cells are `TODO`, and the set's `creator_label` is a TODO placeholder (the validator
    warning is expected and left visible).
11. **Hosting/maintenance** — nothing is published, hosted or maintained yet. Those cells are
    `deferred` (or `no mechanism yet` / `no committment`) with notes that the owner decides, per the
    skill's "record what has happened, not what you hope".
12. **One-off vs maintained** (Pre-mapping C6) — answered `to be determined later` (a hackathon
    deliverable "may later" become a converter); the owner decides after the review.
13. **`subjectType` on rows, not the header** — the config sets `subject_type: rdf property` which the
    builder puts on real-subject rows only (the `sssom:NoTermFound` sentinel rows are left untyped),
    following the skill's pitfall note.
14. **Inventory scope** — the owner's "own properties and all inherited properties" was implemented as
    the full page roster: 7 own + 5 from BioChemEntity + 37 from Sample 0.3-DRAFT + 11 from Thing
    (= 60). This includes the BioChemEntity properties, which the BioSample type inherits through
    `schema:BioChemEntity` (the page lists them as "Properties from BioChemEntity"). If the owner meant
    only the BioSample+Sample properties (55), five rows (all no-match) would be dropped.
15. **Interpreter** — the default `python3` (miniforge) lacks PyYAML; `/usr/bin/python3` has it, so all
    script runs used `/usr/bin/python3 -I`.

## Things in the skill that were unclear or missing

- **"multiple" vs "alternative"** — the curation template header allows only `alone | alternative |
  joint` for `combination`. A row feeding a multiple-valued target alongside another row for the same
  target is `alternative` (with a pooling/precedence note in `value_transformation`), not "multiple".
  The skill's Dispositions section mentions "pooled into one text", but the word "multiple" appears in
  the inventory (target multiplicity), which makes it easy to type by mistake.
- **No-match predicate** — no-match rows must use `skos:exactMatch` (the SSSOM convention), which is
  surprising; there is no `skos:no-match` predicate. It is stated in the builder docstring and
  enforced, but a first draft would naturally invent one.
- **A target with both a positive row and an "originates outside" note** — the builder rejects a
  no-match row next to a positive row for the same entity, so a field that has an asserted selector row
  *and* values that usually come from outside (e.g. `original_collection_date`) can only be documented
  through the positive row's comment. The skill does not say which side wins in that case explicitly
  (I kept the positive row and dropped the external row, per "the builder accepts several positive rows
  for one target, but no no-match row next to a positive row").
- **`geographic_location_*` "default event" reading** — the rubric says a value goes to the ordinary
  field only "when the source definition supports the default event (the record names this event, or
  says nothing about another one)". `locationOfOrigin` does NOT say nothing about another event (it
  says "originally"). I resolved this by treating the target's "geographical origin of the sample" as
  the same origin and the five fields as components (call 5 above). A stricter reading would leave all
  five fields `external`. Flagging this because it is the most debatable cluster in the set.
- **Weighting note on the row** — the builder appends "Inherited from <category>: confidence =
  base_confidence x 0.75" to inherited rows; the `inherited` flag of the BioChemEntity/Thing groups is
  `true` per the page groups, so those rows are weighted too (e.g. `schema:taxonomicRange` has no
  positive row, so no effect; the Sample-group rows are weighted). This matches the owner's rule
  ("inherited properties × 0.75") as I read it.
- **`sssom-py` not installed** (owner's answer) — validation is via `validate_sssom.py` only, as
  allowed; nothing else was affected.
- **Filled workbook location** — the filled workbook goes to `protocol/` (an output), not to
  `sources/` (the manifest refuses files outside `sources/`); I followed the skill on this.
- **`S` environment variable** — the skill says to set `S` to the scripts folder; in this project the
  skill lives in `.agents/skills/sssom-crosswalk-mapping/` (a copy is also under `.claude/`), so I used
  the `.agents` copy. Both copies are identical.

## What still needs a human
- Two independent reviews (provisional 0 of 2), then possibly a `--promote` build with real ORCIDs.
- A licence decision and a registered `mapping_set_id` before hosting.
- The owner's check of calls 1–15 above, especially 5 (the location cluster) and 14 (inventory scope).
