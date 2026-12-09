# protocol/

The pre-mapping record of the GBH2026 process (GBH2026: the mapping framework this project follows): the use
case, the rules the mapping follows, and the filled-in checklist.

- `use_case.md`: what the mapping is for.
- `prior_art.md`: the search for existing mappings.
- `conventions.md`: the rules any user of the mapping must follow (which collection event, which identifiers, which row wins, strictness level).
- `checklist_answers.yaml`: the answers recorded for the GBH2026 checklist. Only what really happened goes here; unknown items are `TODO` or `deferred`.
- `protocol.md` and `GBH2026-mapping-checklist-filled.xlsx`: generated from the answers by `fill_checklist.py`. Edit the YAML, not these.

If a rule changes, update `conventions.md` and raise the protocol version.

See also: [../mapping/](../mapping/), [../review/review_record.md](../review/review_record.md), [../AGENTS.md](../AGENTS.md)
