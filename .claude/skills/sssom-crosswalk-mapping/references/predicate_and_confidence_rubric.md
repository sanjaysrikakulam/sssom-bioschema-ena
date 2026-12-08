# Predicates, confidence and dispositions

Rows always read **source property (subject) → target field (object)**. SKOS is applied to the *definitions* of
fields, so tell consumers not to draw OWL entailments from the result.

## Strictness level: ask before curating

How strict the predicates are is the use-case owner's choice, not yours. Ask them before the first row. Suggest
starting loose and tightening if the use case needs it. Record the answer in the protocol (e.g. a "strictness
level" convention), in the Pre-mapping C18 note and in the set header `comment`. If the project already records a
level, keep it. If there is none and nobody can be asked (a non-interactive run), use level 3 and record it as your
call. It is the level least likely to overclaim equivalence, though a wrong referent or a wrong hierarchy
predicate is still possible.

| Level | A row is judged on | `exactMatch` when | Otherwise |
|---|---|---|---|
| 1, loose | term name + definition | the concepts are the same | broad / narrow / related by concept |
| 2, standard | level 1 + value types (ranges) | same concept, and the values carry over without losing what the target asks for: a shared value type (Text on both sides), or a representation-only conversion (object → its name or label, Date/DateTime → ISO text, a unit conversion) | `closeMatch` when the conversion can lose meaning (free text → a controlled list); broad / narrow / related by concept |
| 3, strict | level 2 + event, entity and purpose qualifiers, units, patterns, value lists | definitions, value types and constraints all agree, and values transfer unchanged or with a syntactic change | close / broad / narrow / related |

Rules at every level:
- **Same concept** means the field records the same thing. At levels 1–2, a purpose clause ("collected *with the
  intention of sequencing*") or a wording difference that does not change what is recorded ("conditions and
  methods" vs "method") is not a scope difference. At level 3 it is.
- **A real difference in kind decides the predicate at every level:** a component of a structured value, a
  different event (an earlier ex-situ origin), or a field that covers more or less.
- **An `exactMatch` whose value types differ carries a note.** The `comment` starts "Level N exactMatch:" and
  names the difference, and the `value_transformation` gives the conversion.
- **Conditions** (event confirmation, typed identifiers) go in `value_transformation` and make the row
  `conditional`. At levels 1–2 they do not change the predicate.
- **Single values that do not fit** go to the submitter or to review, as stated in `value_transformation`.
  Examples: a method text that gives only conditions, an unregistered name, a time with fractional seconds the
  target cannot store. Never transfer them silently. They do not change the predicate either.

## Predicate tests (apply in this order)
| Predicate | Use when | Example (BioSchemas → ENA ERC000053) |
|---|---|---|
| `skos:exactMatch` | Same concept, and the level's value test passes (table above) | `sex` → `sex` at level 2 (Text on both sides; DefinedTerm/URL → label); `dateCollected` → `collection date` at level 2 |
| `skos:closeMatch` | Same concept, but the values need a conversion that can lose meaning (level 2: free text → a controlled list; level 3: also a unit or object → name conversion; a purely syntactic change, such as date notation or whitespace, stays exact) | `developmentalStage` → `lifestage` (23 allowed values) |
| `skos:broadMatch` | The **target** is a broader concept that includes the source | `anatomicalStructure` → `organism part` (which also covers substances) |
| `skos:narrowMatch` | The **target** is a narrower concept (at level 3, also a purpose or event qualifier) | a generic "date" → "collection date"; `dateCollected` → `collection date` at level 3 |
| `skos:relatedMatch` | The target value is **derived from part of** the source value (component extraction), or refers to a different event, or the two describe related but different things | `locationOfOrigin` → `latitude` (only from GeoCoordinates) |

Hierarchy predicates (broad/narrow) mean semantic subsumption only. Pulling one component out of a structured
value is `relatedMatch`, with the extraction path written in `value_transformation`. A part–whole reading would
point both ways: the part is narrower as information but the named area is broader as space. That ambiguity is why
components stay `relatedMatch`.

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
  (sample, specimen or material) and the same organism. A genuinely different event, such as an earlier origin of an
  ex-situ specimen, gets its own `relatedMatch` row to the `original_*` field. A purpose clause ("with the intention
  of sequencing") narrows the concept only at level 3. At levels 1–2 it changes nothing, and a condition is needed
  only where the event can really differ.
- No-match `comment`: why there's no target, and where the information lives instead (another set, a convention).
