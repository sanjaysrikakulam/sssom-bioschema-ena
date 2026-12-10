#!/usr/bin/env python3
"""Tests for the selectable reference version in compare_blind.py and diff_runs.py.
Run from anywhere: python3 -I skill-eval/blind-test/test_compare_ref.py"""
import contextlib, io, os, shutil, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import compare_blind as C  # noqa: E402

AGENTS = ["sonnet", "codex", "pi-qwen", "pi-deepseek"]
CB, DR = os.path.join(HERE, "compare_blind.py"), os.path.join(HERE, "diff_runs.py")
REL = "skill-eval/blind-test"


def run(*args):
    return subprocess.run([sys.executable, "-I", *args], cwd=ROOT, capture_output=True, text=True)


def rd(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def same(a, b):
    with open(a, "rb") as x, open(b, "rb") as y:
        return x.read() == y.read()


class T(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.d)

    def test_default_ref_is_142(self):
        self.assertEqual(C.ref_paths(), C.REF)
        self.assertEqual(C.ref_paths("1.4.2"), C.REF)
        self.assertEqual(C.inv_dir(), C.INV)
        self.assertTrue(C.INV.endswith(os.path.join("versions", "1.4.2", "inventory")))

    def test_ref_143_paths_exist(self):
        ps = C.ref_paths("1.4.3")
        self.assertEqual(len(ps), 2)
        for p in ps:
            self.assertIn(os.path.join("versions", "1.4.3"), p)
            self.assertTrue(os.path.isfile(p), p)
        self.assertTrue(os.path.isdir(C.inv_dir("1.4.3")))

    def test_unknown_version_exits_2(self):
        out = os.path.join(self.d, "x.md")
        p = run(CB, f"{REL}/runs/iteration-3/sonnet", "sonnet", "--ref", "9.9.9", "--out", out)
        self.assertEqual(p.returncode, 2, p.stderr)
        self.assertIn("9.9.9", p.stderr)
        self.assertFalse(os.path.exists(out))
        out = os.path.join(self.d, "y.md")
        for args in (["reference@9.9.9", f"{REL}/runs/iteration-3/sonnet"],
                     [f"{REL}/runs/iteration-3/sonnet", "reference@9.9.9"]):
            p = run(DR, *args, "--out", out)
            self.assertEqual(p.returncode, 2, p.stderr)
            self.assertIn("9.9.9", p.stderr)
            self.assertFalse(os.path.exists(out))

    def test_reports_iteration3_unchanged(self):
        for a in AGENTS:
            out = os.path.join(self.d, a + ".md")
            p = run(CB, f"{REL}/runs/iteration-3/{a}", a, "--out", out)
            self.assertEqual(p.returncode, 0, p.stderr)
            self.assertTrue(same(out, os.path.join(HERE, "reports", "iteration-3", a + ".md")), a)

    def test_diffs_iteration3_unchanged(self):
        for a in AGENTS:
            out = os.path.join(self.d, a + ".diff.md")
            p = run(DR, "reference", f"{REL}/runs/iteration-3/{a}", "--set", "checklist", "--old-name",
                    "reference-1.4.2", "--new-name", f"{a}-it3", "--out", out)
            self.assertEqual(p.returncode, 0, p.stderr)
            self.assertTrue(same(out, os.path.join(HERE, "diffs", "iteration-3",
                                                   f"{a}_vs_reference.checklist.diff.md")), a)

    def test_ref_143_changes_heading_and_predicates(self):
        hit = 0
        for a in AGENTS:
            o2, o3 = os.path.join(self.d, a + "2.md"), os.path.join(self.d, a + "3.md")
            self.assertEqual(run(CB, f"{REL}/runs/iteration-3/{a}", a, "--out", o2).returncode, 0)
            self.assertEqual(run(CB, f"{REL}/runs/iteration-3/{a}", a, "--ref", "1.4.3", "--out", o3).returncode, 0)
            t2, t3 = rd(o2), rd(o3)
            self.assertIn("| Predicate | reference 1.4.2 |", t2)
            self.assertIn("| Predicate | reference 1.4.3 |", t3)
            self.assertNotIn("reference 1.4.2", t3)
            for line in t3.splitlines():
                if line.startswith("| project → project name |"):
                    cells = [c.strip() for c in line.split("|")]
                    self.assertTrue(cells[3].startswith("exactMatch"), line)
                    hit += 1
        # at least one run differs from the 1.4.3 owner decision, so the pair is listed
        self.assertGreaterEqual(hit, 1)

    def _dup_run(self):
        src = os.path.join(HERE, "runs", "iteration-3", "sonnet")
        dst = os.path.join(self.d, "dup")
        shutil.copytree(src, dst)
        f = os.path.join(dst, "bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv")
        lines = rd(f).split("\n")
        i = next(k for k, l in enumerate(lines) if "project name" in l.lower() and not l.startswith("#")
                 and "NoTermFound" not in l)
        lines.insert(i + 1, lines[i])
        with open(f, "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines))
        return dst

    def test_duplicate_pair_warning(self):
        dst = self._dup_run()
        out = os.path.join(self.d, "r.md")
        self.assertEqual(run(CB, dst, "dup", "--out", out).returncode, 0)
        self.assertRegex(rd(out), r"- Warning: duplicate pair .+ → .+ \(first row kept\)")
        # no warning on a clean run
        out2 = os.path.join(self.d, "r2.md")
        run(CB, f"{REL}/runs/iteration-3/sonnet", "sonnet", "--out", out2)
        self.assertNotIn("Warning: duplicate", rd(out2))
        # diff_runs: stderr warning
        p = run(DR, "reference", dst, "--set", "checklist", "--out", os.path.join(self.d, "d.md"))
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertRegex(p.stderr, r"- Warning: duplicate pair .+ → .+ \(first row kept\)")
        p = run(DR, "reference", f"{REL}/runs/iteration-3/sonnet", "--out", os.path.join(self.d, "d2.md"))
        self.assertNotIn("Warning", p.stderr)

    def test_diff_reference_at_version(self):
        a = "sonnet"
        o2, o3, o4 = (os.path.join(self.d, n) for n in ("a.md", "b.md", "c.md"))
        run(DR, "reference", f"{REL}/runs/iteration-3/{a}", "--old-name", "r", "--out", o2)
        run(DR, "reference@1.4.2", f"{REL}/runs/iteration-3/{a}", "--old-name", "r", "--out", o4)
        p = run(DR, "reference@1.4.3", f"{REL}/runs/iteration-3/{a}", "--out", o3)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertTrue(same(o2, o4))      # bare "reference" == reference@1.4.2 
        t3 = rd(o3)
        self.assertIn("reference-1.4.3", t3)
        self.assertNotEqual(rd(o2).replace("`r`", "x"), t3.replace("reference-1.4.3", "r"))
        o5 = os.path.join(self.d, "e.md")
        run(DR, "reference@1.4.2", f"{REL}/runs/iteration-3/{a}", "--out", o5)
        self.assertIn("reference-1.4.2", rd(o5))
        # 1.4.3 reference has project -> exactMatch; the run's row is a change in the diff


if __name__ == "__main__":
    unittest.main()
