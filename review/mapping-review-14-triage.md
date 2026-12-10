# Mapping review 14 (re-review 1.6.4 → 1.6.5, protocol 1.7.4): triage

Review: [mapping-review-14-codex.md](mapping-review-14-codex.md) (Codex, read-only; prompt
[mapping-review-14-prompt.md](mapping-review-14-prompt.md)), run 2026-12-10. Verdict: **major changes**, no critical
finding. The reviewer checked all 14 changed rows of the main set (the core set has no changed row) and the six
changed or added test-record expectations; it reports both validators passed on both sets in both snapshots, the
comparison copies matched the snapshots, both diff reports regenerated exactly, and the source hashes and checklist
answers checked out. `reproduce.sh` could not run in its read-only sandbox (it was run outside: all checks passed).
Round-13 finding 3 (header history, point-only example) is fixed; 1 and 2 partly. All changed predicates, scores and
combinations were judged supported; the R33 and R36 expectations follow; the R35 expectation follows but its note
overstates the evidence.

The report's links were rewritten from absolute local paths to `../` links; no other text changed.

Each finding was checked in the 1.6.5 snapshot (`mapping/versions/1.6.5/`), against the 1.6.4 snapshot and the pinned
sources. This check is the curator's assistant's own reading, not a review: it counts as 0 reviewers.

| # | Finding | Rank | Checked | Proposed |
|---|---|---|---|---|
| 1 | Event routing: P5's Default excludes an unlabelled value next to a value documented as another event, while "Other event" says such a value never blocks another; P11 and M86–M89 let that unlabelled line be the sole (Default) candidate; P11 and the rows say an earlier line goes nowhere where P5 "Earlier, not ex situ" lets review pick it for the ordinary field; no fixture for these two cases | major | True for the Default / Other-event conflict: `conventions.md` line 22 (Default: "no other value for the field is documented as another event or an earlier collection") vs line 24 (Other event: "never blocks another value"); P11 line 265 makes "the only line with no event evidence" a candidate, so the two readings give a written value or the submitter. Partly for the earlier line: P11 lines 266–268 and `curation.main.tsv` lines 86–89 say it "goes nowhere" and, with no candidate, "review decides" per P5, while P5 line 26 lets review choose that very value; the wording is ambiguous rather than opposite. Fixture gap true: R33 (`test_records.tsv` lines 225–228) has an identified line ("along the first line below"), not an unlabelled one. In 1.6.4, Default (line 22) was "No evidence either way" only; the conflict came with 1.6.5's new wording | one ordered rule in P5 (discard documented other events first, then test Default, keep the non-ex-situ review path, count candidates after event routing), referenced by P11, the rows and both headers; fixtures for an unlabelled line beside a survey line and for an earlier-only, non-ex-situ line |
| 2 | Specimen identity: P7 accepts an issuer or institution as a namespace, but numbering can be collection-local (two MNHN collections can each have a `42`), which could merge claims or suppress an `isRelatedTo` claim (P10); the collision rule covers written identifiers only, while the clause falls back to `name` | major | True: `conventions.md` line 144 ("A namespace is an issuer, institution or collection code stated with the value"); the pinned NCBI list has MNHN and its collections MNHN:IM, MNHN:P (`sources/ncbi_biocollections_Collection_codes.txt` lines 146–148), so an institution alone need not scope a catalogue number. The clause uses "PropertyValue.value or Text, else its `name`" (line 140), but the collision sentence (line 144) names "the identifiers written" only, so two links shown only by equal names are not covered. 1.6.4 (line 142) had "the same `propertyID`, or a stated issuer"; 1.6.5 narrowed it but kept institution-level scope | require the namespace in which the value is unique (collection scope when numbering is collection-local); apply the collision check to the final displayed text, names included; fixtures for same institution / different collection and for equal names |
| 3 | Round-13 finding 3 fixed (headers record rounds 12 and 13 and 1.6.5 as unreviewed at build time; the example marks outputs illustrative and states the point-only Start/End handoff); provenance stays `semapv:UnspecifiedMatching`, review 1 of 2. Remaining defect: the checklist's mapping-output cell still points to 1.6.4 and its protocol history opens with 1.7.3 | minor | True on both counts: `set_config.main.yaml` lines 73–74, `set_config.core.yaml` lines 74–75, `worked_example.md` lines 3 and 88 are fixed; `checklist_answers.yaml` line 30 (Mapping C7 → `mapping/versions/1.6.4/...`) and line 34 (B8 "protocol 1.7.3 (…") in the snapshot, and the same lines in the live `protocol/checklist_answers.yaml` | point C7 to 1.6.5 and B8 to 1.7.4, then regenerate the workbook; a documentation fix, no mapping change |
| 4 | R35's note treats `PropertyValue.name` as a declared collection namespace; the confirmations should state the collection scope | minor | Partly: `test_records.tsv` line 230 puts `NHMUK` / `MNHN` in `PropertyValue.name`, and P7 (`conventions.md` line 144) says a namespace is "stated with the value" without naming where; whether `name` carries it is a reading, not a rule. The expected `NONE` does not depend on it: the written values are equal text (`42`), so the collision rule sends the relationship to the submitter either way | state the collection scope in R35's confirmations, or say in P7 which property carries the namespace |

## Route

Per the owner's decision (2026-12-10), round 14 is the last AI review round: the AI review loop stops here, whatever
it found. Nothing is applied: no fix round follows, and the mapping, protocol and snapshots stay as in 1.6.5. The four
findings above are handed to the human reviewer (Reviewer 2 in [review_record.md](review_record.md)) as a checklist.

Most important for that reviewer:
1. **Finding 1 (event routing):** decide how P5's Default and "Other event" cases combine, and whether an earlier,
   non-ex-situ line can be chosen by review for the Start/End fields; these can change the written value or the
   submitter handoff (M86–M89 and the seven ordinary rows that point to P5).
2. **Finding 2 (specimen identity):** decide whether an institution is enough as a namespace or collection scope is
   needed, and whether the collision check covers displayed names; this can merge or suppress relationship claims
   (M58–M60).
3. Findings 3 and 4 are documentation (a checklist cell and a fixture note) and change no output.

After the triage (2026-12-10): finding 3 fixed in the live `protocol/checklist_answers.yaml` only (Mapping C7 → 1.6.5, B8 opens with protocol 1.7.4; workbook and `protocol.md` regenerated). This is a record fix, not a mapping change; the 1.6.5 snapshot copy keeps the old text (owner decision 1A).

## Owner decision and what was done (2026-12-10)

The owner decided (decision B) that the mapping is about keys, not values: a crosswalk row says which field feeds
which field, and the value handling the rows had grown over the review rounds is converter logic, which the README
declares out of scope. Set 1.7.0, protocol 1.8.0. No pair, predicate, score, disposition or combination changed;
only `value_transformation`, the headers and `protocol/conventions.md` changed. The value handling moved to
[docs/converter-notes.md](../docs/converter-notes.md), outside the mapping's scope and not reviewed.

| # | Outcome |
|---|---|
| 1 | Closed as out of the mapping's scope: how several event values for one field are sorted is value handling. Both readings (Default next to another event; an earlier, non-ex-situ line for Start/End) are listed as open items 1 and 2 in [converter-notes.md](../docs/converter-notes.md#open-items), for whoever writes a converter. Not decided. |
| 2 | Closed as out of the mapping's scope: whether two links name one specimen, and when the written text collides, is value handling for the relationship text. Both readings (institution vs collection scope; identifiers vs displayed text) are listed as open items 3 and 4 in the converter notes. Not decided. |
| 3 | Already fixed in the live answers after the triage (Mapping C7, B8; now point to 1.7.0 and protocol 1.8.0). |
| 4 | Closed as out of the mapping's scope: R35's note concerns value handling; listed as open item 5 in the converter notes. R35's expected value is unchanged. |

1.7.0 is unreviewed by the AI loop; the human reviewer is next ([review_record.md](review_record.md)).
