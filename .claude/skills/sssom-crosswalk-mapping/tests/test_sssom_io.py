import os, tempfile, unittest
from tests._util import FIXTURES, SK
import sssom_io

SCHEMA = os.path.join(SK, "assets", "sssom_schema_v1.0.0.yaml")


class SssomIoTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = sssom_io.load_schema(SCHEMA)

    def test_schema_facts(self):
        s = self.schema
        self.assertIn("license", s.required_set)
        self.assertIn("mapping_set_id", s.required_set)
        self.assertIn("mapping_justification", s.required_row)
        self.assertIn("object_source", s.propagatable)
        self.assertIn("curation_rule_text", s.multivalued)
        self.assertNotIn("comment", s.multivalued)
        self.assertEqual(s.enums["mapping_cardinality"], ["1:1", "1:n", "n:1", "1:0", "0:1", "n:n"])

    def test_read_fixture(self):
        doc = sssom_io.read_sssom(os.path.join(FIXTURES, "valid_min.sssom.tsv"), self.schema)
        self.assertEqual(doc.problems, [])
        self.assertEqual(doc.meta["mapping_set_id"], "https://w3id.org/gbh2026/mappings/test")
        self.assertEqual(len(doc.rows), 2)
        self.assertEqual(doc.rows[0]["author_id"], ["orcid:0000-0002-1825-0097"])
        self.assertEqual(doc.raw[0][0], 17)  # 15 metadata lines + header, first data row is line 16

    def test_round_trip_pipes_quotes_and_lists(self):
        meta = {"curie_map": {"ex": "http://example.org/ex/"}, "mapping_set_id": "https://x.org/s",
                "license": "https://creativecommons.org/licenses/by/4.0/"}
        cols = ["subject_id", "predicate_id", "object_id", "mapping_justification", "curation_rule_text", "comment"]
        rows = [{"subject_id": "ex:a", "predicate_id": "skos:exactMatch", "object_id": "ex:b",
                 "mapping_justification": "semapv:UnspecifiedMatching",
                 "curation_rule_text": ["take value", "convert to ISO 8601"],
                 "comment": 'a | b and "quoted" text'}]
        p = os.path.join(tempfile.mkdtemp(), "o.sssom.tsv")
        sssom_io.write_sssom(p, meta, rows, cols, self.schema)
        doc = sssom_io.read_sssom(p, self.schema)
        self.assertEqual(doc.problems, [])
        self.assertEqual(doc.rows[0]["curation_rule_text"], ["take value", "convert to ISO 8601"])
        self.assertEqual(doc.rows[0]["comment"], 'a | b and "quoted" text')
        self.assertEqual(doc.meta, meta)

    def test_writer_rejects_tab_and_newline(self):
        meta = {"mapping_set_id": "https://x.org/s", "license": "https://x.org/l"}
        p = os.path.join(tempfile.mkdtemp(), "o.tsv")
        for bad in ["a\tb", "a\nb", "a\rb"]:
            with self.assertRaises(ValueError):
                sssom_io.write_sssom(p, meta, [{"comment": bad}], ["comment"], self.schema)

    def test_reader_handles_quoted_tab(self):
        p = os.path.join(tempfile.mkdtemp(), "q.tsv")
        with open(p, "w") as fh:
            fh.write("#mapping_set_id: https://x.org/s\n#license: https://x.org/l\n")
            fh.write("subject_id\tcomment\n")
            fh.write('ex:a\t"has\ttab"\n')
        doc = sssom_io.read_sssom(p, self.schema)
        self.assertEqual(doc.rows[0]["comment"], "has\ttab")

    def test_duplicate_header_and_wrong_width_reported(self):
        p = os.path.join(tempfile.mkdtemp(), "bad.tsv")
        with open(p, "w") as fh:
            fh.write("#mapping_set_id: https://x.org/s\n#license: https://x.org/l\n")
            fh.write("subject_id\tcomment\tcomment\n")
            fh.write("ex:a\tc\n")
        doc = sssom_io.read_sssom(p, self.schema)
        codes = {i.code for i in doc.problems}
        self.assertIn("duplicate_column", codes)
        self.assertIn("row_width", codes)
        self.assertEqual([i.line for i in doc.problems if i.code == "row_width"], [4])
