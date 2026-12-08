# Review 01 (self-check) of set 1.0.0 / protocol 1.0

Reviewer: Claude Code, model claude-opus-5-5, the same agent that curated the set. **Not independent.** There was
no second model or person available in this run, so the adversarial prompt
(`<skill>/references/adversarial_review_prompt.md`) was applied by the curator to itself, re-reading the raw
sources (`sources/`) rather than the curation notes. Date 2026-12-08. Files: `mapping/versions/1.0.0/`.

## Findings (ranked)

1. **major: weighting pushes the only mandatory country row below the assertion threshold.**
   `locationOfOrigin -> geographic_location_country_andor_sea`: base 0.6, confidence 0.45 after x 0.75 for inheritance.
   Also region/locality 0.45. The rubric says not to assert below 0.50, and a consumer filtering at 0.5 would lose the only
   source of a mandatory field. The evidence for the row does not change because the property is inherited: the BioSample
   type page restates the Sample definition. The 0.75 rule was copied from the template (agreed for another set), not
   decided by this user. Fix: protocol 1.1, `inherited_weight: 1.0` (designer's call, flagged for the user).
2. **minor: `collector -> collected_by` states the event condition only in the comment.** The value_transformation
   starts with the path, so a converter would copy the original wild collector of an ex-situ specimen.
   Fix: put "Only when collector collected the submitted material ..." first in value_transformation.
3. **minor (checked, no change): `sex -> sex` disposition `direct`** although DefinedTerm needs `.name` and URL may give no
   value. `direct` covers "copy, maybe reformat"; the common Text value copies unchanged. Kept.
4. **minor (checked, no change): possible missed mapping `locationOfOrigin -> isolation_source`** ("physical,
   environmental and/or local geographical source"). Rejected: geographic detail already goes to region/locality and
   lat_lon; duplicating it into isolation_source would mix habitat and place in one field. environmentalSystem stays the
   single source.
5. **info: ENA's own example contradicts its regex.** The `collection date` description gives `2008-01-23T19:23:10+00:00`
   as valid, but the checklist regex rejects `+00:00` (checked with Python `re`). The value_transformation already
   converts to `Z`/`+hh`. No mapping change; worth reporting to ENA.
6. **info: identities.** Subject IDs follow the declared JSON-LD namespaces (https for BioSample own properties, http for
   Sample properties, schema: for Thing). Row comments carry identity notes for schema.org-context markup. OK.
7. **info: provenance.** `semapv:UnspecifiedMatching`, empty author_id/reviewer_id, TODO creator_label: honest. OK.

Predicates re-checked against definitions (no other change): dateCollected narrowMatch ("with the intention of
sequencing" narrows the event); developmentalStage closeMatch with QuantitativeValue excluded; anatomicalStructure
narrowMatch to tissue_type (organs and tissues vs tissue); environmentalSystem broadMatch to isolation_source;
locationOfOrigin relatedMatch x3 (component extraction). No-match rows for scientificName/identifier/name re-checked: no
ERC000011 field fits; homes are ENA core fields outside the checklist.

## Checklist review questions
- Agreed format? **yes**: SSSOM 1.0, validator exit 0.
- All concepts mappable? **no**: 3 of 10 properties have no ERC000011 target; 21 of 30 fields are external.
- All mappings accurate? **other**: no wrong predicate found after fixes 1-2, but this is a self-check, not an independent review.
- Use case addressable? **other**: both mandatory fields can be filled under conditions; an ENA submission still needs core TAXON_ID/SCIENTIFIC_NAME from a core set not built here.

Route: **minor changes -> update protocol, re-enter mapping** (protocol 1.1, set 1.1.0).
