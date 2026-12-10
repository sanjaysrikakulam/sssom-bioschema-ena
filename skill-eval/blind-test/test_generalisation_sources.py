"""The pinned generalisation-test checklists extract to a field inventory with one row per FIELD in the XML.

Run: python3 -I -m unittest discover -s skill-eval/blind-test -p 'test_*.py'   (from the repository root)
The XML files are untrusted data: they are only parsed, never executed.
"""
import os
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
EXTRACT = os.path.join(ROOT, ".claude", "skills", "sssom-crosswalk-mapping", "scripts", "extract_ena_checklist.py")
CHECKLISTS = {"ERC000011": 30, "ERC000056": 273}   # field counts seen on 2026-12-10 (GENERALISATION.md)


def fields_in_xml(path):
    """Count <FIELD> elements by text, independently of the extractor's XML parsing."""
    return len(re.findall(r"<FIELD>", open(path, encoding="utf-8").read()))


class TestGeneralisationSources(unittest.TestCase):
    def test_inventory_has_one_row_per_xml_field(self):
        for acc, expected in CHECKLISTS.items():
            with self.subTest(acc=acc):
                xml = os.path.join(ROOT, "sources", f"ENA_{acc}.xml")
                self.assertEqual(fields_in_xml(xml), expected)
                with tempfile.TemporaryDirectory() as d:
                    out = os.path.join(d, "target_fields.tsv")
                    subprocess.run([sys.executable, "-I", EXTRACT, "--xml", xml, "--prefix", acc, "--out", out],
                                   check=True, capture_output=True)
                    lines = open(out, encoding="utf-8").read().splitlines()
                rows = lines[1:]
                self.assertEqual(len(rows), expected)
                self.assertTrue(all(r.startswith(f"{acc}:") for r in rows))
                self.assertEqual(len({r.split("\t")[0] for r in rows}), expected)   # ids unique


if __name__ == "__main__":
    unittest.main()
