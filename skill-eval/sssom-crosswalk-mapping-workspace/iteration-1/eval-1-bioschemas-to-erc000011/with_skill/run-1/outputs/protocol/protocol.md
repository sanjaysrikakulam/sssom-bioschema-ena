# Mapping protocol (GBH2026 checklist answers)

Protocol version: 1.1

## Top sheet

| Cell | Question | Answer | Note |
|---|---|---|---|
| B2 | Date — Premapping | 2026-12-08 |  |
| C2 | Date — Mapping | 2026-12-08 |  |
| D2 | Date — Review | 2026-12-08 |  |
| E2 | Date — Hosting | deferred | Not published; the use-case owner decides where and when. |
| F2 | Date — Maintenance | deferred | Maintenance starts after publication. |
| B3 | Participant name* — Premapping | TODO: use-case owner (GBH2026 participant) name |  |
| C3 | Participant name* — Mapping | Claude Code (AI agent, model claude-opus-5-5); TODO: responsible GBH2026 participant |  |
| D3 | Participant name* — Review | Claude Code self-check (same model as curator); TODO: two independent reviewers |  |
| E3 | Participant name* — Hosting | deferred | Hosting has not happened; filled when it does. |
| F3 | Participant name* — Maintenance | deferred | Maintenance has not happened; filled when it does. |
| B4 | Institution* (optional) — Premapping | TODO |  |
| C4 | Institution* (optional) — Mapping | TODO |  |
| D4 | Institution* (optional) — Review | TODO |  |
| E4 | Institution* (optional) — Hosting | deferred | Hosting has not happened; filled when it does. |
| F4 | Institution* (optional) — Maintenance | deferred | Maintenance has not happened; filled when it does. |
| B5 | Participant id * — Premapping | TODO: ORCID |  |
| C5 | Participant id * — Mapping | TODO: ORCID of responsible participant (the AI agent has none) |  |
| D5 | Participant id * — Review | TODO: reviewer ORCIDs |  |
| E5 | Participant id * — Hosting | deferred | Hosting has not happened; filled when it does. |
| F5 | Participant id * — Maintenance | deferred | Maintenance has not happened; filled when it does. |
| B6 | Participant role (optional)* — Premapping | use case owner (scope); AI curator drafted the protocol |  |
| C6 | Participant role (optional)* — Mapping | mapper (AI agent) |  |
| D6 | Participant role (optional)* — Review | reviewer (AI self-check, provisional) |  |
| E6 | Participant role (optional)* — Hosting | deferred | Hosting has not happened; filled when it does. |
| F6 | Participant role (optional)* — Maintenance | deferred | Maintenance has not happened; filled when it does. |
| B7 | Document location — Premapping | protocol/use_case.md, protocol/prior_art.md, protocol/checklist_answers.yaml |  |
| C7 | Document location — Mapping | mapping/bioschemas-biosample-0.2-draft_to_ena-erc000011.sssom.tsv |  |
| D7 | Document location — Review | review/review_record.md |  |
| E7 | Document location — Hosting | deferred | Hosting has not happened; filled when it does. |
| F7 | Document location — Maintenance | deferred | Maintenance has not happened; filled when it does. |
| B8 | Document version — Premapping | protocol 1.1 (2026-12-08; 1.0 before review 01) |  |
| C8 | Document version — Mapping | mapping set 1.1.0 (2026-12-08), snapshots mapping/versions/1.0.0 and 1.1.0 |  |
| D8 | Document version — Review | review 01 on set 1.0.0 / protocol 1.0 (2026-12-08) |  |
| E8 | Document version — Hosting | deferred | Hosting has not happened; filled when it does. |
| F8 | Document version — Maintenance | deferred | Maintenance has not happened; filled when it does. |

## Pre-mapping

| Cell | Question | Answer | Note |
|---|---|---|---|
| C3 | Context / descriptive use case for this mapping | protocol/use_case.md |  |
| C4 | Context / Are there existing mappings for this use case or similar? | unknown | Offline run; search mapping registries before publishing. |
| C5 | Context / If so, why are they unsuitable? | No fresh search was possible (offline). Known candidates (BioSchemas descriptions, BioSamples attribute conventions, crosswalks to other ENA checklists such as ERC000053) do not give a property-level crosswalk to ERC000011; see protocol/prior_art.md. |  |
| C6 | Nature / Is it a one-off solution or will it be maintained? | to be determined later | Designer's call; the user has not decided. |
| C7 | Nature / What type of hosting solution will be used | Locally | Designer's call: files kept locally until the use-case owner picks a host (e.g. GitHub). |
| C8 | Nature / If applicable, what is the hosting location? | deferred | No hosting location chosen; use-case owner decides. |
| C9 | Nature / Have you decided on a license? | other | Designer's call: CC-BY 4.0 proposed for the mapping contribution; awaiting user confirmation. |
| C10 | Nature / If applicable, what is the license? | https://creativecommons.org/licenses/by/4.0/ |  |
| C11 | Nature / How will you share the protocol | deferred | Protocol currently local (protocol/); sharing route decided with hosting. |
| C12 | Sustainability / If applicable, how will you incorporate feedback, refine & update | Review findings are triaged in review/mapping-review-NN-triage.md; fixes bump mapping_set_version and protocol_version before a rebuild; every version is snapshotted under mapping/versions/<v>/. |  |
| C13 | Nature / Does the mapping involve any standard or established vocabulary as source? | other | BioSchemas is an established community effort, but BioSample 0.2-DRAFT and Sample 0.3-DRAFT are draft types. |
| C14 | Nature / What is the source? * | https://bioschemas.org/types/BioSample/0.2-DRAFT |  |
| C15 | Nature / Does the mapping involve any standard or established vocabulary as target? | yes |  |
| C16 | Nature / What is the target? * | https://www.ebi.ac.uk/ena/browser/view/ERC000011 |  |
| C17 | Scope / What will the solution look like? | SSSOM |  |
| C18 | Scope / What are the relationships between source and target terms? (semantic terms to be used) | using a vocabulary |  |
| C19 | Scope / If applicable, which relationships will be used? | http://www.w3.org/2004/02/skos/core# (exactMatch, closeMatch, broadMatch, narrowMatch, relatedMatch); sssom:NoTermFound for unmapped entities |  |
| C20 | Scope / Will the mapping be manual or automated? | human-in-the-loop | AI agent drafts, scripts assemble and validate; human curation/review still pending (rows are semapv:UnspecifiedMatching). |
| C21 | Scope / Source - identify the concepts to be mapped | BioSchemas BioSample 0.2-DRAFT: scientificName, sex, developmentalStage, anatomicalStructure (own); dateCollected, collector, locationOfOrigin, environmentalSystem (from Sample 0.3-DRAFT); identifier, name (from Thing). inventory/source_properties.tsv |  |
| C22 | Scope / Target - identify the concepts to be mapped | All 30 fields of ENA checklist ERC000011 (2 mandatory: collection date, geographic location (country and/or sea)). inventory/target_fields.tsv |  |

## Mapping

| Cell | Question | Answer | Note |
|---|---|---|---|
| C3 | Protocol / source | https://bioschemas.org/types/BioSample/0.2-DRAFT (10 properties) |  |
| C4 | Protocol / target | https://www.ebi.ac.uk/ena/browser/view/ERC000011 |  |
| C5 | Technical / platform | LLM-assisted curation (Claude Code, claude-opus-5-5) of mapping/curation.main.tsv; assembled, validated and reported with the sssom-crosswalk-mapping skill scripts (build_sssom.py, validate_sssom.py, coverage_report.py) |  |
| C6 | Resource / People * | TODO: responsible participant name + ORCID; curation drafted by AI agent Claude Code |  |
| C7 | Resource / date & time (completed) | 2026-12-08 |  |
| C8 | Resource / time taken | about 1 hour (single agent session) |  |
| C9 | output file (versioned) | mapping/versions/1.0.0/bioschemas-biosample-0.2-draft_to_ena-erc000011.sssom.tsv (v1.0.0, first output); current v1.1.0 |  |

## Review

| Cell | Question | Answer | Note |
|---|---|---|---|
| C2 | 1st output file | mapping/versions/1.0.0/bioschemas-biosample-0.2-draft_to_ena-erc000011.sssom.tsv (set 1.0.0, protocol 1.0); fixed in set 1.1.0 / protocol 1.1 |  |
| C3 | Resource / People * | Claude Code (claude-opus-5-5) self-check only; not independent; 0 of 2 required independent reviewers | PROVISIONAL: decision rests on a self-check; two independent reviewers still required (narrative guide). |
| C4 | Resource / date & time (completed) | 2026-12-08 |  |
| C5 | Nature / is the mapping in the agreed format | yes |  |
| C6 | Nature / were all concepts mappable | no |  |
| C7 | Nature / were all mappings accurate | other | No remaining error found by the self-check; needs independent confirmation. |
| C8 | Nature / is the use case addressable | other | Both mandatory fields fillable under conditions; ENA core TAXON_ID/SCIENTIFIC_NAME need a separate set. |
| C9 | Feedback loop / Select the appropriate answer based on review outcome | If no - minor changes needed -> update protocol | Applied: protocol 1.1, set 1.1.0 (review/mapping-review-01-triage.md). Final route open until two independent reviews. |

## Hosting

| Cell | Question | Answer | Note |
|---|---|---|---|
| C2 | approved output | deferred | Nothing published yet; use-case owner decides. |
| C3 | Nature / What is the license | deferred | Nothing published yet; use-case owner decides. |
| C4 | Nature / How have you shared the protocol information | deferred | Nothing published yet; use-case owner decides. |
| C5 | Nature / How have you shared the use case | deferred | Nothing published yet; use-case owner decides. |
| C6 | Nature / Is the feedback mechanism activated | deferred | Nothing published yet; use-case owner decides. |
| C7 | Resource / Person who uploaded the file | deferred | Nothing published yet; use-case owner decides. |
| C8 | Resource / date & time ( upload completed) | deferred | Nothing published yet; use-case owner decides. |

## Maintenance

| Cell | Question | Answer | Note |
|---|---|---|---|
| C2 | Sustainability / What is your mechanism to get feedback | no mechanism yet | No feedback mechanism set up yet. |
| C3 | Sustainability / What is the committment to maintaining this mapping | deferred | Commitment to be decided by the use-case owner. |
| C4 | Resource / Feedback mechanism clear to users | deferred | Depends on publishing. |
| C5 | Resource / Is there a mechanism in place to process the feedback? | deferred | Depends on publishing. |
