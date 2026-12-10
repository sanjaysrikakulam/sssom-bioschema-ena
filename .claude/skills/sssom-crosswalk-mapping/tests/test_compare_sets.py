import os, tempfile, unittest
from tests._util import SK  # noqa: F401  (puts scripts/ on sys.path)
import compare_sets

HEAD = "#mapping_set_id: https://example.org/set\n#mapping_set_version: {v}\n#license: https://example.org/l\n"
COLS = ["subject_id", "subject_label", "predicate_id", "object_id", "object_label", "mapping_justification",
        "confidence", "disposition", "comment"]


def _tsv(path, version, rows):
    with open(path, "w", encoding="utf-8") as f:
        f.write(HEAD.format(v=version))
        f.write("\t".join(COLS) + "\n")
        for r in rows:
            f.write("\t".join(r.get(c, "") for c in COLS) + "\n")


TITLE = {"subject_id": "s:title", "subject_label": "title", "predicate_id": "skos:closeMatch", "object_id": "o:title",
       "object_label": "title", "mapping_justification": "semapv:UnspecifiedMatching", "confidence": "0.85",
       "disposition": "conditional", "comment": "Same meaning."}
NOMATCH = {"subject_id": "s:name", "subject_label": "name", "predicate_id": "skos:exactMatch",
           "object_id": "sssom:NoTermFound", "mapping_justification": "semapv:UnspecifiedMatching",
           "disposition": "no-match", "comment": "No field."}
DATE = {"subject_id": "s:alpha", "subject_label": "alpha", "predicate_id": "skos:narrowMatch", "object_id": "o:beta",
        "object_label": "beta field", "mapping_justification": "semapv:UnspecifiedMatching",
        "confidence": "0.8", "disposition": "conditional", "comment": "Sample."}


class CompareSetsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.old = os.path.join(self.tmp.name, "old.sssom.tsv")
        self.new = os.path.join(self.tmp.name, "new.sssom.tsv")

    def test_changed_predicate_reported_with_old_and_new(self):
        _tsv(self.old, "1.0.0", [TITLE, NOMATCH])
        _tsv(self.new, "1.1.0", [dict(TITLE, predicate_id="skos:exactMatch", comment="Same meaning; note."), NOMATCH])
        md = compare_sets.compare(self.old, self.new)
        self.assertIn("| title → title (s:title → o:title) | predicate_id | skos:closeMatch | skos:exactMatch |", md)
        self.assertIn("Changed rows: 1", md)
        self.assertIn("Same meaning; note.", md)  # text changes shown in full

    def test_added_and_removed_rows_listed(self):
        _tsv(self.old, "1.0.0", [TITLE, DATE])
        _tsv(self.new, "1.1.0", [TITLE, NOMATCH])
        md = compare_sets.compare(self.old, self.new)
        self.assertIn("Added rows: 1", md)
        self.assertIn("Removed rows: 1", md)
        self.assertIn("name → sssom:NoTermFound", md)
        self.assertIn("alpha → beta field", md)

    def test_identical_rows_say_no_changes(self):
        _tsv(self.old, "1.0.0", [TITLE])
        _tsv(self.new, "1.0.0", [TITLE])
        md = compare_sets.compare(self.old, self.new)
        self.assertIn("No row changes.", md)

    def test_predicate_counts_cover_positive_rows_only(self):
        _tsv(self.old, "1.0.0", [TITLE, DATE, NOMATCH])
        _tsv(self.new, "1.1.0", [dict(TITLE, predicate_id="skos:exactMatch"),
                                 dict(DATE, predicate_id="skos:exactMatch"), NOMATCH])
        md = compare_sets.compare(self.old, self.new)
        self.assertIn("| skos:exactMatch | 0 | 2 |", md)
        self.assertIn("| skos:closeMatch | 1 | 0 |", md)
        self.assertIn("| no-match rows (sssom:NoTermFound) | 1 | 1 |", md)

    def test_header_changes_listed(self):
        _tsv(self.old, "1.0.0", [TITLE])
        _tsv(self.new, "1.1.0", [TITLE])
        md = compare_sets.compare(self.old, self.new)
        self.assertIn("| mapping_set_version | 1.0.0 | 1.1.0 |", md)

    def test_long_header_value_shown_in_full(self):
        long_old, long_new = "(1) " + "a" * 100, "(1) " + "a" * 100 + " (12) level 2"
        for path, c in ((self.old, long_old), (self.new, long_new)):
            _tsv(path, "1.0.0", [TITLE])
            with open(path, encoding="utf-8") as f:
                body = f.read()
            with open(path, "w", encoding="utf-8") as f:
                f.write(f"#comment: '{c}'\n" + body)
        md = compare_sets.compare(self.old, self.new)
        self.assertIn("### Header: comment", md)
        self.assertIn("(12) level 2", md)

    def test_dropped_column_counts_as_change(self):
        _tsv(self.old, "1.0.0", [TITLE])
        with open(self.new, "w", encoding="utf-8") as f:
            f.write(HEAD.format(v="1.1.0"))
            cols = [c for c in COLS if c != "confidence"]
            f.write("\t".join(cols) + "\n" + "\t".join(TITLE.get(c, "") for c in cols) + "\n")
        md = compare_sets.compare(self.old, self.new)
        self.assertIn("| title → title (s:title → o:title) | confidence | 0.85 |  |", md)
        self.assertIn("Columns removed: confidence", md)

    def test_duplicate_pair_is_rejected(self):
        _tsv(self.old, "1.0.0", [TITLE])
        _tsv(self.new, "1.1.0", [TITLE, dict(TITLE, comment="again")])
        with self.assertRaises(ValueError):
            compare_sets.compare(self.old, self.new)
        self.assertEqual(compare_sets.main([self.old, self.new]), 2)

    def test_quoted_field_with_hash_line_is_data_not_header(self):
        _tsv(self.old, "1.0.0", [TITLE])
        _tsv(self.new, "1.0.0", [TITLE])
        with open(self.new, encoding="utf-8") as f:
            body = f.read()
        body = body.replace("Same meaning.", '"Same meaning.\n# not a header line"')
        with open(self.new, "w", encoding="utf-8") as f:
            f.write(body)
        md = compare_sets.compare(self.old, self.new)
        self.assertIn("# not a header line", md)
        self.assertIn("Changed rows: 1", md)

    def test_added_row_shows_ids_and_values(self):
        _tsv(self.old, "1.0.0", [TITLE])
        _tsv(self.new, "1.1.0", [TITLE, DATE])
        md = compare_sets.compare(self.old, self.new)
        self.assertIn("s:alpha → o:beta", md)
        self.assertIn("skos:narrowMatch", md)
        self.assertIn("confidence 0.8", md)
        self.assertIn("disposition conditional", md)

    def test_different_set_ids_are_flagged(self):
        _tsv(self.old, "1.0.0", [TITLE])
        _tsv(self.new, "1.1.0", [TITLE])
        with open(self.new, encoding="utf-8") as f:
            body = f.read().replace("https://example.org/set", "https://example.org/other")
        with open(self.new, "w", encoding="utf-8") as f:
            f.write(body)
        md = compare_sets.compare(self.old, self.new)
        self.assertIn("Warning: the two files have different mapping_set_id", md)

    def test_pipe_in_label_is_escaped(self):
        _tsv(self.old, "1.0.0", [dict(TITLE, subject_label="a|b")])
        _tsv(self.new, "1.1.0", [dict(TITLE, subject_label="a|b", predicate_id="skos:exactMatch")])
        md = compare_sets.compare(self.old, self.new)
        self.assertIn("a\\|b", md)

    def test_duplicate_column_is_rejected(self):
        _tsv(self.old, "1.0.0", [TITLE])
        with open(self.new, "w", encoding="utf-8") as f:
            f.write(HEAD.format(v="1.1.0"))
            cols = COLS + ["comment"]
            f.write("\t".join(cols) + "\n" + "\t".join(TITLE.get(c, "") for c in COLS) + "\tother\n")
        with self.assertRaises(ValueError):
            compare_sets.compare(self.old, self.new)

    def test_unterminated_quote_is_rejected(self):
        _tsv(self.old, "1.0.0", [TITLE])
        _tsv(self.new, "1.0.0", [TITLE])
        with open(self.new, encoding="utf-8") as f:
            body = f.read().replace("Same meaning.", '"Same meaning.')
        with open(self.new, "w", encoding="utf-8") as f:
            f.write(body)
        with self.assertRaises(ValueError):
            compare_sets.compare(self.old, self.new)

    def test_newline_change_is_visible(self):
        _tsv(self.old, "1.0.0", [TITLE])
        _tsv(self.new, "1.0.0", [TITLE])
        with open(self.new, encoding="utf-8") as f:
            body = f.read().replace("Same meaning.", '"Same\nmeaning."')
        with open(self.new, "w", encoding="utf-8") as f:
            f.write(body)
        with open(self.old, encoding="utf-8") as f:
            body = f.read().replace("Same meaning.", "Same meaning.")
        md = compare_sets.compare(self.old, self.new)
        self.assertIn("Same\\nmeaning.", md)

    def test_added_row_shows_all_populated_fields(self):
        _tsv(self.old, "1.0.0", [TITLE])
        _tsv(self.new, "1.1.0", [TITLE, DATE])
        md = compare_sets.compare(self.old, self.new)
        self.assertIn("comment: Sample.", md)

    def test_cli_writes_report(self):
        _tsv(self.old, "1.0.0", [TITLE])
        _tsv(self.new, "1.1.0", [TITLE])
        out = os.path.join(self.tmp.name, "diff.md")
        self.assertEqual(compare_sets.main([self.old, self.new, "--out", out]), 0)
        with open(out, encoding="utf-8") as f:
            self.assertIn("mapping_set_version", f.read())


if __name__ == "__main__":
    unittest.main()
