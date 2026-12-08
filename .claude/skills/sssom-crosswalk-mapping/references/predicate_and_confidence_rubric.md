# Predicates, confidence and dispositions

Rows always read **source property (subject) → target field (object)**. SKOS is applied to the *definitions* of
fields, so tell consumers not to draw OWL entailments from the result.

## Strictness level: ask before curating

How strict the predicates are is the use-case owner's choice, not yours. Ask them before the first row. Suggest
starting loose and tightening if the use case needs it. Record the answer in the protocol (e.g. a "strictness
level" convention), in the Pre-mapping C18 note and in the set header `comment`. A level the owner already stated
(in the task, a brief, or the project files) is their answer: keep it. Only if there is none and nobody can be
asked (a non-interactive run), use level 3 and record it as your call. It is the level least likely to overclaim equivalence, though a wrong referent or a wrong hierarchy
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
| `skos:relatedMatch` | The target value is **derived from part of** the source value (component extraction), or **selected** from a generic carrier by a key or type, or refers to a different event or referent, or the two describe related but different things | `locationOfOrigin` → `latitude` (only from GeoCoordinates); `locationOfOrigin` → `country`; `identifier` → `tolid` (only a value typed as a ToLID) |

Hierarchy predicates (broad/narrow) mean semantic subsumption only. Pulling one component out of a structured
value is `relatedMatch`, with the extraction path written in `value_transformation`. A part–whole reading would
point both ways: the part is narrower as information but the named area is broader as space. That ambiguity is why
components stay `relatedMatch`.

**Selected values from generic carriers are `relatedMatch` too.** A carrier property can hold many kinds of value:
`identifier`, `alternateIdentifier`, `sameAs`, `additionalProperty`, `isRelatedTo`/`hasPart`/`isPartOf`. When a target
field takes only one kind (a ToLID, an INSDC accession, a parent sample), the narrower meaning comes from the key,
type or role that selects the value, not from the property. When such a mapping is in scope, supported by a
documented selector and the right referent, assert it as `relatedMatch` (not `narrowMatch` or `exactMatch`, even
though the target reads as "a narrower kind of identifier"), `conditional` (or `lookup` when an external service
resolves the value), with the selector in `value_transformation`. A selector is a key, type or role the source
schema declares, a published accession namespace (e.g. INSDC sample accessions), or a written project convention.
The base score follows the evidence for the selector:
- declared by the source schema, or a published namespace: score as usual;
- a key or role convention written by this project (e.g. a `propertyID` contract that no one else publishes): base
  at most 0.60, because nothing outside the project guarantees that data providers use it;
- no selector at all (untyped values): don't assert the row. Make the target `external` and name the candidate.
Opt-in transport through a generic key/value carrier (e.g. an `additionalProperty` name agreed with a provider), and
targets that would need an invented role or link, stay `external`: the convention is documented in the no-match
row, not asserted as a mapping.

## Check every positive exactMatch and closeMatch row before you finish
Answer these three questions for each such row (not the `sssom:NoTermFound` rows), and write the answers into the
`comment` and `value_transformation`:
1. **Same thing, same referent?** Both fields record the same property of the same entity (sample, specimen,
   organism) and the same event or project. A sample's own project is not necessarily the sequencing project ENA
   asks for; a sample's name is not a GAL or specimen identifier, nor an ENA `alias` (the submitter's unique local
   name) unless the record designates it as such. If not, the row is `relatedMatch` or no row.
2. **Whole value?** The target takes the whole source value, possibly re-encoded. Writing an object as its own name
   or label (a Person → the person's name) re-encodes the whole value. Taking another part of it (the person's
   affiliation, a place's country) or a value selected by a key is `relatedMatch` (above).
3. **Meaning preserved?** Check that the conversion keeps the meaning the target asks for, at the chosen level.
   Representation changes are fine and are documented (an object written as its label, a date re-encoded, an
   offset converted to UTC for the same instant). A value that would lose target-relevant meaning (fractional
   seconds the target cannot store, free text that fits no allowed value, a name that matches only after dropping
   a qualifier) goes to the submitter or to review, and `value_transformation` says so. Never "truncate as needed".
A condition that a record or the submitter can confirm per value (the stage refers to the source organism at
collection; the identifier is typed as a ToLID) is a condition, not a different referent. At levels 1–2 it keeps
the predicate (`conditional` disposition); state what happens to values that fail it or fit no allowed value.
A target whose only candidate is conditional gets that conditional row, not `external`: the builder accepts one
decision per target, and the coverage report shows the field as `conditional`, so the submitter still sees it.
Also decide paired target fields explicitly: when the target has an ordinary and an "original" or earlier-event
variant (e.g. `collection date` and `original collection date`), or start and end variants, decide each in-scope
variant separately. For a positive row, state when a source value selects that variant; for a no-match row,
explain in `comment` what evidence is missing.

## base_confidence = evidence that the asserted predicate is right
Score the evidence for the chosen predicate, not the strength of the predicate. A well-supported `relatedMatch`
can score 0.9.
- 0.90–1.00: definitions and value types agree; unambiguous.
- 0.70–0.89: agree, with a documented caveat (format, coverage, an assumption).
- 0.50–0.69: plausible, but interpretation or a condition is needed.
- below 0.50: don't assert it. Make it a no-match, or mention the candidate in the no-match comment.
A row whose comment names a difference (a "Level N exactMatch:" type note, a lossy conversion, a referent that must
be confirmed) has a documented caveat, so it scores at most 0.89. Scores of 0.90 and above are for rows with no
caveat at all; between two independent schemas they are rare.
These bands, including the 0.50 floor, apply to `base_confidence` (the evidence). A weighting rule (e.g. inherited
properties × 0.75) is applied afterwards by the builder to produce `confidence`; a weighted `confidence` below 0.50
is expected and is not a reason to drop the row or the rule. Never type a weighted number by hand. Use a weighting
only when the use-case owner asked for one (`inherited_weight: 1` means none).

## Dispositions (curation column `disposition`)
- Positive rows: `direct` (copy, maybe reformat) · `conditional` (path, condition or conversion) · `lookup` (needs
  an external service, e.g. a taxonomy id from a name).
- No-match rows: `no-match` (source property without a target) · `external` (target field the submitter must
  supply from outside the source) · `gap` (target field with no known origin, unresolved).
- Disposition and predicate are independent: the predicate says how the meanings relate, the disposition what a
  converter must do. A `closeMatch` can need a `lookup` (free text → a controlled list); an `exactMatch` can be
  `conditional` (an event check).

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
  ex-situ specimen, gets its own `relatedMatch` row to the `original_*` field. Its condition: the record documents
  an earlier collection of *this same specimen or its source material* (a zoo, botanic-garden or culture-collection
  history), or the submitter confirms it; a founder's, parent's or population's origin does not count. Without
  that, the value goes to the ordinary field (or, when the record is unclear, to the submitter first). A purpose clause ("with the intention
  of sequencing") narrows the concept only at level 3. At levels 1–2 it changes nothing, and a condition is needed
  only where the event can really differ.
- No-match `comment`: why there's no target, and where the information lives instead (another set, a convention).
