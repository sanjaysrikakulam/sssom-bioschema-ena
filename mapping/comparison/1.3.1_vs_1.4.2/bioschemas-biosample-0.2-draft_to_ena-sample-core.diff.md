# Comparison: version 1.3.1 → 1.4.2

- Old: `bioschemas-biosample-0.2-draft_to_ena-sample-core.v1.3.1.sssom.tsv` (version 1.3.1, 10 rows)
- New: `bioschemas-biosample-0.2-draft_to_ena-sample-core.v1.4.2.sssom.tsv` (version 1.4.2, 10 rows)
- Changed rows: 3 · Added rows: 0 · Removed rows: 0

Rows are matched on (subject_id, object_id).

## Header changes

| Key | Old | New |
|---|---|---|
| comment | (1) Weighting agreed with the use-case owner: for properties inherited from Sam… | (1) Weighting agreed with the use-case owner: for properties inherited from Sam… |
| mapping_set_version | 1.3.1 | 1.4.2 |
| mapping_tool | LLM-assisted curation (Claude Code, model claude-opus-5-5); adversarial review … | LLM-assisted curation (Claude Code, model claude-opus-5-5); adversarial review … |

## Predicate counts

| Predicate | 1.3.1 | 1.4.2 |
|---|---|---|
| skos:exactMatch | 0 | 3 |
| skos:closeMatch | 3 | 0 |
| skos:broadMatch | 1 | 1 |
| skos:narrowMatch | 0 | 0 |
| skos:relatedMatch | 6 | 6 |
| no-match rows (sssom:NoTermFound) | 0 | 0 |

## Changed rows

| Row | Field | Old | New |
|---|---|---|---|
| scientificName → SCIENTIFIC_NAME (bioschemastypesdrafts:scientificName → ENASAMPLEXSD:SAMPLE/SAMPLE_NAME/SCIENTIFIC_NAME) | predicate_id | skos:closeMatch | skos:exactMatch |
| scientificName → SCIENTIFIC_NAME (bioschemastypesdrafts:scientificName → ENASAMPLEXSD:SAMPLE/SAMPLE_NAME/SCIENTIFIC_NAME) | value_transformation | (text, see below) | (text, see below) |
| scientificName → SCIENTIFIC_NAME (bioschemastypesdrafts:scientificName → ENASAMPLEXSD:SAMPLE/SAMPLE_NAME/SCIENTIFIC_NAME) | comment | (text, see below) | (text, see below) |
| description → DESCRIPTION (schema:description → ENASAMPLEXSD:SAMPLE/DESCRIPTION) | predicate_id | skos:closeMatch | skos:exactMatch |
| description → DESCRIPTION (schema:description → ENASAMPLEXSD:SAMPLE/DESCRIPTION) | comment | (text, see below) | (text, see below) |
| name → TITLE (schema:name → ENASAMPLEXSD:SAMPLE/TITLE) | predicate_id | skos:closeMatch | skos:exactMatch |
| name → TITLE (schema:name → ENASAMPLEXSD:SAMPLE/TITLE) | value_transformation | (text, see below) | (text, see below) |
| name → TITLE (schema:name → ENASAMPLEXSD:SAMPLE/TITLE) | comment | (text, see below) | (text, see below) |

## Added rows

None.

## Removed rows

None.

## Text changes

### Header: comment

- Old: (1) Weighting agreed with the use-case owner: for properties inherited from Sample, BioChemEntity or Thing, confidence = base_confidence x 0.75 (rounded half-up to 3 decimals); BioSample's own properties keep the base score. (2) Draft provenance: rows were drafted by an AI agent (Claude Code, claude-opus-5-5) and checked in adversarial review rounds 01, 02 and 03 by a second AI model (Codex CLI, gpt-6.2-sol; see review/); no human has curated or reviewed them yet, hence semapv:UnspecifiedMatching and empty author_id/reviewer_id. Promotion to semapv:ManualMappingCuration is allowed only after a human curator has checked, and where needed corrected, every row (protocol P8); reviewing alone is not curation. Under SSSOM 1.1 (pre-release) these rows would carry semapv:LLMBasedMatching; sssom-py maps that value to semapv:UnspecifiedMatching when enforcing 1.0. (3) Identifiers: source IRIs are kept exactly as declared in the BioSchemas JSON-LD; the BioSample file uses https://discovery.biothings.io/..., the Sample file http://... (two prefixes). Markup using "@context": "https://schema.org" expands names to http://schema.org/<name>; row comments carry an identity note where these differ. Where the JSON-LD and the type page list different ranges, the JSON-LD range is the declared one; values of a page-only type are accepted and the row comment flags the conflict. ENASAMPLEXSD:<element path> object ids are minted by this project from SRA.sample.xsd paths at the pinned webin-xml commit (ENA issues none). (4) SKOS predicates are applied to field definitions; do not draw OWL entailments from them. Value-level mappings (controlled value lists) are out of scope. (5) Extension slots: base_confidence = evidence score before weighting; disposition = direct \| conditional \| lookup (positive) or no-match \| external \| gap; combination (protocol P7) = alone (only row for its target) \| alternative (several rows feed one target; value_transformation gives the precedence or pooling and the conflict rule) \| joint (valid only together with the rows named in value_transformation, possibly for another target, e.g. latitude and longitude from one point); value_transformation = how values move (path, conversion, condition), separate from the curation rationale in comment. (6) Scope authority is the type page roster; the BioSample JSON-LD names its parent class https://discovery.biothings.io/ns/bioschemastypesdrafts/Sample while the Sample JSON-LD declares the class and its properties under http://; the join from schema.org-context markup to these IRIs is a convention of this crosswalk. (7) CC-BY 4.0 covers this mapping contribution; the source definitions keep their own terms. mapping_set_id is a provisional, unregistered w3id IRI. (8) Event semantics (protocol 1.2/1.3, P5): dateCollected, locationOfOrigin and environmentalSystem fill the ordinary collection fields only when the record or the submitter states that they describe the submission collection event (collection of the material submitted for sequencing, with the intention of sequencing); a documented earlier origin of an ex-situ specimen (wild or not) fills the original_* fields; dates must be real calendar dates that match the target regex. (9) Identifier evidence (protocol 1.3, P6): typed identifier rows follow the propertyID contract in protocol/conventions.md; untyped identifiers are never routed; identifier/alternateIdentifier identify the sample itself, so voucher and source-material IDs are not taken from them. Conflicting verified evidence blocks fallback rows (P7). (10) mapping_tool_version is the version of the sssom-crosswalk-mapping skill scripts that assembled and validated the set; the drafting and review tools are named in mapping_tool. (11) No-match rows: sssom:NoTermFound in subject_id or object_id means the entity has no counterpart in the other source under any predicate (exact, close, broad, narrow or related). skos:exactMatch on these rows follows the SSSOM example file (examples/schema/no_term_found.sssom.tsv); SSSOM 1.0 does not prescribe a predicate, and the meaning comes from NoTermFound. The reason is in disposition (no-match, external, gap) and comment; mapping_cardinality is 1:0 or 0:1.
- New: (1) Weighting agreed with the use-case owner: for properties inherited from Sample, BioChemEntity or Thing, confidence = base_confidence x 0.75 (rounded half-up to 3 decimals); BioSample's own properties keep the base score. (2) Draft provenance: rows were drafted by an AI agent (Claude Code, claude-opus-5-5). A second AI model (Codex CLI, gpt-6.2-sol; see review/) reviewed versions 1.0.0, 1.1.0 and 1.2.0 in rounds 01-03, 1.4.0 in round 04 and 1.4.1 in round 05; 1.4.2 (fixes from round 05) is unreviewed. The strictness level (2) and the predicates of five main-set rows (sex, environmentalSystem, collector, dateCollected, collectionMethod) are decisions of the use-case owner (protocol 1.4); the other rows are the agent's. No human has curated or reviewed the rows yet, hence semapv:UnspecifiedMatching and empty author_id/reviewer_id. Promotion to semapv:ManualMappingCuration is allowed only after a human curator has checked, and where needed corrected, every row (protocol P8); reviewing alone is not curation. Under SSSOM 1.1 (pre-release) these rows would carry semapv:LLMBasedMatching; sssom-py maps that value to semapv:UnspecifiedMatching when enforcing 1.0. (3) Identifiers: source IRIs are kept exactly as declared in the BioSchemas JSON-LD; the BioSample file uses https://discovery.biothings.io/..., the Sample file http://... (two prefixes). Markup using "@context": "https://schema.org" expands names to http://schema.org/<name>; row comments carry an identity note where these differ. Where the JSON-LD and the type page list different ranges, the JSON-LD range is the declared one; values of a page-only type are accepted and the row comment flags the conflict. ENASAMPLEXSD:<element path> object ids are minted by this project from SRA.sample.xsd paths at the pinned webin-xml commit (ENA issues none). (4) SKOS predicates are applied to field definitions; do not draw OWL entailments from them. Value-level mappings (controlled value lists) are out of scope. (5) Extension slots: base_confidence = evidence score before weighting; disposition = direct \| conditional \| lookup (positive) or no-match \| external \| gap; combination (protocol P7) = alone (only row for its target) \| alternative (several rows feed one target; value_transformation gives the precedence or pooling and the conflict rule) \| joint (valid only together with the rows named in value_transformation, possibly for another target, e.g. latitude and longitude from one point); value_transformation = how values move (path, conversion, condition), separate from the curation rationale in comment. (6) Scope authority is the type page roster; the BioSample JSON-LD names its parent class https://discovery.biothings.io/ns/bioschemastypesdrafts/Sample while the Sample JSON-LD declares the class and its properties under http://; the join from schema.org-context markup to these IRIs is a convention of this crosswalk. (7) CC-BY 4.0 covers this mapping contribution; the source definitions keep their own terms. mapping_set_id is a provisional, unregistered w3id IRI. (8) Event semantics (protocol 1.4.2, P5): ENA's 'with the intention of sequencing' states a purpose and is not checked. Values are routed one by one: a value identified as describing the collection of this sample, or (by default) one with no evidence either way, fills the ordinary collection fields; evidence of another event (ex-situ, banked or derived specimen) or conflicting values -> the submitter says which event and value first; a value documented as an earlier collection of this same specimen or its source material fills only the original_* fields, and the ordinary value is asked for separately. Dates must be real calendar dates that match the target regex. (9) Identifier evidence (protocol 1.3, P6): typed identifier rows follow the propertyID contract in protocol/conventions.md; untyped identifiers are never routed; identifier/alternateIdentifier identify the sample itself, so voucher and source-material IDs are not taken from them. Conflicting verified evidence blocks fallback rows (P7). (10) mapping_tool_version is the version of the sssom-crosswalk-mapping skill scripts that assembled and validated the set; the drafting and review tools are named in mapping_tool. (11) No-match rows: sssom:NoTermFound in subject_id or object_id means the entity has no counterpart in the other source under any predicate (exact, close, broad, narrow or related). skos:exactMatch on these rows follows the SSSOM example file (examples/schema/no_term_found.sssom.tsv); SSSOM 1.0 does not prescribe a predicate, and the meaning comes from NoTermFound. The reason is in disposition (no-match, external, gap) and comment; mapping_cardinality is 1:0 or 0:1. (12) Strictness level 2 (protocol 1.4, P9, with the single-value rule of 1.4.1-1.4.2; chosen by the use-case owner): predicates are judged on term name, definition and value types. exactMatch when the concept is the same and the values carry over without losing what the target asks for (a shared value type, or a representation-only conversion such as object -> name or Date -> ISO text); such rows say 'Level 2 exactMatch' in comment. closeMatch when a conversion can lose meaning (free text -> controlled list). Purpose clauses and conditions do not change the predicate; they stay in value_transformation. Components, different events and broader/narrower coverage keep related/broad/narrow. Levels 1 (name + definition) and 3 (strict, protocol 1.0-1.3) are described in protocol/conventions.md.

### Header: mapping_tool

- Old: LLM-assisted curation (Claude Code, model claude-opus-5-5); adversarial review rounds by Codex CLI 0.170.0 (model gpt-6.2-sol), recorded in review/; no human review yet; assembled and validated with the sssom-crosswalk-mapping skill scripts
- New: LLM-assisted curation (Claude Code, model claude-opus-5-5); adversarial review rounds 01-05 by Codex CLI 0.170.0 (model gpt-6.2-sol), recorded in review/; no human review yet; assembled and validated with the sssom-crosswalk-mapping skill scripts

### scientificName → SCIENTIFIC_NAME (bioschemastypesdrafts:scientificName → ENASAMPLEXSD:SAMPLE/SAMPLE_NAME/SCIENTIFIC_NAME): value_transformation

- Old: Text, DefinedTerm.name or TaxonName.name -> the name registered in INSDC Taxonomy (or accepted synonym) for the same resolved TAXON_ID ; keep informative ranks and qualifiers; drop higher-rank prefixes only when they are not part of the registered name
- New: Text, DefinedTerm.name or TaxonName.name -> as is when it is a name or synonym tracked in INSDC Taxonomy for the resolved TAXON_ID; drop a leading higher-rank prefix (e.g. 'Apidae') only when that taxon is in the lineage of the resolved TAXON_ID and the remaining name is registered; a prefix that conflicts with the lineage -> review ; not registered, or registered only after removing qualifiers (subspecies, cf., aff.) -> review; never substitute another name automatically

### scientificName → SCIENTIFIC_NAME (bioschemastypesdrafts:scientificName → ENASAMPLEXSD:SAMPLE/SAMPLE_NAME/SCIENTIFIC_NAME): comment

- Old: Both hold the organism's scientific name; BioSchemas mentions the full classification, ENA expects the name tracked in INSDC Taxonomy. The differences are value form, not meaning. Identity note: declared as https://discovery.biothings.io/ns/bioschemastypesdrafts/scientificName; markup using the schema.org context expands to http://schema.org/scientificName. Range note: JSON-LD ranges Text\|DefinedTerm; type page lists DefinedTerm\|Text\|TaxonName.
- New: Level 2 exactMatch (protocol P9): both hold the organism's scientific name. The ranges differ only in representation: ENA takes text; BioSchemas allows Text (shared), DefinedTerm or TaxonName, which convert to their name. ENA expects a name or synonym tracked in INSDC Taxonomy; the transformation checks the supplied name and sends any name that would change meaning to review instead of replacing it. Was closeMatch in protocol 1.0-1.3. Identity note: declared as https://discovery.biothings.io/ns/bioschemastypesdrafts/scientificName; markup using the schema.org context expands to http://schema.org/scientificName. Range note: JSON-LD ranges Text\|DefinedTerm; type page lists DefinedTerm\|Text\|TaxonName.

### description → DESCRIPTION (schema:description → ENASAMPLEXSD:SAMPLE/DESCRIPTION): comment

- Old: Both are free text about the sample; ENA's description also invites origin and isolation method, which the source may or may not contain. Inherited from Thing: confidence = base_confidence x 0.75.
- New: Level 2 exactMatch (protocol P9): both are free text describing the sample; ENA's definition also invites origin and isolation method, which does not change what is recorded. Was closeMatch in protocol 1.0-1.3. Inherited from Thing: confidence = base_confidence x 0.75.

### name → TITLE (schema:name → ENASAMPLEXSD:SAMPLE/TITLE): value_transformation

- Old: Text -> as is; several names or languages -> pick one by a documented preference (e.g. English, shortest descriptive)
- New: Text -> as is; several names or languages -> pick one by a documented preference (e.g. English, shortest descriptive) ; a name that is too long or not descriptive enough to call out the record (e.g. only an internal code) -> the submitter supplies a title

### name → TITLE (schema:name → ENASAMPLEXSD:SAMPLE/TITLE): comment

- Old: Both are a short human-readable name used to display and search the sample record ('The name of the item' vs 'Short text that can be used to call out sample records'). Inherited from Thing: confidence = base_confidence x 0.75.
- New: Level 2 exactMatch (protocol P9): both are a human-readable name used to display and search the sample record ('The name of the item' vs 'Short text that can be used to call out sample records in search results or in displays'); both take text. Was closeMatch in protocol 1.0-1.3. Inherited from Thing: confidence = base_confidence x 0.75.
