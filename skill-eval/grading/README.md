# skill-eval/grading/

## What this folder is
The grading script for the earlier, small skill test. It is not used for the blind benchmark, which has its own scripts in `../blind-test/`.

## What's inside
| File | What it is | How to read it / what to expect |
|---|---|---|
| `grade_eval1.py` | Checks one run of that test (10 BioSchemas properties to ENA ERC000011) against fixed rules and writes `grading.json` in the run folder. | Usage, from the repository root: `python3 -I skill-eval/grading/grade_eval1.py RUN_DIR`, where `RUN_DIR` contains `outputs/` (it overwrites `RUN_DIR/grading.json`, so run it on a copy). Read the docstring at the top, then the list of checks. The results it produced are in the `grading.json` files in the workspace folder. |

## Start here
1. Read the top of `grade_eval1.py`.
2. Open a `grading.json` in the workspace to see what the output looks like.

## See also
[sssom-crosswalk-mapping-workspace/](../sssom-crosswalk-mapping-workspace/README.md), [skill-eval/](../README.md)
