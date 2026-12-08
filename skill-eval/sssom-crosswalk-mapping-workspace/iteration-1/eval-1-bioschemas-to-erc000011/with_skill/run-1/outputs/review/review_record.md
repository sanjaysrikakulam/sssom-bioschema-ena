# Review record

**Decision: PROVISIONAL (0 of 2 independent reviews).** The GBH2026 narrative guide requires at least two independent
reviewers of the same mapping file and protocol version. The only review so far is a self-check by the curating agent,
which is not independent. Nothing may be promoted (`build_sssom.py --promote`) or published on this basis.

| Item | Value |
|---|---|
| Review round | 01 (self-check) + short re-review of the 1.0.0 -> 1.1.0 diff |
| Reviewer | Claude Code, model claude-opus-5-5 (same agent as curator; no ORCID) |
| Date | 2026-12-08 |
| File reviewed | `mapping/versions/1.0.0/bioschemas-biosample-0.2-draft_to_ena-erc000011.sssom.tsv` (set 1.0.0), protocol 1.0 |
| Result file | `mapping/versions/1.1.0/bioschemas-biosample-0.2-draft_to_ena-erc000011.sssom.tsv` (set 1.1.0), protocol 1.1 |
| Findings / triage | `review/mapping-review-01-selfcheck.md`, `review/mapping-review-01-triage.md` (2 accepted, 2 rejected, 1 upstream note) |
| Route | minor changes -> protocol updated (1.1), mapping re-entered, set 1.1.0 built, validated (exit 0) and snapshotted |

## Answers (Review C5-C8, for set 1.1.0)
- C5 agreed format: **yes**, SSSOM 1.0; validator: 0 errors, 3 expected warnings (TODO creator, no author, no reviewer).
- C6 all concepts mappable: **no**, scientificName, identifier and name have no ERC000011 target; 21 of 30 fields are external.
- C7 all mappings accurate: **other**, no remaining error found by the self-check; needs independent confirmation.
- C8 use case addressable: **other**, both mandatory ERC000011 fields are fillable under stated conditions; a full ENA
  submission also needs core fields (TAXON_ID, SCIENTIFIC_NAME) from a separate set that is not built.

## Still needed
1. Two independent reviewers (person or a different model) on set 1.1.0 with the filled prompt
   `review/mapping-review-01-prompt.md`; record names/ORCIDs here.
2. User confirmation of the designer's calls: no inheritance weighting, CC-BY 4.0, local hosting, scope of 10 properties.
