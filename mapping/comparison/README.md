# mapping/comparison/

## What this folder is
Pairs of mapping versions side by side, with a report of every changed row. It shows how the mapping changed over
the review rounds and the owner's decisions. Each folder is named `<old>_vs_<new>/`, for example `1.3.1_vs_1.4.2/`.
Version numbers are those of the snapshots in [../versions/](../versions/README.md); the newest snapshot is the current version.

## What's in each folder
| File | What it is | How to read it |
|---|---|---|
| `<set>.v<old>.sssom.tsv`, `<set>.v<new>.sssom.tsv` | Unchanged copies of the two snapshots. `<set>` is the main set (`...erc000053`) or the core set (`...sample-core`). | Open both in a spreadsheet to compare by eye. |
| `<set>.diff.md` | The report made by `compare_sets.py`: header changes, predicate counts, each changed row with its old and new value, and added or removed rows. Generated. | Read the counts at the top first, then the changed rows. |

## The folders
Codes in the table: **P10** is the protocol rule on conditional rows (rows that hold only under a stated, checkable
condition); **43A, 44A, 45A, Q42-A, Q46-A, 2A** are the use-case owner's answers to numbered questions (43A: the
point order of a line must be confirmed; 44A: project → project name stays exactMatch; 45A: voucher and source
material come from a confirmed linked item; Q42-A: components and typed identifiers are narrowMatch; Q46-A: start
and end rows stay narrowMatch; 2A: add test records). Rules: [protocol/conventions.md](../../protocol/conventions.md);
L16 and L17 are entries in [docs/learnings.md](../../docs/learnings.md).

"Text only" means no row was added or removed and no predicate or score changed. Review reports and triage files
are in [../../review/](../../review/README.md).

| Folder | Protocol | What changed | Reviewed |
|---|---|---|---|
| `1.3.1_vs_1.4.2/` | 1.3 → 1.4.2 | **Start here.** The whole move from the strict level (1.3.1) to level 2 (1.4.2); the next three folders are its steps. | |
| `1.3.1_vs_1.4.0/` | 1.4 | Strictness level 2 (how loose a match may be) and a changed event rule. See [learnings](../../docs/learnings.md) L16 (strictness levels), L17 (the sequencing-intent wording). | round 04 |
| `1.4.0_vs_1.4.1/` | 1.4.1 | Fixes from round 04. | round 05 |
| `1.4.1_vs_1.4.2/` | 1.4.2 | Fixes from round 05. | no |
| `1.4.2_vs_1.4.3/` | 1.5 | Three owner decisions: project → project name exactMatch, anatomicalSystem → organism part broadMatch, P10 conditional rows. | round 06 |
| `1.4.3_vs_1.4.4/` | 1.5.1 | Fixes from round 06; text only. | round 07 |
| `1.4.4_vs_1.4.5/` | 1.5.2 | Fixes from round 07; header only, no row change. | no |
| `1.4.5_vs_1.5.0/` | 1.6.0 | Owner decisions after comparing with the curated sheet: ordered predicate tests, generic roles and relations with confirming guards, start/end from a GeoShape line. Main set: 15 rows added, 16 removed; 26 predicates changed (24 main, 2 core). | round 08 |
| `1.5.0_vs_1.5.1/` | 1.6.1 | Owner answers 43A, 44A, 45A and fixes from round 08: 3 rows added, 3 removed, 1 predicate changed. | round 09 |
| `1.5.1_vs_1.5.2/` | 1.6.2 | Fixes from round 09 (fix round 2 of 2): 34 main and 3 core rows, text only. | round 10 |
| `1.5.2_vs_1.6.0/` | 1.7.0 | Owner decisions Q42-A and Q46-A: 14 main and 2 core rows closeMatch → narrowMatch. | round 10 |
| `1.6.0_vs_1.6.1/` | 1.7.1 | Third fix round from round 10, approved by the owner: 13 main rows, text only. | round 11 |
| `1.6.1_vs_1.6.2/` | 1.7.1 | Adds `mapping/test_records.tsv` (owner decision 2A): header only, no row change. | round 11 |
| `1.6.2_vs_1.6.3/` | 1.7.2 | Fourth fix round from round 11, approved by the owner: 23 row changes in the main set (value transformations and 3 comments), text only; core set header only. | round 12 |
| `1.6.3_vs_1.6.4/` | 1.7.3 | Fifth fix round from round 12, approved by the owner: 14 main rows, text only; core set header only. | round 13 |
| `1.6.4_vs_1.6.5/` | 1.7.4 | Sixth fix round from round 13, approved by the owner: 14 main rows, text only; core set header only. | round 14 |
| `1.6.5_vs_1.7.0/` | 1.8.0 | Owner decision B: `value_transformation` shortened in 53 main and 10 core rows, text only; value handling moved to [docs/converter-notes.md](../../docs/converter-notes.md). | no |
| `1.7.0_vs_1.7.1/` | 1.8.1 | Owner decision 3b: main row `identifier → tolid` removed (`tolid` only from `alternateIdentifier`); the remaining `alternateIdentifier → tolid` row's computed `mapping_cardinality` becomes 1:n; header history in both sets. | no |
| `1.7.1_vs_1.7.2/` | 1.8.1 | Owner-approved correction: main row `alternateIdentifier → tolid` `combination` `alternative` → `alone` (now the only `tolid` row); header history in both sets. | no |

`bash reproduce.sh` (check 11) confirms that the copies equal the snapshots and that every report regenerates
identically.

## Making a new report
From the new folder, for each set:

```
S=../../../.claude/skills/sssom-crosswalk-mapping/scripts
python3 -I $S/compare_sets.py <set>.v<old>.sssom.tsv <set>.v<new>.sssom.tsv --out <set>.diff.md
```

For a filterable table with one line per difference, use `diff_sssom.py` (see [docs/diff-tool.md](../../docs/diff-tool.md)).
