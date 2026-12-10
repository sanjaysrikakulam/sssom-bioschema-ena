# docs/

## What this folder is
The reading material about the project, for newcomers and reviewers: why it was done this way, how to repeat it,
a dictionary of the file columns, and a log of lessons. These files are written by hand, not generated.

## What's inside
| File | What it is | How to read it / what to expect |
|---|---|---|
| `faq.md` | Short answers to common questions (why rows are conditional, why `narrowMatch`, is it reviewed, …), each with its source. | Read any question; follow the link for the full answer. |
| `approach.md` | The story of the project: the pipeline diagram, the task, the decisions made with the user, the steps, the short summary of the protocol rules, the limits. | Read top to bottom. The section "Choices still to confirm (please check)" lists choices a person should confirm. |
| `new-mapping.md` | A quick start and plain-language steps to make a new mapping with the skill (the skill is the set of instructions and scripts in `.claude/skills/`), plus one line per script. | Start with "Quick start", then follow steps 0 onward. It has been used only for BioSchemas to ENA so far. |
| `glossary.md` | Every column and header key in the mapping files, with its origin (SSSOM, project extension, or project-only), who fills it in, and a real example. | Use it as a dictionary when a column name is unclear (for example `disposition` or `base_confidence`). |
| `learnings.md` | A log with one entry per question or lesson about a mapping choice (numbered L1, L2, ...). | Each entry has Question, Example, Reasoning, Conclusion, Status and Sources. Newest entries are last. Read the Conclusion and Status first. |
| `checks.md` | What `bash reproduce.sh` checks, how to rebuild a mapping file, and the two validators (with how to install sssom-py). | Read "Check that everything reproduces" first. |
| `diff-tool.md` | How to compare two SSSOM files with the skill's `diff_sssom.py`, which writes one line per difference. | Read "Command line" first, then "How to read the output". The "Example" section shows real output. |
| `superpowers/` | Working notes (plans, specs). Kept out of git (see `.gitignore`), so you only see it in a local checkout. | Not part of the published project. Ignore it. |

## Start here
1. Read `faq.md` for quick answers, then `approach.md` for the overall picture.
2. Keep `glossary.md` open while you look at a `.sssom.tsv` file in `../mapping/`.
3. Dip into `learnings.md` when you want the reason behind a particular mapping choice.
4. Use `new-mapping.md` if you want to make your own mapping.
5. Read [converter-notes.md](converter-notes.md) only if you write a converter (not reviewed).

The mapping (set 1.7.2, protocol 1.8.1) is a draft. One independent review (Codex) has been done and the human review is pending,
so the review decision is provisional (1 of 2); the docs describe it as such.

## See also
[project README](../README.md), [faq.md](faq.md), [mapping/](../mapping/README.md), [protocol/](../protocol/README.md), [review/](../review/README.md)
