# Mapping protocol (GBH2026 checklist answers)

Protocol version: 1.4.2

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
| C7 | Document location — Mapping | mapping/versions/1.4.2/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv |  |
| D7 | Document location — Review | review/review_record.md |  |
| E7 | Document location — Hosting | deferred | Filled when the phase takes place. |
| F7 | Document location — Maintenance | deferred | Filled when the phase takes place. |
| B8 | Document version — Premapping | protocol 1.4.1 (2026-12-08; 1.0 revised after reviews 01-03; 1.4 sets strictness level 2, chosen by the use-case owner; 1.4.1 and 1.4.2 after reviews 04-05) |  |
| C8 | Document version — Mapping | mapping set 1.4.2 (2026-12-08; first output 1.0.0) |  |
| D8 | Document version — Review | reviewed 1.0.0, 1.1.0, 1.2.0, 1.4.0, 1.4.1 (rounds 01-05); 1.3.0, 1.3.1 and 1.4.2 unreviewed | Decision provisional (1 of 2 independent reviewers); see review/review_record.md. |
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
| C10 | Nature / If applicable, what is the license? | https://creativecommons.org/licenses/by/4.0/ |  |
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
| C9 | output file (versioned) | mapping/versions/1.0.0/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv | First output 1.0.0 (kept unchanged). Revised after reviews 01-03: mapping/versions/1.1.0/, 1.2.0/, 1.3.0/; 1.3.1/ adds a header note on no-match rows; 1.4.0/ applies strictness level 2; 1.4.1/ and 1.4.2/ apply the review-04 and review-05 triage (comparisons in mapping/comparison/). |

## Review

| Cell | Question | Answer | Note |
|---|---|---|---|
| C2 | 1st output file | mapping/versions/1.4.1/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv (round 05, re-review; round 04 on 1.4.0; earlier rounds: 1.0.0, 1.1.0, 1.2.0) |  |
| C3 | Resource / People * | Reviewer 1: Codex CLI 0.170.0, model gpt-6.2-sol (AI, read-only). Reviewer 2: human, pending. | Only one independent reviewer so far, so the decision is provisional (1 of 2). See review/review_record.md. |
| C4 | Resource / date & time (completed) | 2026-12-08 |  |
| C5 | Nature / is the mapping in the agreed format | yes | Both TSVs pass the pinned SSSOM 1.0.0 schema check and the project rules. |
| C6 | Nature / were all concepts mappable | no | 40 source properties have no ERC000053 counterpart; 17 target fields need submitter input (1.3.0). |
| C7 | Nature / were all mappings accurate | no | Rounds 4-5 (level 2) found transfer rules that could give wrong values; fixed in 1.4.1 and 1.4.2; 1.4.2 is unreviewed. |
| C8 | Nature / is the use case addressable | yes | The conditional crosswalk can guide ENA submissions, given submitter evidence and external lookups. |
| C9 | Feedback loop / Select the appropriate answer based on review outcome | If no - minor changes needed -> update protocol | Rounds 01-03: major route, protocol 1.1, 1.2, 1.3. Rounds 04-05: the reviewer proposed the major route; the curator (AI agent) took the minor route as its own call, chose the conservative rules and bumped the protocol to 1.4.1 and 1.4.2 (review/mapping-review-0{4,5}-triage.md). The owner should confirm these choices. |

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
