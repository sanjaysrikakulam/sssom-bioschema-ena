# Predicates, confidence and dispositions

Rows always read **source property (subject) → target field (object)**. SKOS is applied to the *definitions* of
fields, so tell consumers not to draw OWL entailments from the result.

The examples below use neutral pairs (mostly **schema.org `Dataset` → DataCite Metadata Schema 4**, plus library,
museum and retail examples), so that they show the rule without deciding any row of your own mapping. Check every example against your own definitions; the same
words can mean something else in another schema.

Terms used below:
- **Referent**: the entity, role and event a field's value is about.
- **Carrier**: a generic property that can hold many kinds of value. Its definition either fixes the kind (an
  identifier, a link, an agent, a measurement that declares its quantity kind) or admits anything (free key/value
  notes, custom attributes). Only the first can feed a positive row; the second is transport ("Selected values
  from generic carriers").
- **Selector**: a key, type, role, relation-kind or event condition that picks, from a carrier or a broader
  property, the values the target asks for. It supplies meaning the source definition lacks; whether to assert
  such a row is the owner's choice ("Decide each row", step 3), and its row label follows "Dispositions". It may
  be declared by the source schema, a published namespace or a written project convention, or confirmed for the
  value by the record or the submitter (the confirmation picks among values the record holds; a value the
  submitter types in is submitter input). "No selector" means no condition that can be stated and checked at all,
  not "the source schema declares no type".
- **Guard**: a check the record or the submitter can satisfy. When the definitions already map the value (right
  event, right object, the value fits), the guard only confirms and the predicate stays; when it supplies meaning
  the definitions lack, it acts as a selector (step 3).
- **Disposition**: what a converter must do with the row ("Dispositions").

## Strictness levels

The owner chooses the level in pre-mapping (SKILL.md, phase 1). The default when nobody can be asked, level 3, is
the level least likely to overclaim equivalence, though a wrong referent or a wrong hierarchy predicate is still
possible.

| Level | A row is judged on | `exactMatch` when | Otherwise |
|---|---|---|---|
| 1, loose | term name + definition | the concepts are the same | broad / narrow / related by concept |
| 2, standard | level 1 + value types (ranges) | same concept, and the values carry over without losing what the target asks for: a shared value type (Text on both sides), or a representation-only conversion (object → its name or label, Date/DateTime → ISO text, a unit conversion) | `closeMatch` when the conversion can lose meaning (free text → a controlled list); broad / narrow / related by concept |
| 3, strict | level 2 + event, entity and purpose qualifiers, units, patterns, value lists | definitions, value types and constraints all agree, and values transfer unchanged or with a syntactic change | close / broad / narrow / related |

Rules at every level:
- **Same concept** means the field records the same thing. At levels 1–2, a purpose clause in one definition ("the
  language the text is written in *for this edition*") or a wording difference that does not change what is recorded
  ("title or name" vs "title") is not a scope difference. At level 3 it is.
- **Purpose clause or qualifier?** One test. If a record normally has one such thing and the target's extra
  clause only says what it is used for, the clause is a purpose clause: decide the predicate without it (at levels
  1–2). If the source holds several kinds and the target wants one of them, the clause is a qualifier → test 3,
  `narrowMatch`. Tie example (shops): source `shopEmail` "the shop's e-mail address" → target "e-mail address for
  order queries". A shop normally lists one address, and the clause says what it is for → purpose clause, level-2
  `exactMatch`. Source `emailAddresses` "the shop's e-mail addresses, each tagged with its purpose (orders, press,
  returns)" → the same target: the source holds several kinds and the target wants one → qualifier,
  `narrowMatch`, with the purpose tag that picks the entry as the condition.
- **A real difference in kind decides the predicate at every level:** a component of a structured value, a
  different event (an earlier loan, an earlier siting of a station), or a field that covers more or less. "Covers"
  means the scope of the concept, not the value formats a field accepts: a field that accepts more formats for the
  same concept is not broader.
- **An `exactMatch` whose value types differ carries a note.** The `comment` starts "Level N exactMatch:" and
  names the difference, and the `value_transformation` gives the conversion.
- **Conditions** make the row `conditional` (or `lookup` when the main path needs an external service:
  "Dispositions"). Whether a condition confirms (the predicate from the definitions at the chosen level stays) or
  selects (the ordered tests decide) is settled by "Definitions first" (next section).
- **Single values that do not fit** (a free-text value outside the allowed values, a time the target cannot
  store) don't change the predicate.

## Definitions first: does a condition select or confirm?
Decide the predicate from the two definitions *before* looking at any condition.
- **The definitions alone give a counterpart** (both define the same concept, or a component, a wider/narrower
  field, by the level rules): the predicate comes from them. Any check that this record's value really is that
  counterpart (it refers to the right object at the right time; the value is in the unit the target asks for;
  a single value fits) only **confirms**. The predicate from the definitions at the chosen level stays;
  disposition per "Dispositions".
- **The definitions alone give no counterpart**: the source property is a carrier whose definition fixes the kind
  (an identifier list, a generic link to other records, a list of measurements that each declare their kind), or
  its definition fits the target only for some kinds, roles, referents or events of value. A condition that picks
  those values **selects**; only then does the conditional-row rule apply (the predicate from the ordered tests
  below, asserted or left `external` per the owner's choice; "Conditional rows" below). A carrier whose
  definition admits anything (free key/value notes) is transport, not selection: no positive row ("Selected
  values from generic carriers").
Test: cover the condition with your hand. If the two definitions still say "same thing" (or "component of",
"wider than"), the condition confirms. If they no longer say anything, it selects.
Example (weather stations): source `sensorHeight` "height of the instrument above ground" → target "instrument
height". The definitions match; "only when the value refers to the instrument as installed at the time of the
reading, else the submitter says" confirms → the level-2 predicate stays. Source `measurements` "measurements
taken at the station; each entry declares its quantity kind from the station network's published list" →
target "instrument height": the definition says "a measurement", not which one; "only an entry whose declared
kind is instrument height" selects → a conditional row (here `narrowMatch`: the declared kind picks one kind of
measurement). A free `stationNotes` list (any key, any value) → the same target: no positive row, even with a
written key convention; it is transport.

## Predicate tests (apply in this order): the ordered tests
Test 1 is a gate: a pair that fails it gets no row. For a pair that passes, decide the predicate from the two
definitions: apply tests 2–6 once, in order, and take the **first** that applies. Conditions come after that
("Decide each row", step 3); a condition that selects sends the pair through tests 3–6 again. The order matters: a pair that passes test 3 is `narrowMatch` even
if its values also overlap. Terms: in test 3, a **kind** means every target value is a source value of one kind and
the target has nothing outside the source; a **derivation** means the target asks for a derived-from relation, not a
field whose description merely mentions where something came from. "Adds meaning" is semantic: a validation rule,
a value format or a required serialisation in the target is not added meaning. Writing a whole object as its own
name or label is test 2 (re-encoding the whole value), not a component. A target that is broader on the source's own
concept is test 4 even when its description adds exclusions (filter those values). Test 5 is for value sets where
each side has values the other lacks. Where two tests seem to apply, the first one wins. Tie example at level 2
(weather stations): source "wind direction" in degrees → target "wind direction" in degrees or as a compass point:
test 2 applies (same concept, degrees carry over), so the wider format menu never reaches test 4.

| # | Test | Predicate | Example (schema.org Dataset → DataCite 4) |
|---|---|---|---|
| 1 | The referent and the source path are established: by the two definitions, by a guard the record or the submitter can satisfy ("Conditional rows"), or by the published definition of a nested type (pin it; if it cannot be pinned, say "definition not pinned" in the comment). Otherwise | no row | — |
| 2 | Same concept, and the level's value test passes (table above) | `skos:exactMatch` | `headline` → `title` (Text on both sides); at level 2 also `creator` (Person/Organization) → `creatorName` (the object written as its name) and `inLanguage` → `language` (written as its BCP 47 code) |
| 3 | The target adds meaning the source lacks, or is a part or a kind of the source value ("the qualifier wins"; a purpose clause is not a qualifier: "Purpose clause or qualifier?" above): an earlier event, a start or end position, a derivation, a specific role or kind of relation that a generic property does not name; a component the source structure names; an identifier picked by its type label | `skos:narrowMatch` | a generic date that may refer to any event → `date` with `dateType=Issued`; `distribution` (DataDownload) → `format` (the download's `encodingFormat`, a component); `version` → a minor-version field (a part of the version string); a generic "other number" list → an ISBN field (only values typed as an ISBN) |
| 4 | The target covers a broader concept that includes the source | `skos:broadMatch` | `license` → `rights` (which also covers other rights statements) |
| 5 | Value sets of the same kind that only overlap (neither contains the other), or the same concept where the conversion can lose meaning (level 2: free text → a controlled list) | `skos:closeMatch` | `license` (free text or URL) → `rightsIdentifier` (an SPDX identifier from a fixed list); `genre` → `resourceType` (overlapping vocabularies) |
| 6 | A different value reached through a lookup or a confirmed alias, or related but different things | `skos:relatedMatch` | `inLanguage` as a language name → a language-code field through a code list; a nickname the submitter confirms as an author's registered name |

`narrowMatch` says the **target** is the narrower concept (rows read source → target). Parts and kinds count as
hierarchy here: the SKOS Primer (§2.3) allows part-whole and kind-of links under broader/narrower, and this reading
tells a consumer more than `relatedMatch` does. This is the default; record a different reading (e.g. parts as
`relatedMatch`) only if the use-case owner asks for one. Write the extraction path in `value_transformation`.

**Selected values from generic carriers.** A carrier property can hold many kinds of value. First test what its
own definition admits:
- **The definition fixes the kind** (an identifier, a link to another record, an agent, a measurement that
  declares its quantity kind): the carrier may take a label contract. A type label, key or role picks the value,
  as below.
- **The definition admits anything** (free key/value notes, custom attributes): the carrier is **transport**. It
  stays a no-match row, even with a written key convention and even under "assert", because nothing in the source
  definition says what a value is; the convention would supply all of the meaning.

For a carrier whose definition fixes the kind: when a target field takes only one kind (a DOI, an ISBN), the
narrower meaning comes from the key, type or role that selects the value, not from the property: test 3,
`narrowMatch`, with the selector in `value_transformation`; the disposition follows "Dispositions". Never
`exactMatch`, even when every value seen so far was of that kind. **Whether you assert it depends on the owner's
recorded choice for conditional rows** ("Conditional rows" below): with "assert", write the row as described here;
with "external", the target stays `external` (an owner-declined candidate, "Dispositions") and the no-match comment
names the carrier and the selector that would pick the value. A selector is a key, type or role the source schema declares, a published identifier namespace (e.g.
`https://doi.org/`), a written project convention, or a kind, role, relation or event that the record or the
submitter confirms for the value. The base score follows the evidence for the selector:
- declared by the source schema, or a published namespace: score by the ordinary bands;
- a key or role convention written by this project (e.g. a `PropertyValue.propertyID` value that no one else
  publishes) that supplies semantic evidence the mapping needs: cap at 0.60 ("Conditional rows"), because
  nothing outside the project guarantees that data providers use it;
- no selector at all (no condition that can be stated and checked: no label, no convention, no confirmation):
  don't assert the row under either choice. The target gets a no-match row (`external` or `gap`, "Dispositions")
  that names the candidate.
A project-written key contract is allowed when the owner chose to assert selectors, the carrier's definition fixes
the kind, and the contract states kind, issuer and referent (which label value feeds which field, who issues it, what it identifies;
it covers only the record's own identifiers, a linked object's field takes the linked object's identifier, "Linked items"); an arbitrary agreed
key name alone is no selector, so it gives no positive row ("Conditional rows"). Extracting a verified identifier of a published namespace from
a URL or text is selection (test 3); resolving it to a different value is a lookup (test 6). A generic role or
relation feeding a specific field, with a condition the record or submitter can satisfy, is not invented: under
"assert" it is an eligible conditional row ("Generic roles and relations"). Only a role or link asserted with no such
condition (no per-record or submitter confirmation) is invented; such a target gets no positive row (`external` or
`gap`, "Dispositions") and the candidate is named in the no-match row.

## Referent check: before any positive row
Run this on every candidate pair before writing a positive row of any predicate:
- **Same thing on both sides.** Both fields describe the same entity: the record or the object (a catalogue
  record's "date modified" is not the book's printing date; a weather station's install date is not the date of a
  reading). Same role (an author is not an editor), same event (below). If the
  referents differ and coincide only for some records, the row is at most a conditional row with a
  check someone can make (a selector, subject to the owner's choice: "Decide each row", step 3); with no
  documented path between the two referents, no row.
- **One point or one date never feeds both a start and an end field**, nor both an ordinary and an earlier-event
  variant (the first and the last point of one ordered path are different values). A stated rule routes each
  value to one of them. An interval given as one value has two ends: they may feed a start and an end field as
  components (`joint`).
- **Start and end positions need an ordered path.** A start and an end position come from the first and the last
  point of one ordered path (a line, a track, a route) whose point order the record or the submitter confirms as
  the order of the event; a path drawn the other way would swap them. Never from an area, a single point or
  several paths. The start and end rows are `joint` (all from the same path).
- **A name or title field is not a part or a place field.** An object's name ("Teapot with lid") does not feed a
  "component" field; an exhibition title does not feed "venue"; a shop's display name does not feed "store
  location". Take part and place values from fields that record parts and places.
- **Two readings of one definition.** When a source definition can be read two ways that send its value to
  different target fields, record both readings and ask the owner. If nobody can be asked, take the literal
  reading (what the definition's own words say, not what is usual for typical records) and flag it as your call
  in the row comment and the protocol. Example (library): source "the place where the copy is kept" → the literal
  reading feeds the target's "current shelf location", not its "place of acquisition", even if most copies never
  moved. This does not override "Earlier-event variants": when the target has both an ordinary and an
  earlier-event field, the default reading goes to the ordinary field, and a documented earlier event goes to a
  conditional earlier-event row. If a human-made crosswalk of the same two schemas exists, compare it with yours
  row by row and turn each difference into an owner question.

## Decide each row: the questions
Ask these in this order for every candidate (source property → target field). They apply the ordered tests
above: step 1 is the test-1 gate, step 2 is tests 2–6 from the definitions at the chosen level (a component is
test 3, after the whole-value re-encoding of test 2), and step 3 classifies conditions; a selecting condition sends
the pair through tests 3–6 again in order (usually test 3; test 5 still applies when the selected values only
overlap the target's). Steps 1 and 2 read the two definitions only; checks and conditions come in step 3
("Definitions first"). The strictness level and the
owner's answer on conditional rows are recorded in pre-mapping; the owner's answer matters only in step 3.

**Step 1. Referent, scope, components.**
- *Referent* (Referent check above): same entity, role and event on both sides? Stop with no row only when
  there is no documented path between the two referents. A candidate that refers to another event or another
  related object goes on to the selector test in step 3 (earlier-event and other explicitly eligible related
  cases), not to "no row"; so does one whose referent coincides only for some records (a shop's supplier that,
  for some products, is also the manufacturer).
- *Scope*: what does each field record? At levels 1–2 ignore purpose clauses and wording that does not change
  what is recorded. Mixed definitions are decided by the declared scope of each field: if the target's declared
  scope includes the whole of what the source records, it is the same concept or subsumption (step 2); if the
  source mixes readings and only one matches the target's declared scope, it is a selector (step 3).
- *Component*: whole value, or one component of a structured value (the currency of a price, the minor number of
  a software version)? A component → `narrowMatch` (test 3), with the path in `value_transformation`. Base 0.80 when the path gives the component directly;
  lower (≈0.70–0.75) when it also needs a list conversion or several parts that are often missing. When a
  component row also needs an earlier-event condition, the event evidence limits the component's score.
  Components valid only together → `joint`: name the partner row and say whether the pairing comes from the
  target or from a recorded project rule.

**Step 2. The predicate from the definitions, at the chosen level.** For a whole value with the same referent:

| Level | `exactMatch` when | `closeMatch` when |
|---|---|---|
| 1 | the concepts are the same | not used; otherwise broad / narrow / related by concept |
| 2 | same concept, and a shared value type or a representation-only conversion (object → its name, Date → ISO text, a unit conversion); comment "Level 2 exactMatch:" naming the difference | same concept, but the conversion can lose meaning (free text → a fixed list) |
| 3 | definitions, value types, event, purpose, units, patterns and value lists all agree; values transfer unchanged or with a syntactic change | same concept, but any non-syntactic conversion (a unit, an object → its name, free text → a list) |

Subsumption is decided here, not later. When one definition lists kinds the other lacks and the other lists
none the first lacks, it is subsumption: `broadMatch` (target wider) or `narrowMatch` (target narrower), at every
level. When each side has kinds the other lacks, it is overlap (test 5, `closeMatch`).
Quoting the extra kind in the comment does not make the row exact. Source values the target excludes are
values to filter, not a reason to weaken the predicate. A different event (the target's earlier-event field) is
not a counterpart the source definition establishes: decide it in step 3.

**Step 3. Only then: does a check confirm that counterpart, or supply what the source definition lacks?**
Cover the condition with your hand ("Definitions first").
- *No check needed*: the value is copied as it is or only re-formatted, and nothing can fail → the predicate
  from steps 1–2, disposition `direct` ("Dispositions").
- *The check confirms*: steps 1–2 gave a counterpart, and the check makes sure this value is it → the predicate
  from the definitions at the chosen level stays, asserted under either owner choice ("Definitions first"). The
  one confirmation that goes into `value_transformation` is event routing on the ordinary field of an event pair
  (the target has an ordinary and an earlier-event field): the value goes to the ordinary field unless a
  documented earlier event sends it to the earlier-event row, which is a selector (next point). A plain value
  check (a regex, a value list, a registration, the unit, a single value that fits) goes to the converter notes.
- *The check selects*: the source definition does not establish the target's kind, role, referent or event, and
  the condition supplies it (a type label on a generic identifier, one reading of a mixed property, some values
  of a general category, a role, a kind of relation or an earlier event that the record or the submitter
  confirms per record, a referent that coincides only for some records, another explicitly eligible related
  object) → the predicate from the ordered tests (usually
  `narrowMatch`: the condition supplies the qualifier the target adds), the condition in `value_transformation`,
  asserted or left `external` per the owner's choice ("Conditional rows"; earlier events: "Earlier-event
  variants").
- Name who checks: the record, the submitter, review, or a lookup. No condition that can be stated and checked
  → no positive row; the target gets a no-match row, `external` when its value has a known outside origin, `gap` when
  that is unresolved ("Dispositions"), with the candidate named. A value with no type label and no confirmation is
  never routed by its shape; self-references never count.

**Step 4. Does a selector rest on a convention this project writes?** (which label value feeds which field, who
issues it, what it identifies.) Cap `base_confidence` at 0.60 when a selector convention the project writes
supplies semantic evidence the mapping needs (0.50 is typical when that convention is the only selector).
Validation, routing and combination rules score by the ordinary bands. Record the convention in the protocol's
conventions file and cite it in the row. A selector published outside the project scores by the bands, typically 0.55–0.60 when
a per-value verification is still needed. Under "assert", a convention that is not written yet is not a reason
for `external` when the carrier's definition fixes the kind: write it ("Conditional rows"). A carrier whose
definition admits anything stays a no-match row with or without a convention ("Transport").

**Step 5. Combination.** First: is the value valid only together with another row (which may feed another field)?
→ `joint`, partner named (step 1), even when it is the only row for its field. Otherwise one row → `alone`; several →
`alternative` with a precedence order (the same-concept row first, rows selected from more general properties after
it, except where "Per property or per claim" bars the general property) or pooled into one text. When several eligible joint groups can feed the same fields, each row's
`value_transformation` names its joint partners and the precedence between the groups. ("combination" below.)

**Step 6. Score** the evidence for the chosen predicate (bands below). Typical: same concept with a documented
caveat 0.80–0.85; component 0.70–0.80 (event evidence limits a component's score); earlier-event variant
0.60; selected kind or confirmed role 0.50–0.60 (0.60 when the source is already the target's kind of link and only a qualifier
is missing, 0.55 when only some of a broader property's values qualify); the cap of step 4 where it applies.

## Conditional rows
The owner's answer to the conditional-rows question (SKILL.md, phase 1) decides rows whose condition selects:
- **Assert**: each eligible selector row gets the predicate from the ordered tests, disposition per
  "Dispositions", the condition in `value_transformation`, the score per "Decide each row", steps 4 and 6. You
  write the project conventions these rows need: derive each from the target field's definition, the source's
  generic carrier (e.g. its type-label slot) and, if pinned, the issuer's scheme; record it in the protocol's
  conventions file; cap base at 0.60; list it as your own call in the decisions to confirm (SKILL.md, "Before
  you report done"). For a carrier whose definition fixes the kind, a missing convention is never a reason for
  `external`. A carrier whose definition admits anything is transport and stays a no-match row; an agreed key name
  does not change that ("Transport").
- **External** (don't assert): such targets stay `external` (an owner-declined candidate, "Dispositions"); the
  no-match comment names the candidate and its condition.
Rows the definitions support (step 3, "confirms") keep their predicate under both choices. Under "assert", a
target whose only candidate is conditional gets that row, not `external`. A target is `external` only after all its
candidates were considered. The builder accepts several positive rows for one target, but no no-match row next to
a positive row. The coverage report rates the field by its best candidate ("combination"). Kinds of selector:
- **Typed values from generic carriers**: "Selected values from generic carriers" above.
- **Transport.** A carrier whose definition admits anything (free key/value notes, custom attributes) gives the
  target no positive row, under either owner choice and even with a written key convention ("Selected values from
  generic carriers"). For a carrier whose definition fixes the kind, a positive row needs evidence that the
  selector establishes the target's meaning: a published or source-defined type, or an eligible project key
  contract that states kind, issuer and referent; an agreed key name alone is not enough.
- **Earlier-event variants and start/end variants.** An earlier event (an object's earlier loan, a station's
  earlier siting) gets its own `narrowMatch` row only when the owner chose to assert selectors and the target
  defines a field for that kind of earlier event and object. Condition: the record or the submitter shows the
  value belongs to an earlier event of an object the target's definition, or a recorded project rule, counts;
  base about 0.60. The ordinary field gets a value only when the source definition supports the default event
  (the record names this event, or says nothing about another one); signs of another event → the submitter
  first. A value shown to belong to a different event with no eligible row, or a documented earlier value that
  fails the target's limit on which objects count, goes to review or the submitter, never to the ordinary field.
  A purpose clause is not a different event (it narrows only at level 3). Start and end fields come only from an
  ordered path ("Referent check").
- **Generic roles and relations** (an agent property such as "curator", "editor" or "creditedTo"; a generic link
  such as "see also"). Such a property feeds a field for a specific role or kind of relation only when three
  things hold. The record or the submitter confirms that role or relation for this item. The target's form can be
  met. No more specific source property is defined for that role or relation (next point). If the link carries no
  relation kind, someone has to supply it: the record elsewhere, or the submitter. Predicate: `narrowMatch`
  (test 3: the role or relation is the qualifier the source lacks). A value the submitter types in separately is
  submitter input, not a transfer.
  - *Per property or per claim.* For a target field that has a single purpose, a generic link or role property
    never stands in for a more specific source property that the source defines for that purpose. The check is per
    property: if the source has the dedicated property, the generic one does not feed that field. A source property
    whose name gives the purpose counts as the dedicated property for that purpose, even when its definition is as
    generic as a sibling's (`translator` defined only as "a person credited on the work"). For a pooled
    free-text field, the check is per claim: a claim that has its dedicated property comes from it, and other
    claims may still come from the generic property. Example (library): a record has `translator` and a generic
    `creditedPerson`. Target "translator name" → only `translator` feeds it. A pooled "credits" field may take both.
  - *Example (museum objects)*: a generic "see also" link → target "exhibited alongside" (the other object's
    accession number, as text): only when the record or the submitter says the two objects were shown together in
    an exhibition of this object; a link of any other kind feeds nothing.
  - *One agent per role*: two target fields that describe one role (a name and its affiliation) take their
    values from the same agent; an affiliation the target ties to the role needs evidence that the organisation
    acted in that role.
  - *Linked items*: an identifier for a linked item's field (an earlier edition, the original of a reproduction)
    comes from the linked item, never from this record's own identifiers, and is picked by its type label or
    confirmed by the submitter, not by its shape.
  - *Target side*: a generic free-text relation or role field on the target (a "related objects" note) does not
    repeat a claim that has its own target field (a donor already in the donor field) when the pooled field's
    definition does not ask for that kind of claim. A claim the pooled field's definition asks for may also fill it
    (a "credits" field for everyone credited takes the translator too).
- **External pass.** After the first pass, list every target still `external` or `gap` with its candidate source
  properties. Before keeping one, check each pattern: a component of a source value; a typed identifier from a
  generic carrier, for the record's own identifier fields only (a field that identifies a linked or related object
  is never fed from the record's own identifiers; it needs the linked object's identifier, "Linked items"); an earlier event of the same object; an ordered path (start/end); a role or relation with a
  confirmation; a lookup through an external service. Follow every type each candidate's range allows, through
  the nested types' properties, down to the values. Re-evaluate each candidate with the full rubric (questions
  above). Keep `gap` while the origin of the value is unresolved. For each newly accepted candidate, remove the no-match rows its positive row
  contradicts (the builder rejects a no-match row next to a positive row for the same entity) and recompute
  combination and precedence. A carrier whose definition admits anything (free key/value notes) stays a no-match
  row ("Transport").

## Check every positive exactMatch and closeMatch row before you finish
Answer these three questions for each such row (not the `sssom:NoTermFound` rows), and write the answers into the
`comment` and `value_transformation`:
1. **Same thing, same referent?** Both fields record the same property of the same entity and the same event,
   project or role. Examples of different referents: the dataset's own funder vs the funder of the project it
   belongs to; a record's display name vs an identifier or local accession the target asks for, unless the record
   designates the name as that identifier. If the referent differs: when it coincides only for some records and a
   check can confirm it, decide it as a selector (step 3, test 3); when there is a lookup or a confirmed alias,
   `relatedMatch` (test 6); otherwise no row. Then compare what each field covers: when one definition lists
   kinds the other lacks (a target "rights: a licence *or any other rights statement*" for a source "licence"),
   the wider field is the broader concept, and the row is `broadMatch` or `narrowMatch` at every level. Quoting
   the extra kind in the comment is not enough: it decides the predicate.
2. **Whole value?** The target takes the whole source value, possibly re-encoded. Writing an object as its own name
   or label (a Person → the person's name) re-encodes the whole value. Taking another part of it (a download's
   file format, a price's currency) or a value selected by a key is `narrowMatch` (test 3), not exact or close.
3. **Meaning preserved?** The conversion keeps the meaning the target asks for, at the chosen level.
   Representation changes are fine (an object written as its label, a date re-encoded). Single values that would
   lose target-relevant meaning don't change the predicate.
A condition that only confirms a counterpart the definitions already give is not a different referent; whether
the row is asserted follows "Conditional rows".
Also decide paired target fields explicitly: when the target has an ordinary and an earlier-event
variant, or start and end variants (e.g. a loan's start and end dates), decide each in-scope variant separately. For a positive
row, state when a source value selects that variant; for a no-match row, explain in `comment` what evidence is
missing.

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
- Positive rows, **one rule, stated here only** (other sections refer to it): `lookup` whenever the main path
  needs an external service, also for a selector row; `conditional` when the main path can succeed locally but needs a check, selection or a
  conversion that can fail; `direct` for unconditional copies or re-formatting. Examples of what makes a local
  path `conditional`: an object that may lack a name, a value outside the declared range, a regex or list to
  meet, event routing. A fallback to an external service (a rate service when a price is in another currency) does not
  make the row `lookup`; the main path decides.
- No-match rows: `no-match` (source property without a target) · `external` (target field whose value has a
  known origin outside the source, e.g. the submitter or another system) · `gap` (unresolved: nobody knows yet
  where the value comes from). Decide a target field in this order: a source path after the external-pass
  checklist ("Conditional rows") → a positive row; none, and you can name where the value comes from → `external`
  (a holdings form's "date received": the library's acquisitions system); none, and you cannot → `gap` (a station
  form's "calibration certificate number" that no source or named system records). A target field with a named
  source candidate that the owner chose not to assert (a conditional row under "external") is `external`, with the
  candidate named in the comment.
- Disposition and predicate are independent: the predicate says how the meanings relate, the disposition what a
  converter must do. A `closeMatch` can need a `lookup` (free text → a controlled list); an `exactMatch` can be
  `conditional` (an event check).

## combination (positive rows)
- `alone`: the only row that feeds its target, with no required partner (a required partner makes it `joint`).
- `alternative`: several rows feed the same target. The `value_transformation` names the precedence order, or
  that the values are pooled into one text. A list of alternatives without a precedence is ambiguous for a
  converter.
- `joint`: the value is valid only together with the rows named in the `value_transformation`, which may feed
  another target (an amount and its currency from one price, or neither). Name the partner rows, and say whether
  the pairing comes from the target's definition or from a recorded project rule.
- A single-valued target fed by several rows needs a rule that yields one value (precedence, or one combined text).
The coverage report rates a target by its best candidate: alone/alternative rows count individually, joint
rows count at their weakest.

## Writing transformations and comments
- `value_transformation`: what SKILL.md phase 3 defines (path, conversion in a few words, the condition that
  selects the target field, the joint or precedence partner); value handling goes to the optional converter
  notes. Entries are separated by ` || ` in the curation file (exported joined with ` ; `), e.g.
  `Offer.priceSpecification.price → decimal || joint with the priceCurrency row`.
- `comment`: the curation rationale, i.e. why this predicate and score, quoting the decisive words of both definitions.
- Event and entity: check that both sides are about the same event (acquisition, creation, release) and the same
  entity (the record, the physical object); a different event follows "Earlier-event variants".
- No-match `comment`: why there's no target, and where the information lives instead (another set, a convention).

## Worked checks (library catalogue → union-catalogue holdings form)
**"Assert" branch.** Source `otherNumber` (a generic list; each value has a free `otherNumberType`
label) → target `shelfmark`. Referent: both identify this copy in the holding library.
Definitions first: `otherNumber` alone gives no counterpart (it could be an ISBN, a barcode, a former
shelfmark), so the condition *selects* the kind (steps 3, 4). The project writes the convention "type
label `shelfmark`, issued by the holding library,
identifies the copy" in `protocol/conventions.md`. Owner chose "assert" → `narrowMatch` (one kind of number), disposition per
"Dispositions", base 0.50, `value_transformation`: "Only a value whose otherNumberType is 'shelfmark' (convention in
protocol/conventions.md: that label means a number the holding library issued for this copy)". Comment: why the label, not the list, decides: a number from this list could
name another copy or another kind of number, and only the project's own convention ties the label to the
copy.

**"External" branch.** Same pair, but the owner chose "external". No positive row; `shelfmark` gets an
`external` no-match row (an owner-declined candidate, "Dispositions") whose comment reads "Candidate: otherNumber, a value typed 'shelfmark' (project
convention, not asserted by the owner's choice)". The external pass leaves it so.

**A guard that only confirms (retail).** Source `netWeight` "weight of the product without its packaging"
(QuantitativeValue) → target "net weight in grams". Definitions first: both record the net weight of the product
as sold, so they give a counterpart; a unit conversion is representation-only → level-2 `exactMatch` (comment
"Level 2 exactMatch: QuantitativeValue → grams"). The check "the value is for one unit as sold, not for a
multipack or the shipping carton; otherwise the submitter says" only confirms: the predicate stays, disposition
per "Dispositions", and the row is asserted under either owner choice.

**A selector (museum objects).** Source `creditLine` (free text on how the museum acquired the object: "Gift of
…", "Purchased from …", "On loan from …") → target "donor". Definitions first: the credit line records the
terms on which the museum holds the object, not who gave it; only a gift's credit line names a donor, so the source definition does not
establish the target's role. The condition "only a credit line that states a gift; the giver's name taken from
it" selects → `narrowMatch` (the role is the qualifier), disposition per
"Dispositions", asserted only if the owner chose to assert selectors, otherwise `external` with `creditLine` named as candidate.

**An earlier event (museum loans).** Source `loanDate` "the date the object was lent" → a loan form with "loan
date" (this loan) and "previous loan date" (an earlier loan of the same object). Definitions first: `loanDate` and
"loan date" record the same event, so the ordinary field gets the level-2 `exactMatch` (comment "Level 2
exactMatch: Date → ISO text"). The default reading goes there: the record names this loan or says nothing about
another one. Disposition `conditional` (event routing). "Previous loan date": the source definition does not say
which loan, so the condition "the record or the submitter shows the date belongs to an earlier loan of this
object" selects → `narrowMatch` (the earlier event is the qualifier), `conditional`, base about 0.60, asserted
only if the owner chose to assert selectors, otherwise `external` with `loanDate` named as candidate. One date
never feeds both fields; a date shown to belong to another event with no eligible row goes to review or the
submitter ("Earlier-event variants").

**An ordered path (ship's log).** Source `track` "the voyage's route as a line of points" → a voyage form with
"start point" and "end point". Definitions first: the first and the last point of the line are components, but
the definition does not say that the points run in the order sailed; a line drawn the other way would swap them.
The condition "the record (a time on each point) or the submitter confirms the point order as the order sailed"
selects which end is the start → `narrowMatch` for each row (test 3: a component, and the start or end the target
adds), disposition `conditional`, combination `joint` (both rows from the same track, or neither). Asserted only
if the owner chose to assert selectors, otherwise `external` with `track` named as candidate. An area, a single
point or several tracks feed neither field ("Referent check").
