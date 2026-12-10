"""Tests for score_curated.py with an invented three-field sheet (no real curated data)."""
import contextlib
import io
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score_curated as S  # noqa: E402

SHEET = ("# curie_map: invented\r\n"
         "subject_id\tsubject_label\tpredicate_id\tobject_id\tobject_label\tcomment\trefinements\r\n"
         "ENA_53:sex\tsex\tskos:exactMatch\tbioschemas:sex\tsex\tinvented\t\r\n"
         "ENA_53:habitat\thabitat\tskos:broadMatch\tbioschemas:locationOfOrigin\tlocationOfOrigin\tinvented\t\r\n"
         "ENA_53:depth\tdepth\t\t\t\tno mapping\t\r\n")
SPLIT = "property\tfield\tkind\thalf\nsex\tsex\tmapped\ttrain\nlocationOfOrigin\thabitat\tmapped\theldout\n"
RUN = ("# mapping_set_id: x\n"
       "subject_id\tsubject_label\tpredicate_id\tobject_id\tobject_label\n"
       "b:sex\tsex\tskos:exactMatch\tE:sex\tsex\n"
       "b:locationOfOrigin\tlocationOfOrigin\tskos:broadMatch\tE:habitat\thabitat\n"
       "b:depthX\tdepthX\tskos:exactMatch\tE:depth\tdepth\n"
       "b:other\tother\tskos:exactMatch\tE:unrelated\tunrelated\n"
       "sssom:NoTermFound\t\tskos:exactMatch\tE:x\tx\n")


class ScoreCurated(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.p = {}
        for name, text in (("sheet", SHEET), ("split", SPLIT), ("run", RUN)):
            self.p[name] = os.path.join(self.d, name + ".tsv")
            with open(self.p[name], "w", encoding="utf-8", newline="") as f:
                f.write(text)

    def out(self, *args, env=None):
        buf = io.StringIO()
        old = dict(os.environ)
        os.environ.pop("CURATED_SHEET", None)
        os.environ.pop("CURATED_SPLIT", None)
        os.environ.update(env or {})
        try:
            with contextlib.redirect_stdout(buf):
                S.main(list(args))
        finally:
            os.environ.clear()
            os.environ.update(old)
        return [l.split("\t") for l in buf.getvalue().splitlines()]

    def test_counts_and_flip(self):
        # habitat: sheet broadMatch (field -> property) is narrowMatch read property -> field, so the run's
        # broadMatch does not agree; sex agrees; depth is a "no mapping" field, so the run pair counts as not in sheet.
        rows = self.out("--sheet", self.p["sheet"], self.p["run"])
        self.assertEqual(rows[0], ["run", "found", "same_pred", "not_in_sheet"])
        self.assertEqual(rows[1][1:], ["2/2", "1/2", "1"])

    def test_split_adds_halves(self):
        rows = self.out("--sheet", self.p["sheet"], "--split", self.p["split"], self.p["run"])
        self.assertEqual(rows[1][4:], ["1/1", "1/1", "1/1", "0/1"])

    def test_sheet_from_environment(self):
        rows = self.out(self.p["run"], env={"CURATED_SHEET": self.p["sheet"]})
        self.assertEqual(rows[1][1], "2/2")

    def test_no_sheet_is_a_usage_error(self):
        with self.assertRaises(SystemExit) as e, contextlib.redirect_stderr(io.StringIO()):
            self.out(self.p["run"])
        self.assertEqual(e.exception.code, 2)

    def test_split_missing_a_pair_fails(self):
        with open(self.p["split"], "w") as f:
            f.write("property\tfield\tkind\thalf\nsex\tsex\tmapped\ttrain\n")
        with self.assertRaises(SystemExit):
            self.out("--sheet", self.p["sheet"], "--split", self.p["split"], self.p["run"])


if __name__ == "__main__":
    unittest.main()
