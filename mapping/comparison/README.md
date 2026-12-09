# Version comparisons

Each folder `<old>_vs_<new>/` holds both versions of each mapping set side by side, plus a report of what changed.

| File | What |
|---|---|
| `<set>.v<old>.sssom.tsv`, `<set>.v<new>.sssom.tsv` | Copies of the frozen snapshots in `mapping/versions/<old>/` and `mapping/versions/<new>/`, unchanged. |
| `<set>.diff.md` | Made by `compare_sets.py`: header and column changes, predicate counts, each changed row with its old and new value, and the values of added or removed rows. |

`bash reproduce.sh` (check 11) confirms that the copies equal the snapshots and that the reports regenerate
identically.

| Folder | What changed |
|---|---|
| **`1.3.1_vs_1.4.2/`** | **The full change from the strict version to the current one.** Start here. |
| `1.3.1_vs_1.4.0/` | Protocol 1.4: strictness level 2 (P9) and the event rule without the purpose clause (P5); this is the version review round 04 read. See `docs/learnings.md` L16–L17. |
| `1.4.0_vs_1.4.1/` | Fixes from review round 04 (`review/mapping-review-04-triage.md`): event routing per value, guarded transfer rules. |
| `1.4.1_vs_1.4.2/` | Fixes from review round 05 (`review/mapping-review-05-triage.md`): which evidence routes a value, confirmation before shortening a date, stage and name guards. Unreviewed. |

To make a new one (`S=.claude/skills/sssom-crosswalk-mapping/scripts`, run from the new folder):
`python3 -I ../../../$S/compare_sets.py <set>.v<old>.sssom.tsv <set>.v<new>.sssom.tsv --out <set>.diff.md`.

For a table with one line per difference (header key, column, row or value, with old and new value), use
`diff_sssom.py` with the same two files; it writes TSV or CSV. See `docs/diff-tool.md`.
