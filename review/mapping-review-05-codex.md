## Round 5 verdict

**Major findings remain. No critical findings.** I checked all 12 changed rows against the pinned definitions. The comparisons show 10 changed checklist rows and two changed core rows, with no additions, removals, or predicate changes. [Version comparison](../mapping/comparison/1.4.0_vs_1.4.1)

### Round 4 findings

| # | Status | Evidence and judgment |
|---|---|---|
| 1 | **Partly fixed** | Both date rows now disclose truncation, but still instruct the converter to drop fractional seconds. The ordinary-date comment sends intervals to review while its transformation accepts them. The owner’s `exactMatch` is defensible for same-event dates transferred without changing the instant. The current rule still needs a review gate for lossy values. |
| 2 | **Fixed** | `collectionMethod → sample collection method` is `conditional` again and rejects conditions-only or unclear text. The owner’s `exactMatch` is acceptable under the agreed level 2 for an identifiable collection method. A PMID, DOI or URL must document the method used for that sample. |
| 3 | **Partly fixed** | `developmentalStage → lifestage` now requires direct sampling or confirmation. `closeMatch` is acceptable when the **value** describes the source organism at collection, given the target’s controlled list. Direct sampling alone does not establish what time the reported stage describes. |
| 4 | **Partly fixed** | P5 distinguishes ordinary, unclear and earlier-origin values. All five ordinary location rows retain their extraction checks, including paired coordinates. The original-location rows can still accept the wrong referent, and P5 lacks a clear branch for positively identified ordinary values in mixed-event records. |
| 5 | **Partly fixed** | `scientificName → SCIENTIFIC_NAME` now passes a tracked name or synonym and sends qualifier-dependent matches to review. `exactMatch` is acceptable for that verified transfer. The prefix exception only checks that the remaining name is registered, which can discard conflicting taxonomy. |
| 6 | **Fixed** | `name → TITLE` corrects the comment, retains the language preference and sends unsuitable names to the submitter. |
| 7 | **Fixed** | `environmentalSystem → habitat` sends unresolved or conflicting terms to the submitter and excludes earlier-origin habitat. The shared P5 and single-value issues below still apply. |
| 8 | **Fixed** | `compare_sets.py` reports a dropped populated column, rejects duplicate pairs with exit 2, and parses the quoted `#` line as data. All 13 comparison tests passed with in-memory file fixtures. |
| 9 | **Partly fixed** | The comparator shows IDs, escapes ordinary pipes and flags different set IDs. Added and removed rows still omit `comment`, `value_transformation` and other populated columns. |
| 10 | **Fixed** | `SKILL.md`, `process.md` and the rubric agree on preserving a recorded level, the level-3 fallback and where to record the choice. The rubric allows purely syntactic changes at level 3, and the example template’s version now matches its protocol. |
| 11 | **Partly fixed** | Both headers scope rounds 01–04 to the reviewed versions, credit the owner’s decisions and retain `UnspecifiedMatching` with blank author and reviewer IDs. The triage and checklist attribute the minor route to the curator. The README still calls 1.3.1 latest, and the review record says three rounds while listing four. |
| 12 | **Partly fixed** | The worked example makes DToL confirmation explicit and adds an unclear case. Its ex-situ case treats the founder’s location as the sampled individual’s original collection location and invokes the default for a zoo sampling date that should use explicit event evidence. |

[Main curation](../mapping/versions/1.4.1/curation.main.tsv) · [Core curation](../mapping/versions/1.4.1/curation.core.tsv) · [Round 4 triage](../review/mapping-review-04-triage.md)

### Remaining findings and fixes

- **Major — P5 can route the wrong event or specimen.** Route explicitly identified submission values directly. Require evidence that an `original_*` value describes an actual earlier collection of the relevant specimen or material. Hold conflicting evidence on both routes, resolve competing values before writing any single-valued target, and keep ordinary and original coordinates tied to their respective sites. Remove elevation’s conflicting instruction to use an `original_*` row. Replace the founder example with a documented prior collection of the same specimen. [P5](../protocol/conventions.md:6) · [Pinned ENA definitions](../sources/ENA_ERC000053.xml:409) · [Worked example](../mapping/versions/1.4.1/worked_example.md:113)
- **Major — Date transformations contradict P9.** Both pinned regexes reject fractional seconds and accept the shortened timestamp. Require submitter review before emitting a shortened value, and use one explicit rule for out-of-range interval text across P5, both transformations and the comments. This preserves the owner’s predicate choice. [Date rows](../mapping/versions/1.4.1/curation.main.tsv:23) · [P9](../protocol/conventions.md:102)
- **Major — Stage and name guards still allow wrong values.** Require evidence tying the stage value itself to the source organism at collection. Strip a higher-rank prefix only after confirming that it is redundant and consistent with the resolved `TAXON_ID`. Send conflicting prefixes to review. [Stage row](../mapping/versions/1.4.1/curation.main.tsv:6) · [Name row](../mapping/versions/1.4.1/curation.core.tsv:4)
- **Minor — Comparison reports can hide input and display differences.** I reproduced a duplicate column hiding a changed cell, an unterminated quote being accepted, and a newline change displaying identical old and new values. Reject duplicate columns and malformed quoting, preserve whitespace distinctions in the report, and print all populated fields for added and removed rows. [Comparator](../.claude/skills/sssom-crosswalk-mapping/scripts/compare_sets.py:23)
- **Minor — Documentation overstates closure and promotion.** Update the README and review record, describe the round 4 fixes as provisional pending re-review, and replace the template’s claim that human review promotes rows with the actual requirement for human curation and an independently identified reviewer. [README](../README.md:15) · [Review record](../review/review_record.md:5) · [Template](../.claude/skills/sssom-crosswalk-mapping/assets/set_config.template.yaml:69)

Both snapshots validated and rebuilt byte-for-byte in memory. The comparison copies matched their snapshots, the reports and coverage reproduced, and the source manifest and checklist answers passed. `bash reproduce.sh` could not finish because the read-only filesystem blocked temporary files. No files were edited.

### Checklist answers

- **Is the mapping in the agreed format? Yes.** Both sets pass the pinned SSSOM 1.0.0 and project validators.
- **Were all concepts mappable? No.** The checklist set records 40 source properties without a match and 17 external target fields.
- **Were all mappings accurate at level 2? No.** The remaining guards can change a timestamp or emit a value for the wrong event, specimen or taxon.
- **Is the use case addressable? Yes.** The crosswalk can guide submission preparation with explicit event evidence, guarded transformations and submitter input.

**Route — major changes -> back to pre-mapping.** Settle the evidence required for ordinary and original collection values and when a lossy date may be emitted. Those protocol decisions affect several mandatory outputs and can be resolved while preserving the owner’s level-2 predicate choices.