## Review 08b

No critical, major, or minor findings requiring a change to `skill-eval/blind-test/exposure-1.7.0.tsv`.

1. **Keep the four historical `pair` entries.** The current skill and brief supply no pair-specific text for these entries. The carry-forward rule explicitly says, “It was exposed in iteration 4: elevation, original latitude, original longitude, collecting institution.” It applies to all four entries. The scorer excludes only held-out pairs from held-out scores, so retaining the train entries preserves the exposure record without affecting those scores. `skill-eval/blind-test/exposure-criteria.md:6–11`, `skill-eval/blind-test/benchmark.py:202–226`

   | Exposure TSV line | Reference pair | Split |
   |---|---|---|
   | 7 | `locationOfOrigin → elevation` | Held-out, `split-1.6.0.tsv:38` |
   | 8 | `locationOfOrigin → original geographic location latitude` | Held-out, `split-1.6.0.tsv:57` |
   | 9 | `locationOfOrigin → original geographic location longitude` | Train, `split-1.6.0.tsv:58` |
   | 10 | `collector → collecting institution` | Train, `split-1.6.0.tsv:29` |

2. **Keep the eight endpoint entries at `skill-eval/blind-test/exposure-1.7.0.tsv:11–18`.** The rubric gives the mapping recipe directly: “the first and the last point of one ordered path,” “Never from an area, a single point or several paths,” and “The start and end rows are `joint`.” This maps one-to-one onto the four `locationOfOrigin` endpoint rows. Ordered test 3 explicitly assigns `skos:narrowMatch` to “a start or end position.” Both recorded kinds are supported for each endpoint. `.claude/skills/sssom-crosswalk-mapping/references/predicate_and_confidence_rubric.md:84,128–131`

   | Exposure TSV lines (`pair`, `predicate`) | Target field | Split |
   |---|---|---|
   | 11, 15 | `latitude start` | Train, `split-1.6.0.tsv:44` |
   | 12, 16 | `longitude start` | Held-out, `split-1.6.0.tsv:46` |
   | 13, 17 | `latitude end` | Held-out, `split-1.6.0.tsv:43` |
   | 14, 18 | `longitude end` | Train, `split-1.6.0.tsv:45` |

3. **Add no held-out entries.** I checked all 21 held-out rows in the 1.7.0 reference. The current brief supplies “Strictness level: 2” and “Conditional rows: assert,” which set the method and leave individual correspondences to the curator. The distinction between general rules and pair-specific hints is explicit in the benchmark. `skill-eval/blind-test/BRIEF.md:15–24`, `skill-eval/blind-test/BENCHMARK-details.md:427–432`

   - **Selector evidence and shelfmark.** The rubric allows “an eligible project key contract that states kind, issuer and referent.” Its example specifies a number “the holding library issued for this copy.” Neither passage establishes eligibility or the key contract for `identifier` or `alternateIdentifier → specimen id` or `tolid`. The verified-namespace rule also leaves the equivalent-sample accession requirement for `alternateIdentifier → sample same as` to the curator. `.claude/skills/sssom-crosswalk-mapping/references/predicate_and_confidence_rubric.md:94–114,235–238,351–365`
   - **Conditions and dispositions.** “`external` when its value has a known outside origin, `gap` when that is unresolved” governs what happens after candidate assessment. The `lookup` rule depends on whether “the main path needs an external service.” Neither decides a positive reference pair or predicate. Likewise, “the record or the submitter confirms that role or relation for this item” leaves the curator to establish the identification role for `contributor → identified by` and `identifier affiliation`, and the specific voucher relationship for `isRelatedTo → proxy voucher` and `specimen voucher`. `.claude/skills/sssom-crosswalk-mapping/references/predicate_and_confidence_rubric.md:184–204,249–266,315–327`
   - **Required partners, precedence and earlier events.** “Is the value valid only together with another row” teaches when to mark a row `joint` without naming partners for ordinary or original coordinates. “The same-concept row first” leaves the curator to identify eligible rows and their order, including for `anatomicalStructure → organism part`. The “earlier loan” and “earlier siting” examples leave the collection-event and ex-situ evidence to be established for `dateCollected → original collection date` and `locationOfOrigin → original geographic location latitude`. The `Date/DateTime → ISO text` rule likewise leaves the same-event judgment for `dateCollected → collection date`. `.claude/skills/sssom-crosswalk-mapping/references/predicate_and_confidence_rubric.md:28–39,213–217,239–248,329–336`

4. **Keep both renamed examples out of the list.** “`gamma → gamma field (s:gamma → o:gamma)`” supplies no link to `sex → sex` (train). “`alpha`,” “`beta field`,” and “`Alpha values.`” supply no one-to-one link to `dateCollected → collection date` (held-out). The leftover `DATE` variable name does not identify a target or event, and the fixture’s `skos:narrowMatch` differs from the reference’s `skos:exactMatch`. Separate extractor tests mention `dateCollected` and `ERC000053:collection_date` while checking an IRI and a regex respectively. They assert no correspondence. `skill-eval/blind-test/skill-review-08b-diff.patch:7–25`, `.claude/skills/sssom-crosswalk-mapping/tests/test_compare_sets.py:24–26`, `.claude/skills/sssom-crosswalk-mapping/tests/test_extract_bioschemas.py:95–99`, `.claude/skills/sssom-crosswalk-mapping/tests/test_extract_ena.py:36`

The read-only scorer check confirmed 17 of 21 held-out pairs remain in the unexposed denominator. No files were edited. `reproduce.sh` creates temporary files, so it was outside this read-only audit.

**Verdict: exposure list correct. 12 entries, 8 pair, 4 predicate.**