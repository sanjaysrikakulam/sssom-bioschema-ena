# skill-eval/

## What this folder is
Tests of the skill `sssom-crosswalk-mapping` (the set of instructions and scripts, in `.claude/skills/`, that a
coding agent follows to build a mapping). The question: does an agent that has only the skill produce a good mapping?

There are two tests. **Results are one attempt per model**, so small differences are noise.

## What's inside
| Folder | What it is | How to read it / what to expect |
|---|---|---|
| `blind-test/` | The main benchmark. Four agents each rebuilt the ERC000053 mapping "blind" (from the skill and a brief, without seeing ours), in three rounds ("iterations"). Each result is compared with this project's mapping set 1.4.2, a reference, not a gold standard. | Start with its `BENCHMARK.md`. |
| `sssom-crosswalk-mapping-workspace/` | An earlier, smaller test: 10 BioSchemas properties mapped to a different checklist (ERC000011), once with the skill and once without. | A historical record of one early test, not a result about the final skill. |
| `grading/` | The script that graded that earlier test. | Not used for the blind benchmark. |

## Start here
1. Read `blind-test/BENCHMARK.md`, section "Summary".
2. Look at `blind-test/reports/iteration-3/` for one agent's comparison.
3. Read the earlier test last, only if you want the history.

## See also
[blind-test/README.md](blind-test/README.md), [grading/README.md](grading/README.md), [sssom-crosswalk-mapping-workspace/README.md](sssom-crosswalk-mapping-workspace/README.md), [project README](../README.md)
