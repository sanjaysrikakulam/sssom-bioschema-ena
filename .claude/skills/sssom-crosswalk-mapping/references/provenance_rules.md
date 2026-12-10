# Provenance rules (honesty first)

- **Justification.** Rows drafted by an AI agent, even when another AI reviewed them, are not
  `semapv:ManualMappingCuration`. Use `semapv:UnspecifiedMatching`, name the agents and models in `mapping_tool`
  and `mapping_tool_version`, and describe the procedure in the set `comment`. (SSSOM 1.1, still pre-release, adds `semapv:LLMBasedMatching`/`semapv:AgentBasedMatching`; sssom-py downgrades them to `semapv:UnspecifiedMatching` for 1.0 (sssom-py 0.4.23, `sssom/constants.py`, `NEW_ENUM_VALUES`), so the 1.0 encoding is consistent. Name the 1.1 value in the set comment.) Only after a human curator has checked
  every row, and corrected it where needed, run `build_sssom.py --promote` with real ORCIDs and a review record. It sets
  `semapv:ManualMappingCuration`, `author_id` (the curator) and `reviewer_id` (a second
  person). A human who only reviewed the set did not curate it; reviewing alone does not justify the promotion.
- **People.** Never invent ORCIDs. Use `creator_label: "TODO: …"`. The validator flags TODO as a warning, so the
  gap stays visible.
- **Reviewers.** `reviewer_id` names people who confirmed the rows. An optional AI check goes in the review record
  (`review/…`): model, date, file version, findings. It counts as 0 of the two reviews.
- **Two reviewers.** The narrative guide requires at least two independent assessments of the same mapping file
  and protocol version. Until both exist, record the decision as provisional.
- **Versions.** `mapping_set_version` (semver) and `protocol_version` are independent. Bump before rebuilding.
  Snapshot the outputs *and* every input to `mapping/versions/<v>/`, and never edit a snapshot.
- **Sources.** Pin every source (URL, retrieval date, sha256, licence) in `sources/manifest.tsv`. A target without
  a version number (e.g. an ENA checklist) is identified by retrieval date + hash in `object_source_version`.
- **Minted identifiers.** If a side has no per-term IRIs (ENA checklist fields, XSD elements), mint CURIEs under
  a documented prefix and say in the set comment that the project minted them.
- **Decisions.** Write the user's decisions down as theirs. Decisions you made while they were away go in as
  "designer's calls", listed for them to check.

- **FAIR minimum metadata.** The validator warns about missing RDA T-Rec 2.1 elements (author, creator, reviewer,
  date, licence, sources and versions, justification, tool, labels, predicate, confidence, set version). Leaving
  author and reviewer warnings in place until a human signs is correct; don't silence them with fake values.
