# Triage of review round 05 (Codex, re-review of 1.4.0 → 1.4.1)

Report: `mapping-review-05-codex.md`. Prompt: `mapping-review-05-prompt.md`.

Round 05 found the round-04 findings fixed (2, 6, 7, 8, 10) or partly fixed (1, 3, 4, 5, 9, 11, 12). There were no
critical findings. The remaining points are narrower than in round 04. Codex accepted the owner's predicates for
`dateCollected` and `collectionMethod` and the agent's `closeMatch` for `developmentalStage`, provided the guards
hold.

Two of the open points are protocol choices that belong to the use-case owner:
- when a shortened date may be written;
- what evidence an `original_*` value needs.

The curator (an AI agent) took the **conservative option** for both, as its own call, for the owner to confirm. The
result is protocol 1.4.2 and set 1.4.2. **1.4.2 has not been reviewed.** The loop stops here, as it did after round
03. The next review should be by the second, human reviewer.

| Finding (rank) | Decision | Change in 1.4.2 |
|---|---|---|
| P5 can route the wrong event or specimen: no branch for values the record identifies; `original_*` accepts a founder's origin; conflicts; coordinates; elevation contradiction (major) | **Accepted** | P5 now has four cases: identified, default, unclear, earlier collection. Identified values go to the ordinary field even when an earlier origin is also documented. `original_*` needs an earlier collection of *this same specimen or its source material*; a founder's, parent's or population's origin does not count. Conflicts are resolved to one value before writing. Ordinary and original coordinates are never mixed. The contradictory elevation instruction was removed (no original elevation field). |
| Date transformations contradict P9: fractions dropped without a gate; interval rule inconsistent (major) | **Accepted, conservative** | Fractional seconds: the submitter confirms before a shortened value is written. Interval text is outside the declared Date/DateTime range and goes to review. P5, both date rows and the comment now say the same. |
| Stage and name guards still allow wrong values (major) | **Accepted** | Stage: the record must tie the *stage value* to the source organism at collection, or the submitter confirms. Name: a higher-rank prefix is dropped only when that taxon is in the lineage of the resolved TAXON_ID; a conflicting prefix goes to review. |
| Worked example: the founder's origin was treated as an original collection; the zoo date used the default (major, part of #12) | **Accepted** | Replaced with a botanic-garden plant whose own earlier wild collection is documented. The sampling date is explicitly identified. A note says why a founder's origin does not qualify. |
| Comparison reports: a duplicate column hides a change, unterminated quotes are accepted, a newline change looks identical, added/removed rows omit fields (minor) | **Accepted** (tests first) | Duplicate columns and malformed quoting are rejected. CR/LF/TAB are shown as `\r`, `\n`, `\t`. Added and removed rows list every populated field. 4 regression tests. |
| Docs overstate closure and promotion: README calls 1.3.1 latest; review record says three rounds; the template claims a human *review* promotes rows (minor) | **Accepted** | README and review record updated: 1.4.2, five rounds, 1.4.2 unreviewed. The template now says promotion needs a human curator who checked every row plus an independently identified reviewer. |

**Route.** Codex again proposed "major changes → back to pre-mapping", to settle the evidence needed for ordinary and
original collection values and when a lossy date may be written. The curator settled both with the most
conservative rule: identify or ask, and confirm before shortening. That stays within the owner's level-2
decisions, so the curator took the minor route as its own call. If the owner prefers looser rules (e.g. silent
truncation, or treating a founder's origin as original), that is a pre-mapping decision for the owner.
