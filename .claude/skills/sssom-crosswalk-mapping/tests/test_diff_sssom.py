import contextlib, csv, io, os, subprocess, sys, tempfile, unittest
from tests._util import SCRIPTS
from tests._util import SK  # noqa: F401  (puts scripts/ on sys.path)
import diff_sssom

HEAD = ("#curie_map:\n#  s: https://example.org/s/\n#  o: https://example.org/o/\n"
        "#mapping_set_id: https://example.org/set\n#mapping_set_version: {v}\n#license: https://example.org/l\n")
COLS = ["subject_id", "subject_label", "predicate_id", "object_id", "object_label", "mapping_justification",
        "confidence", "comment"]
OUT = ["change", "subject_id", "subject_label", "predicate_id", "object_id", "object_label", "field", "old_value",
       "new_value"]

TITLE = {"subject_id": "s:title", "subject_label": "title", "predicate_id": "skos:closeMatch",
         "object_id": "o:title", "object_label": "title", "mapping_justification": "semapv:UnspecifiedMatching",
         "confidence": "0.85", "comment": "Same meaning."}
DATE = {"subject_id": "s:alpha", "subject_label": "alpha", "predicate_id": "skos:narrowMatch", "object_id": "o:beta",
        "object_label": "beta field", "mapping_justification": "semapv:UnspecifiedMatching",
        "confidence": "0.8", "comment": "Alpha values."}
NAME = {"subject_id": "s:name", "subject_label": "name", "predicate_id": "skos:exactMatch",
        "object_id": "sssom:NoTermFound", "mapping_justification": "semapv:UnspecifiedMatching",
        "comment": "No field."}


def _q(v):
    return '"' + v.replace('"', '""') + '"' if any(c in v for c in '\t\n"') else v


def _tsv(path, rows, version="1.0.0", cols=COLS, head=None):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(head if head is not None else HEAD.format(v=version))
        f.write("\t".join(cols) + "\n")
        for r in rows:
            f.write("\t".join(_q(r.get(c, "")) for c in cols) + "\n")


def _line(change, row, field, old, new):
    return [change, row.get("subject_id", ""), row.get("subject_label", ""), row.get("predicate_id", ""),
            row.get("object_id", ""), row.get("object_label", ""), field, old, new]


class DiffSssomTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.old = os.path.join(self.tmp.name, "old.sssom.tsv")
        self.new = os.path.join(self.tmp.name, "new.sssom.tsv")

    def run_main(self, *args):
        """Run main() in-process; return (exit code, stdout, stderr)."""
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = diff_sssom.main([self.old, self.new, *args])
        return code, out.getvalue(), err.getvalue()

    def lines(self, *args, delimiter="\t"):
        code, out, _ = self.run_main(*args)
        rows = list(csv.reader(io.StringIO(out), delimiter=delimiter))
        self.assertEqual(rows[0], OUT)
        return code, rows[1:]

    # --- no differences ---------------------------------------------------------------------------------------
    def test_identical_files_give_header_only_and_exit_0(self):
        _tsv(self.old, [TITLE, NAME])
        _tsv(self.new, [TITLE, NAME])
        code, rows = self.lines()
        self.assertEqual((code, rows), (0, []))

    def test_row_order_is_not_a_difference(self):
        _tsv(self.old, [TITLE, NAME])
        _tsv(self.new, [NAME, TITLE])
        self.assertEqual(self.lines(), (0, []))

    # --- row changes ------------------------------------------------------------------------------------------
    def test_changed_values_one_line_per_field_in_column_order(self):
        _tsv(self.old, [TITLE, NAME])
        _tsv(self.new, [dict(TITLE, predicate_id="skos:exactMatch", comment="Same meaning; note."), NAME])
        code, rows = self.lines()
        new_title = dict(TITLE, predicate_id="skos:exactMatch")
        self.assertEqual(code, 1)
        self.assertEqual(rows, [
            _line("value_changed", new_title, "predicate_id", "skos:closeMatch", "skos:exactMatch"),
            _line("value_changed", new_title, "comment", "Same meaning.", "Same meaning; note."),
        ])

    def test_added_and_removed_rows_list_every_filled_field(self):
        _tsv(self.old, [TITLE, NAME])
        _tsv(self.new, [TITLE, DATE])
        code, rows = self.lines()
        self.assertEqual(code, 1)
        self.assertEqual(rows, [
            _line("row_removed", NAME, "mapping_justification", "semapv:UnspecifiedMatching", ""),
            _line("row_removed", NAME, "comment", "No field.", ""),
            _line("row_added", DATE, "mapping_justification", "", "semapv:UnspecifiedMatching"),
            _line("row_added", DATE, "confidence", "", "0.8"),
            _line("row_added", DATE, "comment", "", "Alpha values."),
        ])

    def test_added_row_with_only_id_fields_still_gets_one_line(self):
        bare = {"subject_id": "s:x", "predicate_id": "skos:exactMatch", "object_id": "o:x"}
        _tsv(self.old, [TITLE])
        _tsv(self.new, [TITLE, bare])
        self.assertEqual(self.lines(), (1, [_line("row_added", bare, "", "", "")]))

    def test_changed_object_shows_as_removed_plus_added(self):
        _tsv(self.old, [TITLE])
        moved = dict(TITLE, object_id="o:name", object_label="name")
        _tsv(self.new, [moved])
        _, rows = self.lines()
        self.assertEqual([r[:5] for r in rows if r[6] == "comment"],
                         [["row_removed", "s:title", "title", "skos:closeMatch", "o:title"],
                          ["row_added", "s:title", "title", "skos:closeMatch", "o:name"]])

    def test_key_option_with_predicate_turns_predicate_change_into_remove_plus_add(self):
        _tsv(self.old, [TITLE])
        _tsv(self.new, [dict(TITLE, predicate_id="skos:exactMatch")])
        _, rows = self.lines("--key", "subject_id,predicate_id,object_id")
        self.assertEqual(sorted({r[0] for r in rows}), ["row_added", "row_removed"])
        self.assertNotIn("value_changed", [r[0] for r in rows])

    # --- columns ----------------------------------------------------------------------------------------------
    def test_added_and_removed_columns_and_their_values(self):
        _tsv(self.old, [TITLE], cols=COLS)
        new_cols = [c for c in COLS if c != "confidence"] + ["author_id"]
        _tsv(self.new, [dict(TITLE, author_id="orcid:0000-0000-0000-0001")], cols=new_cols)
        code, rows = self.lines()
        self.assertEqual(code, 1)
        self.assertEqual(rows, [
            ["column_removed", "", "", "", "", "", "confidence", "", ""],
            ["column_added", "", "", "", "", "", "author_id", "", ""],
            _line("value_changed", TITLE, "author_id", "", "orcid:0000-0000-0000-0001"),
            _line("value_changed", TITLE, "confidence", "0.85", ""),
        ])

    # --- metadata ---------------------------------------------------------------------------------------------
    def test_metadata_changed_added_removed_and_nested_keys_flattened(self):
        _tsv(self.old, [TITLE])
        head = ("#curie_map:\n#  s: https://example.org/s/\n#  o: https://example.org/other/\n"
                "#mapping_set_id: https://example.org/set\n#mapping_set_version: 1.1.0\n"
                "#see_also:\n#- https://example.org/a\n")
        _tsv(self.new, [TITLE], head=head)
        code, rows = self.lines()
        self.assertEqual(code, 1)
        self.assertEqual(rows, [
            ["metadata_changed", "", "", "", "", "", "curie_map.o", "https://example.org/o/",
             "https://example.org/other/"],
            ["metadata_removed", "", "", "", "", "", "license", "https://example.org/l", ""],
            ["metadata_changed", "", "", "", "", "", "mapping_set_version", "1.0.0", "1.1.0"],
            ["metadata_added", "", "", "", "", "", "see_also", "", '["https://example.org/a"]'],
        ])

    def test_ignore_skips_columns_and_metadata_keys(self):
        _tsv(self.old, [TITLE])
        _tsv(self.new, [dict(TITLE, comment="Other.", confidence="0.9")], version="2.0.0")
        _, rows = self.lines("--ignore", "comment,mapping_set_version")
        self.assertEqual(rows, [_line("value_changed", TITLE, "confidence", "0.85", "0.9")])

    # --- output formats ---------------------------------------------------------------------------------------
    def test_csv_by_out_extension_keeps_tabs_newlines_and_quotes(self):
        _tsv(self.old, [TITLE])
        tricky = 'Line one,\twith "tab"\nline two'
        _tsv(self.new, [dict(TITLE, comment=tricky)])
        out = os.path.join(self.tmp.name, "diff.csv")
        code, stdout, _ = self.run_main("--out", out)
        self.assertEqual((code, stdout), (1, ""))
        with open(out, encoding="utf-8", newline="") as f:
            rows = list(csv.reader(f))
        self.assertEqual(rows, [OUT, _line("value_changed", TITLE, "comment", "Same meaning.", tricky)])

    def test_format_option_overrides_extension(self):
        _tsv(self.old, [TITLE])
        _tsv(self.new, [dict(TITLE, confidence="0.9")])
        out = os.path.join(self.tmp.name, "diff.txt")
        self.run_main("--out", out, "--format", "csv")
        with open(out, encoding="utf-8") as f:
            self.assertEqual(f.readline(), ",".join(OUT) + "\n")

    def test_summary_on_stderr(self):
        _tsv(self.old, [TITLE, NAME])
        _tsv(self.new, [dict(TITLE, confidence="0.9", comment="x"), DATE], version="1.1.0")
        _, _, err = self.run_main()
        self.assertEqual(err.strip().splitlines(), [
            "old: 2 rows, version 1.0.0; new: 2 rows, version 1.1.0 (rows matched on subject_id, object_id)",
            "metadata: 1 key changed; columns: 0 added, 0 removed; "
            "rows: 1 added, 1 removed, 1 changed (2 values)",
        ])

    # --- errors -----------------------------------------------------------------------------------------------
    def test_duplicate_key_is_an_error(self):
        _tsv(self.old, [TITLE, dict(TITLE, predicate_id="skos:broadMatch")])
        _tsv(self.new, [TITLE])
        code, out, err = self.run_main()
        self.assertEqual((code, out), (2, ""))
        self.assertIn("duplicate key s:title, o:title", err)

    def test_missing_key_column_is_an_error(self):
        _tsv(self.old, [TITLE])
        _tsv(self.new, [TITLE])
        code, _, err = self.run_main("--key", "subject_id,nope")
        self.assertEqual(code, 2)
        self.assertIn("key column nope is missing", err)

    def test_unreadable_file_is_an_error(self):
        _tsv(self.new, [TITLE])
        code, _, err = self.run_main()
        self.assertEqual(code, 2)
        self.assertTrue(err.startswith("error: "), err)

    def test_unwritable_out_is_an_error(self):
        _tsv(self.old, [TITLE])
        _tsv(self.new, [dict(TITLE, confidence="0.9")])
        code, out, err = self.run_main("--out", os.path.join(self.tmp.name, "no-such-dir", "d.csv"))
        self.assertEqual((code, out), (2, ""))
        self.assertTrue(err.startswith("error: "), err)

    def test_repeated_key_column_is_an_error(self):
        _tsv(self.old, [TITLE])
        _tsv(self.new, [TITLE])
        code, _, err = self.run_main("--key", "subject_id,subject_id")
        self.assertEqual(code, 2)
        self.assertIn("--key names subject_id twice", err)

    # --- forgiving comparison (default) and --strict ----------------------------------------------------------
    def test_numbers_equal_in_value_are_not_a_difference_unless_strict(self):
        _tsv(self.old, [TITLE])
        _tsv(self.new, [dict(TITLE, confidence="0.850")])
        code, out, err = self.run_main()
        self.assertEqual((code, out.splitlines()[1:]), (0, []))
        self.assertIn("1 value equal after normalising (numbers by value, lists in any order); "
                      "--strict lists it", err)
        self.assertEqual(self.lines("--strict"),
                         (1, [_line("value_changed", TITLE, "confidence", "0.85", "0.850")]))

    def test_numeric_comparison_only_in_numeric_columns(self):
        # comment is a text column: "0.85" vs "0.850" must stay a difference there
        _tsv(self.old, [dict(TITLE, comment="0.85")])
        _tsv(self.new, [dict(TITLE, comment="0.850")])
        self.assertEqual(self.lines(), (1, [_line("value_changed", TITLE, "comment", "0.85", "0.850")]))

    def test_non_numbers_in_a_numeric_column_compare_as_text(self):
        _tsv(self.old, [dict(TITLE, confidence="high")])
        _tsv(self.new, [dict(TITLE, confidence="High")])
        self.assertEqual(self.lines(), (1, [_line("value_changed", TITLE, "confidence", "high", "High")]))

    def test_only_plain_finite_numbers_are_normalised(self):
        pairs = [("0.9", " 0.9"), ("10", "1_0"), ("Inf", "Infinity"), ("NaN", "NaN ")]
        _tsv(self.old, [dict(TITLE, subject_id=f"s:{i}", confidence=a) for i, (a, _) in enumerate(pairs)])
        _tsv(self.new, [dict(TITLE, subject_id=f"s:{i}", confidence=b) for i, (_, b) in enumerate(pairs)])
        code, rows = self.lines()
        self.assertEqual(code, 1)
        self.assertEqual([(r[7], r[8]) for r in rows], pairs)

    def test_exponent_form_is_a_plain_number(self):
        _tsv(self.old, [dict(TITLE, confidence="0.5")])
        _tsv(self.new, [dict(TITLE, confidence="5e-1")])
        self.assertEqual(self.lines(), (0, []))

    def test_extension_slot_declared_as_number_compares_by_value(self):
        head = HEAD.format(v="1.0.0") + ("#extension_definitions:\n#- slot_name: base_confidence\n"
                                         "#  property: https://example.org/bc\n#  type_hint: xsd:double\n")
        cols = COLS + ["base_confidence"]
        _tsv(self.old, [dict(TITLE, base_confidence="0.8")], cols=cols, head=head)
        _tsv(self.new, [dict(TITLE, base_confidence="0.80")], cols=cols, head=head)
        self.assertEqual(self.lines(), (0, []))

    def test_multivalued_columns_ignore_order_but_not_content(self):
        cols = COLS + ["author_id", "see_also"]
        _tsv(self.old, [dict(TITLE, author_id="orcid:1|orcid:2", see_also="https://a|https://b"), DATE], cols=cols)
        _tsv(self.new, [dict(TITLE, author_id="orcid:2|orcid:1", see_also="https://a"), DATE], cols=cols)
        code, rows = self.lines()
        self.assertEqual((code, rows), (1, [_line("value_changed", TITLE, "see_also", "https://a|https://b",
                                                  "https://a")]))

    def test_pipe_in_a_text_column_is_not_a_list(self):
        _tsv(self.old, [dict(TITLE, comment="a|b")])
        _tsv(self.new, [dict(TITLE, comment="b|a")])
        self.assertEqual(self.lines(), (1, [_line("value_changed", TITLE, "comment", "a|b", "b|a")]))

    def test_metadata_list_order_ignored_unless_strict(self):
        h = "#mapping_set_id: https://example.org/set\n#see_also:\n#- https://a\n#- https://b\n"
        _tsv(self.old, [TITLE], head=h)
        _tsv(self.new, [TITLE], head=h.replace("https://a", "https://X").replace("https://b", "https://a")
             .replace("https://X", "https://b"))
        self.assertEqual(self.lines(), (0, []))
        self.assertEqual(self.lines("--strict"), (1, [
            ["metadata_changed", "", "", "", "", "", "see_also", '["https://a", "https://b"]',
             '["https://b", "https://a"]']]))

    def test_utf8_bom_is_accepted(self):
        _tsv(self.old, [TITLE])
        _tsv(self.new, [dict(TITLE, confidence="0.9")])
        with open(self.new, "rb") as f:
            data = f.read()
        with open(self.new, "wb") as f:
            f.write(b"\xef\xbb\xbf" + data)
        self.assertEqual(self.lines("--strict"), (1, [_line("value_changed", TITLE, "confidence", "0.85", "0.9")]))

    # --- wiring: the real entry point -------------------------------------------------------------------------
    def test_cli_entry_point(self):
        _tsv(self.old, [TITLE])
        _tsv(self.new, [dict(TITLE, confidence="0.9")])
        p = subprocess.run([sys.executable, "-I", os.path.join(SCRIPTS, "diff_sssom.py"), self.old, self.new],
                           capture_output=True, text=True, cwd=self.tmp.name)
        self.assertEqual(p.returncode, 1, p.stderr)
        self.assertEqual(list(csv.reader(io.StringIO(p.stdout), delimiter="\t")),
                         [OUT, _line("value_changed", TITLE, "confidence", "0.85", "0.9")])


if __name__ == "__main__":
    unittest.main()
