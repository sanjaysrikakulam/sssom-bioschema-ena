# docs/

## What this folder is
The reading material about the project: why it was done this way, how to repeat it, a dictionary of the file
columns, and a log of lessons. These files are written by hand, not generated.

## What's inside
| File | What it is | How to read it / what to expect |
|---|---|---|
| `approach.md` | The story of the project: the task, the decisions made with the user, the steps, the limits. | Read top to bottom. The section "Calls the agent made while the user was away (please check)" lists choices a person should confirm. |
| `new-mapping.md` | Plain-language steps to make a new mapping with the skill (the skill is the set of instructions and scripts in `.claude/skills/`). | Follow it in order, steps 0 onward. It has been used only for BioSchemas to ENA so far. |
| `glossary.md` | Every column and header key in the mapping files, with its origin (SSSOM, project extension, or project-only), who fills it in, and a real example. | Use it as a dictionary when a column name is unclear (for example `disposition` or `base_confidence`). |
| `learnings.md` | A log with one entry per question or lesson about a mapping choice (numbered L1, L2, ...). | Each entry has Question, Example, Reasoning, Conclusion, Status and Sources. Newest entries are last. Read the Conclusion and Status first. |
| `diff-tool.md` | How to compare two SSSOM files with the skill's `diff_sssom.py`, which writes one line per difference. | Read "Command line" first, then "How to read the output". The "Example" section shows real output. |
| `superpowers/` | Working notes of the agent (plans, specs). Kept out of git (see `.gitignore`), so you only see it in a local checkout. | Not part of the published project. Ignore it. |

## Start here
1. Read `approach.md` for the overall picture.
2. Keep `glossary.md` open while you look at a `.sssom.tsv` file in `../mapping/`.
3. Dip into `learnings.md` when you want the reason behind a particular mapping choice.
4. Use `new-mapping.md` if you want to make your own mapping.

The mapping is an AI draft that no person has reviewed yet; the docs describe it as such.

## See also
[project README](../README.md), [mapping/](../mapping/README.md), [protocol/](../protocol/README.md), [review/](../review/README.md)
