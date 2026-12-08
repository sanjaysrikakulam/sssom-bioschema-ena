# Triage of review round 04 (Codex, on mapping set 1.4.0 / protocol 1.4)

Report: `mapping-review-04-codex.md`. Prompt: `mapping-review-04-prompt.md`.

The round reviewed a protocol change chosen by the use-case owner (strictness level 2, P9; the purpose clause in P5),
not a fix round. Codex accepted the level-2 choice and the intent decision. It found no critical issues. Its
findings are about transfer rules and the comparison tool.

Every finding below was checked against the files before deciding. The result is protocol 1.4.1 and mapping set
1.4.1.

| # | Finding (rank) | Decision | Change in 1.4.1 |
|---|---|---|---|
| 1 | `dateCollected → collection date`: fractional seconds are silently truncated; intervals unclear (major) | **Partly accepted.** The predicate stays `exactMatch`, which is the owner's decision. ENA cannot store fractions, so dropping them keeps what the target asks for, but it must not be silent. | Fractions are dropped *and* the submitter is told which value was shortened (P5; both date rows). The comment says intervals are outside the source range and go to review. |
| 2 | `collectionMethod`: a value that gives only conditions passes the copy rule (major) | **Accepted** (the predicate stays `exactMatch`, the owner's decision) | Disposition back to `conditional`. Only text that states a method is copied; text with only conditions, or mixed text where the method is unclear, goes to the submitter. |
| 3 | `developmentalStage → lifestage`: the default can emit the stage of a culture or derived sample (major) | **Accepted, kept `closeMatch`** | The row now needs evidence of a direct sample from the source organism, or the submitter's confirmation; otherwise it goes to the submitter. The comment no longer says the time point is only a condition. Codex's alternative (`relatedMatch`) was not taken, because P9 lets the transformation carry the condition. |
| 4 | `locationOfOrigin` rows and P5: missing evidence is treated like unclear evidence; "originally collected" can name an ancestral site (major) | **Accepted** | P5 now routes value by value. Default → ordinary field when nothing points to another event. Unclear → the submitter first. A documented earlier origin → only `original_*`, and the ordinary value is asked for separately. ERC000053 has no original habitat or elevation field, and P5 and the rows now say so. Applied to the 5 location rows, habitat and both date rows. |
| 5 | `scientificName → SCIENTIFIC_NAME`: the transformation can be read as substituting a name (major) | **Accepted** | Pass the supplied name if INSDC Taxonomy tracks it (name or synonym). Unregistered names, or names that match only without qualifiers, go to review; no automatic substitution. The predicate stays `exactMatch`. |
| 6 | `name → TITLE`: the note overstates "short" (minor) | **Accepted** | Comment corrected. A name unfit as a title (too long, only an internal code) goes to the submitter. |
| 7 | `environmentalSystem → habitat`: unresolved or conflicting terms, earlier-origin habitat (minor) | **Accepted** | Unresolvable or conflicting terms go to the submitter. Earlier-origin habitat goes nowhere (no original habitat field). |
| 8 | `compare_sets.py` misses a dropped column and duplicate pairs, and its header parsing ignores quoting (major) | **Accepted** (reproduced by tests first) | Columns compared over the union of both files. Added and removed columns are listed. Duplicate pairs are rejected (exit 2). Parsing follows `sssom_io.read_sssom`: only the leading `#` block is metadata, and the table uses CSV quoting. Regression tests added. |
| 9 | Comparison output hard to audit: no ids, unescaped labels, no values for added or removed rows, different set ids not flagged (minor) | **Accepted** | Rows show labels plus ids, `\|` is escaped, added and removed rows show predicate and values, and a warning appears for different `mapping_set_id`. Tests added. |
| 10 | Strictness instructions: "can only underclaim" too strong; fallback not stated the same way everywhere; level-3 syntactic changes; template version (minor) | **Accepted** | Rubric: "least likely to overclaim", and an existing level is kept. The same wording is now in SKILL.md and process.md. Level 3: purely syntactic changes stay exact. Template set to 1.4.1. |
| 11 | Provenance and version claims: rounds 01–03 credited without scope; the owner's decisions not separated; README says 1.3.1 (minor) | **Accepted** | Header comment (2) names which round reviewed which version and separates the owner's five decisions from the agent's rows. `mapping_tool` names rounds 01–04. README and review record updated. |
| 12 | Worked example covers only the ordinary branch; the DToL confirmation is unclear (minor) | **Accepted** | Added an ex-situ record and an unclear record. DToL is marked as an example assumption. |

**Route.** Codex proposed "major changes → back to pre-mapping", to settle (a) how P5 handles unclear event evidence
and (b) how P9 handles values that cannot carry over. The curator (an AI agent) took the **minor route** (update the
protocol, re-enter mapping) as its own call:
- (a) is settled as "the submitter decides". That is the rule the protocol already uses for conflicts (P7).
- (b) is settled as "single values that do not fit go to the submitter or review and do not change the
  predicate" (P9).

Neither changes a decision of the owner. Both are recorded as protocol 1.4.1 for the owner to confirm. A short
re-review of 1.4.0 → 1.4.1 follows (round 05).
