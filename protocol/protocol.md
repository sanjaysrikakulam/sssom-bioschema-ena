# Mapping protocol (GBH2026 checklist answers)

Protocol version: 1.8.1

## Top sheet

| Cell | Question | Answer | Note |
|---|---|---|---|
| B2 | Date — Premapping | 2026-12-08 |  |
| C2 | Date — Mapping | 2026-12-08 |  |
| D2 | Date — Review | 2026-12-08 |  |
| E2 | Date — Hosting | deferred | Hosting not done in this exercise; to be decided by the participant. |
| F2 | Date — Maintenance | deferred | Maintenance starts after hosting. |
| B3 | Participant name* — Premapping | TODO: participant name |  |
| C3 | Participant name* — Mapping | TODO: participant name; AI assistance: Claude Code (claude-opus-5-5) |  |
| D3 | Participant name* — Review | Codex CLI (AI reviewer); human reviewer pending |  |
| E3 | Participant name* — Hosting | deferred | Filled when the phase takes place. |
| F3 | Participant name* — Maintenance | deferred | Filled when the phase takes place. |
| B4 | Institution* (optional) — Premapping | TODO: institution |  |
| C4 | Institution* (optional) — Mapping | TODO: institution |  |
| D4 | Institution* (optional) — Review | n/a (AI reviewer); human reviewer pending |  |
| E4 | Institution* (optional) — Hosting | deferred | Filled when the phase takes place. |
| F4 | Institution* (optional) — Maintenance | deferred | Filled when the phase takes place. |
| B5 | Participant id * — Premapping | TODO: ORCID |  |
| C5 | Participant id * — Mapping | TODO: ORCID |  |
| D5 | Participant id * — Review | n/a (AI reviewer); human reviewer pending |  |
| E5 | Participant id * — Hosting | deferred | Filled when the phase takes place. |
| F5 | Participant id * — Maintenance | deferred | Filled when the phase takes place. |
| B6 | Participant role (optional)* — Premapping | use case owner |  |
| C6 | Participant role (optional)* — Mapping | mapping creator (AI-assisted) |  |
| D6 | Participant role (optional)* — Review | reviewer 1 of 2 (AI); reviewer 2 (human) pending |  |
| E6 | Participant role (optional)* — Hosting | deferred | Filled when the phase takes place. |
| F6 | Participant role (optional)* — Maintenance | deferred | Filled when the phase takes place. |
| B7 | Document location — Premapping | protocol/protocol.md; protocol/use_case.md |  |
| C7 | Document location — Mapping | mapping/versions/1.7.1/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv |  |
| D7 | Document location — Review | review/review_record.md |  |
| E7 | Document location — Hosting | deferred | Filled when the phase takes place. |
| F7 | Document location — Maintenance | deferred | Filled when the phase takes place. |
| B8 | Document version — Premapping | protocol 1.8.1 (2026-12-10; 1.0 revised after reviews 01-03; 1.4 sets strictness level 2, chosen by the use-case owner; 1.4.1 and 1.4.2 after reviews 04-05; 1.5 (2026-12-09) adds P10 conditional rows, chosen by the use-case owner; 1.5.1 and 1.5.2 narrow P10 after reviews 06-07; 1.6.0 (2026-12-09, owner decisions after comparing with the curated sheet) adds the P9 ordered predicate tests, generic roles/relations with confirming guards, P11 start/end from a GeoShape line, P12 pinned nested type definitions, and the itemLocation ruling; 1.6.1 applies the curator fixes from review 08 and owner decisions 43A-45A; 1.6.2 the curator fixes from review 09; 1.7.0 (owner decisions Q42-A, Q46-A) reads a component or a typed identifier, and a start or end point, as narrowMatch; 1.7.1 the curator fixes from review 10, in a third fix round approved by the owner; 1.7.2 the curator fixes from review 11 (event classification before conflicts, relationship kinds and clause order, identifier label contract, line order to the submitter), in a fourth fix round approved by the owner; 1.7.3 the curator fixes from review 12 (P5 before P11 for paired values, specimen identity by scheme and value, elevation conversion precision), in a fifth fix round approved by the owner; 1.7.4 the curator fixes from review 13 (P5 other-event and unlabelled-value cases, P11 pointing to P5, specimen identity by namespace, ambiguous written identifiers), in a sixth fix round approved by the owner, the last before the human review; 1.8.0 (owner decision B) limits the protocol to keys; rules that decide keys and predicates stay, value handling moved to docs/converter-notes.md, outside the mapping's scope; 1.8.1 (owner decision 3b) reads tolid from alternateIdentifier only) |  |
| C8 | Document version — Mapping | mapping set 1.7.2 (2026-12-10; first output 1.0.0) |  |
| D8 | Document version — Review | reviewed 1.0.0, 1.1.0, 1.2.0, 1.4.0, 1.4.1, 1.4.3, 1.4.4, 1.5.0, 1.5.1, 1.5.2, 1.6.0, 1.6.1, 1.6.2, 1.6.3, 1.6.4, 1.6.5 (rounds 01-14; 06, 07 and 09-14 diff reviews); 1.3.0, 1.3.1, 1.4.2, 1.4.5, 1.7.0, 1.7.1 and 1.7.2 unreviewed (1.7.0 applies owner decision B, key-level scope; no pair, predicate or score changed; 1.7.1 applies owner decision 3b, removing identifier -> tolid; 1.7.2 sets the alternateIdentifier -> tolid combination to alone) | Decision provisional (1 of 2 independent reviewers); see review/review_record.md. |
| E8 | Document version — Hosting | deferred | Filled when the phase takes place. |
| F8 | Document version — Maintenance | deferred | Filled when the phase takes place. |

## Pre-mapping

| Cell | Question | Answer | Note |
|---|---|---|---|
| C3 | Context / descriptive use case for this mapping | protocol/use_case.md |  |
| C4 | Context / Are there existing mappings for this use case or similar? | no | Prior-art search 2026-12-08, see protocol/prior_art.md. |
| C5 | Context / If so, why are they unsuitable? | No mapping between BioSchemas BioSample and ENA ERC000053 found; related work (Bioschemas spreadsheet crosswalks, BioSamples additionalProperty export, NFDI4Biodiversity ABCD mappings) does not cover it. See protocol/prior_art.md. |  |
| C6 | Nature / Is it a one-off solution or will it be maintained? | to be determined later | Decision belongs to the participant/stakeholders. |
| C7 | Nature / What type of hosting solution will be used | Locally | Files are kept in the local project folder for now. |
| C8 | Nature / If applicable, what is the hosting location? | deferred | No hosting location chosen yet (participant decision). |
| C9 | Nature / Have you decided on a license? | yes |  |
| C10 | Nature / If applicable, what is the license? | https://creativecommons.org/licenses/by/4.0/ | CC BY 4.0 for the mapping files, proposed by the agent and confirmed by the participant on 2026-12-10. |
| C11 | Nature / How will you share the protocol | not applicable | Protocol is shared together with the mapping set (protocol/protocol.md and this workbook); no separate channel. |
| C12 | Sustainability / If applicable, how will you incorporate feedback, refine & update | To be decided by the participant (e.g. GitHub issues on the repository that will host the set). |  |
| C13 | Nature / Does the mapping involve any standard or established vocabulary as source? | yes |  |
| C14 | Nature / What is the source? * | https://bioschemas.org/types/BioSample/0.2-DRAFT |  |
| C15 | Nature / Does the mapping involve any standard or established vocabulary as target? | yes |  |
| C16 | Nature / What is the target? * | https://www.ebi.ac.uk/ena/browser/view/ERC000053 |  |
| C17 | Scope / What will the solution look like? | SSSOM |  |
| C18 | Scope / What are the relationships between source and target terms? (semantic terms to be used) | using a vocabulary | SKOS predicates at strictness level 2 (protocol P9, chosen by the use-case owner on 2026-12-08): judged on term name, definition and value types; exactMatch also when value types differ only in representation, with a note in comment. Levels 1 and 3 are described in protocol/conventions.md. |
| C19 | Scope / If applicable, which relationships will be used? | http://www.w3.org/2004/02/skos/core# (exactMatch, closeMatch, narrowMatch, broadMatch, relatedMatch); https://w3id.org/semapv/vocab/ (justification); https://w3id.org/sssom/NoTermFound |  |
| C20 | Scope / Will the mapping be manual or automated? | human-in-the-loop | AI agent drafts each row from the source definitions; a second AI model reviews adversarially; human sign-off pending. Protocol 1.1-1.3 add event semantics, identifier-evidence rules, combination semantics and the value_transformation/disposition/combination extension slots (review/mapping-review-0N-triage.md, protocol/conventions.md). |
| C21 | Scope / Source - identify the concepts to be mapped | All 60 properties on the BioSample 0.2-DRAFT type page (7 own, 5 BioChemEntity, 37 Sample, 11 Thing): inventory/source_properties.tsv |  |
| C22 | Scope / Target - identify the concepts to be mapped | All 42 ERC000053 fields (10 mandatory, 3 recommended, 29 optional): inventory/target_fields.tsv; plus 6 ENA sample-object core fields: inventory/ena_sample_core_fields.tsv |  |

## Mapping

| Cell | Question | Answer | Note |
|---|---|---|---|
| C3 | Protocol / source | https://bioschemas.org/types/BioSample/0.2-DRAFT |  |
| C4 | Protocol / target | https://www.ebi.ac.uk/ena/browser/view/ERC000053 |  |
| C5 | Technical / platform | Claude Code (claude-opus-5-5) curation into mapping/curation.*.tsv; assembled and validated with .claude/skills/sssom-crosswalk-mapping/scripts (build_sssom.py, validate_sssom.py against SSSOM 1.0.0) |  |
| C6 | Resource / People * | TODO: participant ORCID |  |
| C7 | Resource / date & time (completed) | 2026-12-08 |  |
| C8 | Resource / time taken | about 1 hour of curation compute plus tooling (single session) |  |
| C9 | output file (versioned) | mapping/versions/1.0.0/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv | First output 1.0.0 (kept unchanged). Revised after reviews 01-03: mapping/versions/1.1.0/, 1.2.0/, 1.3.0/; 1.3.1/ adds a header note on no-match rows; 1.4.0/ applies strictness level 2; 1.4.1/ and 1.4.2/ apply the review-04 and review-05 triage; 1.4.3/ applies three owner decisions (protocol 1.5); 1.4.4/ and 1.4.5/ apply the review-06 and review-07 triage; 1.5.0/ applies owner decisions (protocol 1.6.0); 1.5.1/ and 1.5.2/ apply the review-08 and review-09 triage; 1.6.0/ applies owner decisions Q42-A and Q46-A; 1.6.1/ applies the review-10 triage; 1.6.2/ adds the test records (mapping/test_records.tsv), no row change (comparisons in mapping/comparison/). |

## Review

| Cell | Question | Answer | Note |
|---|---|---|---|
| C2 | 1st output file | mapping/versions/1.6.5/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv (round 14, re-review of 1.6.5, the last AI round; 1.7.0 (owner decision B: key-level scope, value handling moved to docs/converter-notes.md) is not reviewed by the AI loop, the human reviewer is next; round 13 on 1.6.4, round 12 on 1.6.3, round 11 on 1.6.1 and 1.6.2, round 10 on 1.5.2 and 1.6.0, round 09 on 1.5.1, round 08 on 1.5.0; earlier rounds: 1.0.0, 1.1.0, 1.2.0, 1.4.0, 1.4.1, 1.4.3, 1.4.4) |  |
| C3 | Resource / People * | Reviewer 1: Codex CLI 0.170.0, model gpt-6.2-sol (AI, read-only). Reviewer 2: human, pending. | Only one independent reviewer so far, so the decision is provisional (1 of 2). See review/review_record.md. |
| C4 | Resource / date & time (completed) | 2026-12-10 |  |
| C5 | Nature / is the mapping in the agreed format | yes | Both TSVs pass the pinned SSSOM 1.0.0 schema check and the project rules. |
| C6 | Nature / were all concepts mappable | no | 37 source properties have no ERC000053 counterpart; 1 target field (depth) has no source and 41 have conditional rows that need evidence or the submitter's confirmation (1.6.2). |
| C7 | Nature / were all mappings accurate | no | Rounds 4-5 (level 2) found transfer rules that could give wrong values; fixed in 1.4.1 and 1.4.2; 1.4.3 applies three owner decisions (protocol 1.5), reviewed in round 06; 1.4.4 and 1.4.5 apply the triage of rounds 06-07 (protocol 1.5.1-1.5.2). 1.5.0 applies owner decisions after the comparison with the curated sheet (protocol 1.6.0); rounds 08-09 (major route, no critical finding) led to fix rounds 1.5.1 and 1.5.2 (protocol 1.6.1-1.6.2); 1.6.0 applies the owner's decisions Q42-A and Q46-A (protocol 1.7.0; 16 rows closeMatch -> narrowMatch); round 10 (major, no critical) re-reviewed 1.5.2 and 1.6.0; 1.6.1 applies its triage in a third fix round the owner approved; 1.6.2 adds test records; round 11 (major, no critical) re-reviewed both, and 1.6.3 applies its findings (event routing, relationship output, identifier evidence) in a fourth fix round the owner approved; round 12 (major, no critical) re-reviewed 1.6.3; 1.6.4 applies its findings (P5/P11 routing of paired values, specimen identity, elevation precision, pinned lookup evidence) in a fifth fix round the owner approved; round 13 (major, no critical) re-reviewed 1.6.4; 1.6.5 fixes its findings (paired events between P5 and P11, specimen identity by namespace) in a sixth fix round the owner approved; round 14, the last AI round (major, no critical), re-reviewed 1.6.5 and found that P5's Default and Other-event cases still disagree for paired events and that specimen identity can still rest on an institution rather than the issuing collection; no fix round follows (owner decision), so these go to the human reviewer (review/mapping-review-14-triage.md). Owner decision B (2026-12-10) then closed findings 1, 2 and 4 as value handling, outside the mapping's scope, and listed them as open items in docs/converter-notes.md; 1.7.0 (protocol 1.8.0) shortens the rows to key level with no pair, predicate or score changed and is unreviewed by the AI loop; the human reviewer is next. |
| C8 | Nature / is the use case addressable | yes | The conditional crosswalk can guide ENA submissions, given submitter evidence and external lookups. |
| C9 | Feedback loop / Select the appropriate answer based on review outcome | If no - minor changes needed -> update protocol | The answer gives the route taken after the latest fix round (round 13: fix round 1.6.5, protocol 1.7.4, approved by the owner), not the reviewer's proposal (major). Rounds 01-03: major route, protocol 1.1, 1.2, 1.3. Rounds 04-05: the reviewer proposed the major route; the curator (AI agent) took the minor route as its own call, chose the conservative rules and bumped the protocol to 1.4.1 and 1.4.2 (review/mapping-review-0{4,5}-triage.md). The owner should confirm these choices. Rounds 06-07: minor route, protocol 1.5.1 and 1.5.2. Rounds 08-10: the reviewer proposed the major route; owner decisions and curator fixes updated the protocol to 1.6.1, 1.6.2 and 1.7.1; after round 10 the owner approved a third fix round (1.6.1). Round 11: the reviewer proposed the major route; the owner approved a fourth fix round (1.6.3, protocol 1.7.2; review/mapping-review-11-triage.md). Round 12: major route proposed; the owner approved a fifth fix round (1.6.4, protocol 1.7.3; review/mapping-review-12-triage.md). Round 13: major route proposed; the owner approved a sixth fix round (1.6.5, protocol 1.7.4) and one more diff review (round 14), after which the AI review loop stops and remaining findings go to the human reviewer (review/mapping-review-13-triage.md). Round 14: major route proposed (no critical); the owner stopped the AI loop; remaining findings go to the human reviewer (review/mapping-review-14-triage.md). Owner decision B (2026-12-10): key-level scope, set 1.7.0 and protocol 1.8.0; value handling moved to docs/converter-notes.md; 1.7.0 is unreviewed, the human reviewer is next. |

## Hosting

| Cell | Question | Answer | Note |
|---|---|---|---|
| C2 | approved output | deferred | Hosting deferred: not part of this exercise; participant decides location, licence statement and uploader. |
| C3 | Nature / What is the license | deferred | Hosting deferred: not part of this exercise; participant decides location, licence statement and uploader. |
| C4 | Nature / How have you shared the protocol information | deferred | Hosting deferred: not part of this exercise; participant decides location, licence statement and uploader. |
| C5 | Nature / How have you shared the use case | deferred | Hosting deferred: not part of this exercise; participant decides location, licence statement and uploader. |
| C6 | Nature / Is the feedback mechanism activated | deferred | Hosting deferred: not part of this exercise; participant decides location, licence statement and uploader. |
| C7 | Resource / Person who uploaded the file | deferred | Hosting deferred: not part of this exercise; participant decides location, licence statement and uploader. |
| C8 | Resource / date & time ( upload completed) | deferred | Hosting deferred: not part of this exercise; participant decides location, licence statement and uploader. |

## Maintenance

| Cell | Question | Answer | Note |
|---|---|---|---|
| C2 | Sustainability / What is your mechanism to get feedback | deferred | Maintenance deferred until hosting; feedback route and commitment to be decided by the participant. |
| C3 | Sustainability / What is the committment to maintaining this mapping | deferred | Maintenance deferred until hosting; feedback route and commitment to be decided by the participant. |
| C4 | Resource / Feedback mechanism clear to users | deferred | Maintenance deferred until hosting; feedback route and commitment to be decided by the participant. |
| C5 | Resource / Is there a mechanism in place to process the feedback? | deferred | Maintenance deferred until hosting; feedback route and commitment to be decided by the participant. |
