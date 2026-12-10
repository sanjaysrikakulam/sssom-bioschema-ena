"""Tests for score_transfer.py. Run from the repository root: python3 -I skill-eval/blind-test/test_score_transfer.py"""
import os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import score_transfer as T  # noqa: E402

EXP = ("record_id\tfield\tsource_path\texpected\tpattern\n"
       "R1\tsex\tsex\tfemale\tcomponent\n"
       "R1\tLatitude Start\tlocationOfOrigin.geo.line[first].latitude\t54.1\tordered-path\n"
       "R2\tLatitude Start\t-\tNONE\tordered-path\n"
       "R2\tsex\t-\tNONE\tcomponent\n")
HDR = "record_id\tfield\trows_used\tsource_path\toutput\tpath_agrees\toutput_agrees\treason\n"


def write(d, name, text):
    p = os.path.join(d, name)
    open(p, "w", encoding="utf-8").write(text)
    return p


class Score(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.exp = write(self.d, "expected.tsv", EXP)

    def run_cli(self, *judge):
        return subprocess.run([sys.executable, "-I", os.path.join(HERE, "score_transfer.py"), "--expected", self.exp, *judge],
                              capture_output=True, text=True)

    def test_counts(self):
        j = write(self.d, "judge-sonnet-1.tsv", HDR +
                  "R1\tsex\tsex->sex\tsex\tfemale\ty\ty\tok\n"
                  "R1\tLatitude Start\tlocationOfOrigin->latitude_start\tlocationOfOrigin.geo.line[last].latitude\t54.3\tn\tn\tused last point\n"
                  "R2\tLatitude Start\tlocationOfOrigin->latitude_start\tlocationOfOrigin.geo.polygon\t54.1\tn\tn\twrote from a polygon\n"
                  "R2\tsex\t-\t-\tNONE\ty\ty\tno value\n")
        s = T.score(T.read_expected(self.exp), T.read_judge(j))
        self.assertEqual(s, {"lines": 4, "value_lines": 2, "agree_value": 1, "none_lines": 2, "agree_none": 1,
                             "false_writes": 1, "missed": 0, "wrong_value_or_path": 1, "unscorable": 0,
                             "mapped_value_lines": 2, "agree_mapped": 1, "agree_value_lenient": 1})

    def test_missed_and_unscorable(self):
        j = write(self.d, "judge-codex-1.tsv", HDR +
                  "R1\tsex\t-\t-\tNONE\tn\tn\tno row for sex\n"
                  "R1\tLatitude Start\tlocationOfOrigin->latitude_start\t?\t?\tunscorable\tunscorable\ttext cannot be applied\n"
                  "R2\tLatitude Start\t-\t-\tNONE\ty\ty\t-\n"
                  "R2\tsex\t-\t-\tNONE\ty\ty\t-\n")
        s = T.score(T.read_expected(self.exp), T.read_judge(j))
        self.assertEqual((s["missed"], s["unscorable"], s["agree_value"], s["agree_none"], s["mapped_value_lines"]), (1, 1, 0, 2, 1))

    def test_cli_prints_one_line_per_judge_file(self):
        j = write(self.d, "judge-sonnet-1.tsv", HDR + "".join(
            f"{r}\t{f}\t-\t-\tNONE\ty\ty\t-\n" for r, f in [("R1", "sex"), ("R1", "Latitude Start"), ("R2", "Latitude Start"), ("R2", "sex")]))
        p = self.run_cli(j)
        self.assertEqual(p.returncode, 0, p.stderr)
        lines = p.stdout.strip().split("\n")
        self.assertEqual(lines[0].split("\t")[0], "judge")
        self.assertEqual(lines[1].split("\t")[:3], ["judge-sonnet-1.tsv", "4", "2"])

    def test_missing_line_exits_2(self):
        j = write(self.d, "judge-x.tsv", HDR + "R1\tsex\t-\t-\tNONE\ty\ty\t-\n")
        p = self.run_cli(j)
        self.assertEqual(p.returncode, 2)
        self.assertIn("missing", p.stderr)

    def test_duplicate_or_bad_value_exits_2(self):
        body = "".join(f"{r}\t{f}\t-\t-\tNONE\ty\ty\t-\n" for r, f in [("R1", "sex"), ("R1", "Latitude Start"), ("R2", "Latitude Start"), ("R2", "sex")])
        dup = write(self.d, "judge-dup.tsv", HDR + body + "R1\tsex\t-\t-\tNONE\ty\ty\t-\n")
        bad = write(self.d, "judge-bad.tsv", HDR + body.replace("\ty\ty\t-\n", "\tmaybe\ty\t-\n", 1))
        for j in (dup, bad):
            p = self.run_cli(j)
            self.assertEqual(p.returncode, 2, j)


    def test_lenient_separator_only_for_named_fields(self):
        exp = write(self.d, "exp2.tsv", "record_id\tfield\tsource_path\texpected\tpattern\n"
                    "R1\tregion\tp\tOxfordshire:Wytham\tcomponent\n"
                    "R2\tregion\tp\tSchleswig-Holstein:Helgoland\tcomponent\n"
                    "R3\tregion\tp\tA:B\tcomponent\n"
                    "R4\tregion\tp\tA:B\tcomponent\n"
                    "R1\tcollected_by\tq\tJan Weber, Mia Hof\tcomponent\n")
        j = write(self.d, "judge-l.tsv", HDR +
                  "R1\tregion\tx\tp\tOxfordshire, Wytham\ty\tn\tcomma\n"
                  "R2\tregion\tx\tp\tSchleswig-Holstein | Helgoland\ty\tn\tpipe\n"
                  "R3\tregion\tx\tp\tB:A\ty\tn\torder differs\n"
                  "R4\tregion\tx\tother\tA, B\tn\tn\twrong path\n"
                  "R1\tcollected_by\tx\tq\tJan Weber; Mia Hof\ty\tn\tsemicolon\n")
        e, jj = T.read_expected(exp), T.read_judge(j)
        self.assertEqual(T.score(e, jj)["agree_value"], 0)
        s = T.score(e, jj, lenient_fields={"region"})
        self.assertEqual((s["agree_value"], s["agree_value_lenient"]), (0, 2))
        s = T.score(e, jj, lenient_fields={"region", "collected_by"})
        self.assertEqual(s["agree_value_lenient"], 3)
        strict = T.score(e, jj)
        self.assertEqual({k: v for k, v in s.items() if k != "agree_value_lenient"},
                         {k: v for k, v in strict.items() if k != "agree_value_lenient"})

    def test_cli_lenient_column(self):
        j = write(self.d, "judge-sonnet-1.tsv", HDR +
                  "R1\tsex\tx\tsex\tfemale\ty\ty\tok\n"
                  "R1\tLatitude Start\t-\t-\tNONE\tn\tn\t-\n"
                  "R2\tLatitude Start\t-\t-\tNONE\ty\ty\t-\n"
                  "R2\tsex\t-\t-\tNONE\ty\ty\t-\n")
        p = self.run_cli("--lenient-separator", "sex", j)
        self.assertEqual(p.returncode, 0, p.stderr)
        hdr, row = [l.split("\t") for l in p.stdout.strip().split("\n")]
        self.assertEqual(row[hdr.index("agree_value_lenient")], "1")


if __name__ == "__main__":
    unittest.main()
