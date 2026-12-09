# skill-eval/

Tests of the skill `sssom-crosswalk-mapping`: does an agent that only has the skill produce a good mapping?

- `blind-test/`: the main benchmark. Four agents each rebuilt the ERC000053 mapping from the skill and a brief, without seeing ours. Start with its `BENCHMARK.md`.
- `sssom-crosswalk-mapping-workspace/`: an earlier, smaller test (a different target, ERC000011), with and without the skill.
- `grading/`: the script that graded that earlier test.

Results are one attempt per model, so small differences are noise.

See also: [blind-test/BENCHMARK.md](blind-test/BENCHMARK.md), [../README.md](../README.md)
