# Predicates, confidence and dispositions

Rows always read **source property (subject) → target field (object)**. SKOS is applied to the *definitions* of
fields, so tell consumers not to draw OWL entailments from the result.

## Predicate tests (apply in this order)
| Predicate | Use when | Example (BioSchemas → ENA ERC000053) |
|---|---|---|
| `skos:exactMatch` | Same referent and meaning; values transfer unchanged or with a purely syntactic change | `dateCollected` → `collection date` (ISO date) |
| `skos:closeMatch` | Same referent and meaning, but values need conversion: format, unit, controlled list, object → name | `developmentalStage` → `lifestage` (23 allowed values) |
| `skos:broadMatch` | The **target** is a broader concept that includes the source | `anatomicalStructure` → `organism part` (which also covers substances) |
| `skos:narrowMatch` | The **target** is a narrower concept | a generic "date" → "collection date" |
| `skos:relatedMatch` | The target value is **derived from part of** the source value (component extraction), or depends on a condition, or the two describe related but different things | `locationOfOrigin` → `latitude` (only from GeoCoordinates) |

Hierarchy predicates (broad/narrow) mean semantic subsumption only. Pulling one component out of a structured
value is `relatedMatch`, with the extraction path written in `value_transformation`.

## base_confidence = evidence that the asserted predicate is right
Score the evidence for the chosen predicate, not the strength of the predicate. A well-supported `relatedMatch`
can score 0.9.
- 0.90–1.00: definitions and value types agree; unambiguous.
- 0.70–0.89: agree, with a documented caveat (format, coverage, an assumption).
- 0.50–0.69: plausible, but interpretation or a condition is needed.
- below 0.50: don't assert it. Make it a no-match, or mention the candidate in the no-match comment.
These bands, including the 0.50 floor, apply to `base_confidence` (the evidence). A weighting rule (e.g. inherited
properties × 0.75) is applied afterwards by the builder to produce `confidence`; a weighted `confidence` below 0.50
is expected and is not a reason to drop the row or the rule. Never type a weighted number by hand. Use a weighting
only when the use-case owner asked for one (`inherited_weight: 1` means none).

## Dispositions (curation column `disposition`)
- Positive rows: `direct` (copy, maybe reformat) · `conditional` (path, condition or conversion) · `lookup` (needs
  an external service, e.g. a taxonomy id from a name).
- No-match rows: `no-match` (source property without a target) · `external` (target field the submitter must
  supply from outside the source) · `gap` (target field with no known origin, unresolved).

## combination (positive rows)
- `alone`: the only row that feeds its target.
- `alternative`: several rows feed the same target. The `value_transformation` must give the precedence ("a lower
  row applies only when no higher row yields a verified value") or the pooling rule (e.g. deduplicate accessions),
  and what happens when verified values conflict. A list of alternatives without a precedence is ambiguous for a
  converter.
- `joint`: the value is valid only together with the rows named in the `value_transformation`, which may feed
  another target (latitude and longitude from one point, or neither). Name the partner rows.
- A single-valued target fed by several rows needs a rule that yields one value (precedence, or one combined text).
The coverage report rates a target by its best candidate: alone/alternative rows count individually, joint
rows count at their weakest.

## Writing transformations and comments
- `value_transformation`: one or more entries separated by ` || ` in the curation file (exported joined with
  ` ; `). Give the condition first (`Only when …`), then the value path (`Place.geo.latitude`), the conversion
  (`→ decimal degrees WGS84, -90..90`), validation against the target's regex or list, and the fallback
  (`Text → no value`, `conflict → review`).
- `comment`: the curation rationale, i.e. why this predicate and score, quoting the decisive words of both definitions.
- Event, entity and organism: check that both sides are about the same collection event, the same entity
  (sample, specimen or material) and the same organism. If one side qualifies the event ("with the intention of
  sequencing", "known origin elsewhere"), use a hierarchy or related predicate plus a condition, not exactMatch.
- No-match `comment`: why there's no target, and where the information lives instead (another set, a convention).
