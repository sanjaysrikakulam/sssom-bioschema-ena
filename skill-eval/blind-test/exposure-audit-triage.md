# Exposure audit (Codex, read-only): triage

Audit: [exposure-audit-codex.md](exposure-audit-codex.md) (prompt [exposure-audit-prompt.md](exposure-audit-prompt.md)).
Result: all 27 listed entries justified; 20 missing (14 held-out, 6 train). **All 20 accepted** and added to
`exposure-1.6.0.tsv` (47 entries), then hashed into `runs/iteration-5/FROZEN.tsv` before wave 1.

One finding is a literal pair leak: the skill's unit tests (`tests/test_compare_sets.py`, `tests/test_diff_sssom.py`)
use "date → collection date" as sample data. The same tests were in the iteration-4 package, so the pair is
registered as exposed rather than changing the frozen package; removing test data that names a reference pair is a
follow-up for the next skill round.

Effect on scoring: 21 held-out pairs; 16 without a pair exposure (held-out recall), 11 without a pair or predicate
exposure (held-out agreement).
