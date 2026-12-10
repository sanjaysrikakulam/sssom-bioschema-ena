"""generalisation_summary.py with an invented two-field checklist and two invented runs."""
import os, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import generalisation_summary as gs  # noqa: E402

XML = """<?xml version="1.0" encoding="UTF-8"?>
<CHECKLIST_SET><CHECKLIST accession="ERC999999" checklistType="Sample"><DESCRIPTOR>
<FIELD_GROUP><NAME>g</NAME>
<FIELD><LABEL>field one</LABEL><NAME>field_one</NAME><DESCRIPTION>d</DESCRIPTION><FIELD_TYPE><TEXT_FIELD/></FIELD_TYPE><MANDATORY>mandatory</MANDATORY><MULTIPLICITY>single</MULTIPLICITY></FIELD>
<FIELD><LABEL>field two</LABEL><NAME>field_two</NAME><DESCRIPTION>d</DESCRIPTION><FIELD_TYPE><TEXT_FIELD/></FIELD_TYPE><MANDATORY>optional</MANDATORY><MULTIPLICITY>single</MULTIPLICITY></FIELD>
</FIELD_GROUP></DESCRIPTOR></CHECKLIST></CHECKLIST_SET>
"""
HEAD = "subject_id\tsubject_label\tpredicate_id\tobject_id\tobject_label\tmapping_justification\n"
RUN_A = HEAD + ("ex:alpha\talpha\tskos:exactMatch\tERC999999:field_one\tfield one\tsemapv:UnspecifiedMatching\n"
                "ex:beta\tbeta\tskos:narrowMatch\tERC999999:field_two\tfield two\tsemapv:UnspecifiedMatching\n"
                "ex:gamma\tgamma\tskos:exactMatch\tsssom:NoTermFound\t\tsemapv:UnspecifiedMatching\n")
RUN_B = HEAD + ("ex:alpha\talpha\tskos:narrowMatch\tERC999999:field_one\tfield one\tsemapv:UnspecifiedMatching\n"
                "sssom:NoTermFound\t\tskos:exactMatch\tERC999999:field_two\tfield two\tsemapv:UnspecifiedMatching\n")


class TestSummary(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        p = lambda n, t: (open(os.path.join(self.d.name, n), "w").write(t), os.path.join(self.d.name, n))[1]
        self.xml, self.a, self.b = p("c.xml", XML), p("a.sssom.tsv", RUN_A), p("b.sssom.tsv", RUN_B)
        self.fields = gs.ex.parse_checklist(self.xml, "ERC999999")
        self.idx = gs.target_index(self.fields)

    def tearDown(self):
        self.d.cleanup()

    def test_counts(self):
        a = gs.summarise(self.a, self.fields, self.idx)
        self.assertEqual((a["rows"], a["positive"], a["ntf_source"], a["ntf_target"]), (3, 2, 1, 0))
        self.assertEqual((a["fields_covered"], a["mandatory_covered"], a["sources_mapped"]), (2, 1, 2))
        b = gs.summarise(self.b, self.fields, self.idx)
        self.assertEqual((b["positive"], b["ntf_target"], b["fields_covered"]), (1, 1, 1))

    def test_disagreements(self):
        runs = {"a": gs.summarise(self.a, self.fields, self.idx), "b": gs.summarise(self.b, self.fields, self.idx)}
        d = gs.disagreements(runs)
        self.assertEqual(d, {("alpha", "field_one"): {"a": "exactMatch", "b": "narrowMatch"},
                             ("beta", "field_two"): {"a": "narrowMatch", "b": ""}})
        text = gs.render("ERC999999", self.fields, runs)
        self.assertIn("2 differ", text)
        self.assertIn("| beta | field_two | narrowMatch | – |", text)


if __name__ == "__main__":
    unittest.main()
