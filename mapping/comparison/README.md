# mapping/comparison/

## What this folder is
Older and newer versions of the mapping side by side, with a report of every changed row. Each folder is named
`<old>_vs_<new>/`, for example `1.3.1_vs_1.4.2/`. The mapping changed over several review rounds, and these folders show how.

## What's inside
| Entry | What it is | How to read it / what to expect |
|---|---|---|
| `<set>.v<old>.sssom.tsv`, `<set>.v<new>.sssom.tsv` (in each folder) | Copies of the frozen snapshots in `../versions/`, unchanged. `<set>` is the main (`...erc000053`) or the extra (`...sample-core`) set. | Open both in a spreadsheet to compare by eye. Do not edit. |
| `<set>.diff.md` (in each folder) | A report made by `compare_sets.py`: header and column changes, predicate counts, each changed row with its old and new value, and added or removed rows. | Read the counts at the top first, then the changed rows. Generated. |
| `1.3.1_vs_1.4.2/` | The full change from the strict version (1.3.1) to the current one (1.4.2). | **Start here.** |
| `1.3.1_vs_1.4.0/` | The step to strictness level 2 (how loose a match may be) and a changed event rule. | See `../../docs/learnings.md` L16 and L17. |
| `1.4.0_vs_1.4.1/` | Fixes from review round 04. | See `../../review/mapping-review-04-triage.md`. |
| `1.4.1_vs_1.4.2/` | Fixes from review round 05. | Not yet reviewed by anyone. |

`bash reproduce.sh` (check 11) confirms that the copies equal the snapshots and that the reports regenerate identically.

To make a new report, run this from the new folder (`S=.claude/skills/sssom-crosswalk-mapping/scripts`):
`python3 -I ../../../$S/compare_sets.py <set>.v<old>.sssom.tsv <set>.v<new>.sssom.tsv --out <set>.diff.md`.
For a filterable one-line-per-difference table, use `diff_sssom.py` (see `../../docs/diff-tool.md`).

## Start here
1. Open `1.3.1_vs_1.4.2/bioschemas-biosample-0.2-draft_to_ena-erc000053.diff.md`.
2. Read the counts, then a few changed rows.

## See also
[versions/](../versions/README.md), [docs/diff-tool.md](../../docs/diff-tool.md), [review/](../../review/README.md)
