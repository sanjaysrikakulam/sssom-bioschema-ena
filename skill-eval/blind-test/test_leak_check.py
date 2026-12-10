"""Tests for leak_check.py. Run: python3 -I skill-eval/blind-test/test_leak_check.py"""
import hashlib
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import leak_check  # noqa: E402

SOURCES = ["anatomicalStructure", "collectedBy", "project", "sex", "scientificName", "name"]
TARGETS = ["organism part", "collected by", "project name", "sex", "alias", "name"]

# Passages from skill 1.4.2 (commit e5b2e5e), predicate_and_confidence_rubric.md
LEX_TABLE_ROW = ("| `skos:broadMatch` | The **target** is a broader concept that includes the source | "
                 "`anatomicalStructure` → `organism part` (which also covers substances) |\n")
SEM_PROJECT = ("1. **Same thing, same referent?** Both fields record the same property of the same entity (sample, specimen,\n"
               "   organism) and the same event or project. A sample's own project is not necessarily the sequencing project ENA\n"
               "   asks for; a sample's name is not a GAL or specimen identifier, nor an ENA `alias` (the submitter's unique local\n"
               "   name) unless the record designates it as such. If not, the row is `relatedMatch` or no row.\n")


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


class Tree:
    def __init__(self, files):
        self.td = tempfile.TemporaryDirectory()
        self.dir = self.td.name
        for rel, content in files.items():
            p = os.path.join(self.dir, rel)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "w", encoding="utf-8") as f:
                f.write(content)

    def scan(self, allow=None, sources=SOURCES, targets=TARGETS):
        return leak_check.scan(self.dir, sources, targets, allow or set())

    def close(self):
        self.td.cleanup()


class LeakTests(unittest.TestCase):
    def tree(self, files):
        t = Tree(files)
        self.addCleanup(t.close)
        return t

    def kinds(self, fs):
        return [f.kind for f in fs]

    def test_pair_in_paragraph_over_two_lines_fails(self):
        t = self.tree({"a.md": "Intro.\n\nThe property anatomicalStructure\nholds the organ, like organism part.\n"})
        fs = t.scan()
        self.assertEqual(self.kinds(fs), ["FAIL"])
        self.assertEqual(fs[0].line, 3)
        self.assertEqual(fs[0].path, "a.md")

    def test_table_row_pair_fails(self):
        t = self.tree({"a.md": "| a | b |\n|---|---|\n| `collectedBy` | collected_by |\n| x | y |\n"})
        fs = t.scan()
        self.assertEqual(self.kinds(fs), ["FAIL"])
        self.assertEqual(fs[0].line, 3)

    def test_id_local_part_matches(self):
        d = self.tree({"inv/source_properties.tsv": "id\tlabel\nbs:localOnly\tLabelled\n",
                       "inv/target_fields.tsv": "id\tlabel\nE:x\tFoo Bar\n"})
        s, tg = leak_check.load_inventory(os.path.join(d.dir, "inv"))
        self.assertIn("localOnly", s)
        self.assertIn("Labelled", s)
        self.assertIn("foo bar", tg)

    def test_field_label_normalised(self):
        t = self.tree({"a.md": "Use collected_by with `collectedBy` here.\n"})
        self.assertEqual(self.kinds(t.scan()), ["FAIL"])
        t2 = self.tree({"a.md": "Use the collected-by field with collectedBy here.\n"})
        self.assertEqual(self.kinds(t2.scan()), ["FAIL"])

    def test_source_match_is_case_sensitive_whole_word(self):
        t = self.tree({"a.md": "collectedby and anatomicalStructures and Anatomicalstructure.\n"})
        self.assertEqual(t.scan(), [])

    def test_generic_pair_with_predicate_fails(self):
        t = self.tree({"a.md": "sex maps to sex with exactMatch.\n"})
        self.assertEqual(self.kinds(t.scan()), ["FAIL"])
        t2 = self.tree({"a.md": "sex maps to sex.\n"})
        self.assertEqual(t2.scan(), [])
        t3 = self.tree({"a.md": "sex -> name\n"})
        self.assertEqual(self.kinds(t3.scan()), ["FAIL"])

    def test_generic_word_alone_ok(self):
        t = self.tree({"a.md": "The name and description of the project; use the url when it is the same.\n"})
        self.assertEqual(t.scan(), [])

    def test_single_name_is_review(self):
        t = self.tree({"a.md": "Be careful with anatomicalStructure in general.\n\nThe organism part is free text.\n"})
        fs = t.scan()
        self.assertEqual(self.kinds(fs), ["REVIEW", "REVIEW"])

    def test_exemption_is_passage_not_file(self):
        block1 = "anatomicalStructure and organism part.\n"
        block2 = "collectedBy and collected by.\n"
        t = self.tree({"r/a.md": block1 + "\n" + block2})
        fs = t.scan()
        self.assertEqual(len(fs), 2)
        fs = t.scan(allow={("r/a.md", sha(block1.rstrip()))})
        self.assertEqual(len(fs), 1)
        self.assertEqual(fs[0].line, 3)
        # same text, other file: not exempt
        t2 = self.tree({"r/b.md": block1})
        self.assertEqual(len(t2.scan(allow={("r/a.md", sha(block1.rstrip()))})), 1)

    def test_iteration2_lexical_leaks_fail(self):
        t = self.tree({"references/rubric.md": "Table\n\n" + LEX_TABLE_ROW})
        fs = t.scan()
        self.assertEqual(self.kinds(fs), ["FAIL"])
        self.assertEqual(fs[0].line, 3)

    def test_iteration2_semantic_cases(self):
        # An answer given without naming the pair ("a sample's own project is not necessarily
        # the sequencing project") has no lexical pair. The gate cannot recognise it as such;
        # it is flagged only by accident here (generic names + `alias` + `relatedMatch`, rule b).
        # The real protection is the semantic review of the skill text. Documented limit.
        # A passage with no target name at all is not flagged:
        t0 = self.tree({"x.md": "A sample's own project is not necessarily the sequencing project.\n"})
        self.assertEqual(t0.scan(), [])
        t = self.tree({"references/rubric.md": SEM_PROJECT})
        fs = t.scan()
        self.assertTrue(fs)  # FAIL or REVIEW, never silent

    def test_clean_tree_passes(self):
        t = self.tree({"SKILL.md": "# Skill\n\nBuild the mapping.\n\n- one\n- two\n", "scripts/x.py": "print(1)\n"})
        self.assertEqual(t.scan(), [])

    def test_binary_and_xlsx_skipped(self):
        t = self.tree({"a.xlsx": "anatomicalStructure organism part\n"})
        with open(os.path.join(t.dir, "b.bin"), "wb") as f:
            f.write(b"\x00\x01anatomicalStructure organism part")
        self.assertEqual(t.scan(), [])

    def test_cli_exit_codes(self):
        inv = self.tree({"inv/source_properties.tsv": "id\tlabel\nbs:anatomicalStructure\tanatomicalStructure\n",
                         "inv/target_fields.tsv": "id\tlabel\nE:o\torganism part\n",
                         "allow.tsv": "path\tsha256\treason\n"})
        bad = self.tree({"a.md": "anatomicalStructure to organism part\n"})
        good = self.tree({"a.md": "nothing here\n"})
        rev = self.tree({"a.md": "only anatomicalStructure here\n"})
        script = os.path.join(HERE, "leak_check.py")

        def run(skill, *extra, inv_dir=None):
            return subprocess.run([sys.executable, "-I", script, skill, "--inventory",
                                   inv_dir or os.path.join(inv.dir, "inv"), "--allow",
                                   os.path.join(inv.dir, "allow.tsv"), *extra],
                                  capture_output=True, text=True)
        r = run(bad.dir)
        self.assertEqual(r.returncode, 1)
        self.assertIn("FAIL", r.stdout)
        self.assertIn("a.md:1", r.stdout)
        self.assertEqual(run(good.dir).returncode, 0)
        r = run(rev.dir)
        self.assertEqual((r.returncode, r.stdout.strip()), (0, ""))
        r = run(rev.dir, "--review")
        self.assertEqual(r.returncode, 0)
        self.assertIn("REVIEW", r.stdout)
        self.assertEqual(run(os.path.join(good.dir, "nope")).returncode, 2)
        self.assertEqual(run(good.dir, inv_dir=os.path.join(good.dir, "nope")).returncode, 2)
        # one file is scanned directly (the brief in reproduce.sh check 14), with the file name as its path
        r = run(os.path.join(bad.dir, "a.md"))
        self.assertEqual(r.returncode, 1)
        self.assertIn("a.md:1", r.stdout)
        self.assertEqual(run(os.path.join(good.dir, "a.md")).returncode, 0)
        # nothing to scan is an error, not a pass (a failed copy must not look clean)
        empty = self.tree({})
        self.assertEqual(run(empty.dir).returncode, 2)


if __name__ == "__main__":
    unittest.main()
