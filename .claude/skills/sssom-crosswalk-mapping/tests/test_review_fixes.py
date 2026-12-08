"""Regression tests for the independent-review findings (snapshot, xsd_paths, builder, validator, checklist, extractor)."""
import contextlib, copy, io, os, shutil, stat, tempfile, unittest

import yaml

from tests._util import PROJECT, SK
import build_sssom, extract_bioschemas_type as E, fill_checklist as F, snapshot, sssom_io, validate_sssom as V, xsd_paths

SNAP = os.path.join(PROJECT, "mapping", "versions", "1.1.0")
SCHEMA = sssom_io.load_schema(os.path.join(SK, "assets", "sssom_schema_v1.0.0.yaml"))
XS = 'xmlns:xs="http://www.w3.org/2001/XMLSchema"'


class _TmpDir(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp)

    def write(self, name, text):
        p = os.path.join(self.tmp, name)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(text)
        return p


# ---------------------------------------------------------------- 1 snapshot
class SnapshotTest(_TmpDir):
    def _config(self, name, curation_dir):
        cfg = {"sssom_schema": os.path.join(SNAP, "sssom_schema_v1.0.0.yaml"),
               "subject_inventory": os.path.join(SNAP, "inventory", "source_properties.tsv"),
               "object_inventory": os.path.join(SNAP, "inventory", "ena_sample_core_fields.tsv"),
               "curation": os.path.join(curation_dir, "curation.tsv"),
               "out": os.path.join(SNAP, "bioschemas-biosample-0.2-draft_to_ena-sample-core.sssom.tsv"),
               "metadata": {}}
        return self.write(name, yaml.safe_dump(cfg))

    def test_basename_clash_with_different_content_fails_and_cleans_up(self):
        self.write("a/curation.tsv", "one\n")
        self.write("b/curation.tsv", "two\n")
        c1 = self._config("c1.yaml", os.path.join(self.tmp, "a"))
        c2 = self._config("c2.yaml", os.path.join(self.tmp, "b"))
        dest = os.path.join(self.tmp, "snap")
        with self.assertRaises(SystemExit) as cm:
            snapshot.snapshot(dest, [c1, c2], [])
        self.assertIn("curation.tsv", str(cm.exception))
        self.assertFalse(os.path.exists(dest))

    def test_same_basename_identical_content_is_fine(self):
        self.write("a/curation.tsv", "same\n")
        self.write("b/curation.tsv", "same\n")
        c1 = self._config("c1.yaml", os.path.join(self.tmp, "a"))
        c2 = self._config("c2.yaml", os.path.join(self.tmp, "b"))
        dest = os.path.join(self.tmp, "snap")
        snapshot.snapshot(dest, [c1, c2], [])
        self.assertTrue(os.path.exists(os.path.join(dest, "curation.tsv")))

    def test_extra_clashing_with_config_file_fails(self):
        self.write("a/curation.tsv", "one\n")
        extra = self.write("x/curation.tsv", "other\n")
        c1 = self._config("c1.yaml", os.path.join(self.tmp, "a"))
        dest = os.path.join(self.tmp, "snap")
        with self.assertRaises(SystemExit):
            snapshot.snapshot(dest, [c1], [extra])
        self.assertFalse(os.path.exists(dest))


# ---------------------------------------------------------------- 2 xsd_paths
class XsdFixesTest(_TmpDir):
    def paths(self, body, root="R"):
        main = self.write("m.xsd", f'<xs:schema {XS}>{body}</xs:schema>')
        imp = self.write("i.xsd", f'<xs:schema {XS}/>')
        return xsd_paths.xsd_paths(main, imp, root)

    def test_choice_children_optional(self):
        p = self.paths('<xs:element name="R"><xs:complexType><xs:choice>'
                       '<xs:element name="A"/><xs:element name="B"/></xs:choice></xs:complexType></xs:element>')
        self.assertFalse(p["R/A"]["required"])
        self.assertFalse(p["R/B"]["required"])

    def test_element_ref_resolves_global_type(self):
        p = self.paths('<xs:element name="C"><xs:complexType><xs:sequence><xs:element name="D"/>'
                       '</xs:sequence></xs:complexType></xs:element>'
                       '<xs:element name="R"><xs:complexType><xs:sequence>'
                       '<xs:element ref="C" minOccurs="0"/></xs:sequence></xs:complexType></xs:element>')
        self.assertIn("R/C/D", p)
        self.assertFalse(p["R/C"]["required"])
        self.assertFalse(p["R/C/D"]["required"])

    def test_group_ref_expanded(self):
        p = self.paths('<xs:group name="G"><xs:sequence><xs:element name="E"/></xs:sequence></xs:group>'
                       '<xs:element name="R"><xs:complexType><xs:sequence><xs:group ref="G"/>'
                       '</xs:sequence></xs:complexType></xs:element>')
        self.assertTrue(p["R/E"]["required"])

    def test_recursive_type_terminates(self):
        p = self.paths('<xs:complexType name="T"><xs:sequence><xs:element name="N" type="T" minOccurs="0"/>'
                       '</xs:sequence></xs:complexType><xs:element name="R" type="T"/>')
        self.assertIn("R/N", p)


# ---------------------------------------------------------------- 3, 4 build_sssom
class BuildTest(_TmpDir):
    def setUp(self):
        super().setUp()
        self.dir = os.path.join(self.tmp, "rb")
        shutil.copytree(SNAP, self.dir)
        self.cfg = os.path.join(self.dir, "set_config.core.yaml")
        self.cur = os.path.join(self.dir, "curation.core.tsv")

    def _set_first_base(self, value):
        with open(self.cur, encoding="utf-8") as fh:
            lines = fh.read().split("\n")
        cells = lines[1].split("\t")
        cells[3] = value
        lines[1] = "\t".join(cells)
        with open(self.cur, "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines))

    def test_bad_base_confidence_is_build_error(self):
        for bad in ("0,8", "", "abc", "0.3", "1.5", "NaN"):
            self._set_first_base(bad)
            with self.assertRaises(build_sssom.BuildError, msg=bad) as cm, contextlib.redirect_stderr(io.StringIO()):
                build_sssom.build(self.cfg)
            self.assertIn("line 2: base_confidence", str(cm.exception), bad)

    def test_output_mode_follows_umask(self):
        old = os.umask(0o022)
        try:
            with contextlib.redirect_stderr(io.StringIO()):
                out = build_sssom.build(self.cfg)
        finally:
            os.umask(old)
        self.assertEqual(stat.S_IMODE(os.stat(out).st_mode), 0o644)


# ---------------------------------------------------------------- 5 validate_sssom
class ValidateFixesTest(unittest.TestCase):
    META = {"curie_map": {"ex": "http://example.org/", "xsd": "http://www.w3.org/2001/XMLSchema#"}, "mapping_set_id": "http://example.org/set",
            "license": "https://creativecommons.org/licenses/by/4.0/"}
    COLS = ["subject_id", "predicate_id", "object_id", "mapping_justification", "confidence"]
    ROW = {"subject_id": "ex:a", "predicate_id": "skos:exactMatch", "object_id": "ex:b",
           "mapping_justification": "semapv:UnspecifiedMatching", "confidence": "0.9"}

    def codes(self, meta=None, row=None, cols=None):
        doc = sssom_io.SSSOMDoc(meta if meta is not None else copy.deepcopy(self.META), cols or self.COLS,
                                [row or dict(self.ROW)], [(10, [])])
        return [i.code for i in V.validate_conformance(doc, SCHEMA) if i.level == "error"]

    def test_baseline_clean(self):
        self.assertEqual(self.codes(), [])

    def test_extension_shadowing_standard_slot(self):
        m = dict(self.META, extension_definitions=[{"slot_name": "confidence", "property": "ex:c",
                                                   "type_hint": "xsd:double"}])
        self.assertIn("extension_shadows_slot", self.codes(meta=m))

    def test_strict_double(self):
        for bad in ("0.9_5", " 0.9 ", "1e", "inf", "nan", "0x1"):
            self.assertIn("not_double", self.codes(row=dict(self.ROW, confidence=bad)), bad)
        for good in ("0.9", "1", ".5", "1E-1", "+0.25"):
            self.assertNotIn("not_double", self.codes(row=dict(self.ROW, confidence=good)), good)

    def test_extension_double_strict(self):
        m = dict(self.META, extension_definitions=[{"slot_name": "base_confidence", "property": "ex:bc",
                                                   "type_hint": "xsd:double"}])
        codes = self.codes(meta=m, row=dict(self.ROW, base_confidence="0.9_5"), cols=self.COLS + ["base_confidence"])
        self.assertIn("not_double", codes)

    def test_calendar_date(self):
        self.assertIn("bad_date", self.codes(meta=dict(self.META, mapping_date="2026-02-31")))
        self.assertNotIn("bad_date", self.codes(meta=dict(self.META, mapping_date="2026-02-28")))

    def test_unquoted_impossible_date_is_issue(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "x.sssom.tsv")
            with open(p, "w", encoding="utf-8") as fh:
                fh.write("#mapping_date: 2026-02-31\nsubject_id\tpredicate_id\tobject_id\n")
            doc = sssom_io.read_sssom(p, SCHEMA)
        self.assertIn("bad_yaml", [i.code for i in doc.problems])

    def test_list_for_single_valued_slot(self):
        m = dict(self.META, license=["https://a.example/l", "https://b.example/l"])
        self.assertIn("not_multivalued", self.codes(meta=m))
        m = dict(self.META, see_also=["https://a.example/", "https://b.example/"])
        self.assertNotIn("not_multivalued", self.codes(meta=m))

    def test_malformed_header_shapes_are_issues(self):
        for m in (dict(self.META, curie_map=["a"]), dict(self.META, extension_definitions=["foo"]),
                  dict(self.META, extension_definitions={"a": 1})):
            codes = self.codes(meta=m)
            self.assertIn("bad_header_shape", codes, m)


# ---------------------------------------------------------------- 6 fill_checklist
class ChecklistTest(_TmpDir):
    TEMPLATE = os.path.join(PROJECT, "GBH2026-mapping-checklist.xlsx")
    CELLS = os.path.join(SK, "assets", "checklist_cells.yaml")
    ANSWERS = os.path.join(SNAP, "checklist_answers.yaml")

    def _answers(self):
        with open(self.ANSWERS, encoding="utf-8") as fh:
            return yaml.safe_load(fh)

    @unittest.skipUnless(os.path.exists(os.path.join(PROJECT, "GBH2026-mapping-checklist.xlsx")), "no template")
    def test_dump_lists_empty_dropdown_cells(self):
        # every dropdown answer cell in the template is empty; --dump must still show it with its options
        import contextlib, io
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(F.main(["--template", self.TEMPLATE, "--dump"]), 0)
        line = [l for l in buf.getvalue().splitlines() if l.startswith("Pre-mapping!C11\t")]
        self.assertEqual(len(line), 1, buf.getvalue()[:300])
        self.assertEqual(line[0].split("\t")[2], "publication | on website | on github | google doc | "
                                                 "in a specific resource | not applicable")

    def test_empty_value_element_reads_as_empty_text(self):
        # <c r="A1"><v/></c> has v.text None; read_xlsx must return "" so --dump does not crash
        import zipfile
        p = os.path.join(self.tmp, "t.xlsx")
        ns = 'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"'
        rns = 'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
        with zipfile.ZipFile(p, "w") as z:
            z.writestr("xl/workbook.xml", f'<workbook {ns} {rns}><sheets><sheet name="S" sheetId="1" r:id="rId1"/></sheets></workbook>')
            z.writestr("xl/_rels/workbook.xml.rels", '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                       '<Relationship Id="rId1" Target="worksheets/sheet1.xml" Type="x"/></Relationships>')
            z.writestr("xl/worksheets/sheet1.xml", f'<worksheet {ns}><sheetData><row r="1"><c r="A1"><v/></c></row></sheetData></worksheet>')
        cells, _ = F.read_xlsx(p)
        self.assertEqual(cells["S"].get("A1"), "")
        self.assertEqual(F.main(["--template", p, "--dump"]), 0)

    def test_control_characters_rejected(self):
        with open(self.CELLS, encoding="utf-8") as fh:
            expected = yaml.safe_load(fh)
        a = self._answers()
        sheet = next(iter(a["sheets"]))
        ref = next(iter(a["sheets"][sheet]))
        a["sheets"][sheet][ref] = "bad\x01value"
        a.setdefault("notes", {}).setdefault(sheet, {})[ref] = "note\x0b"
        _, vals = F.read_xlsx(self.TEMPLATE)
        errs = F.check_answers(a, expected, vals)
        self.assertTrue(any("control character" in e and ref in e for e in errs), errs)
        self.assertEqual(sum("control character" in e for e in errs), 2, errs)

    @unittest.skipUnless(os.path.exists(os.path.join(PROJECT, "GBH2026-mapping-checklist.xlsx")), "no template")
    def test_failed_readback_leaves_no_workbook(self):
        out = os.path.join(self.tmp, "out.xlsx")
        orig = F.read_xlsx
        calls = []

        def fake(path):
            calls.append(path)
            cells, vals = orig(path)
            if len(calls) > 1:
                cells = {k: {} for k in cells}
            return cells, vals
        F.read_xlsx = fake
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                rc = F.main(["--template", self.TEMPLATE, "--answers", self.ANSWERS, "--cells", self.CELLS,
                             "--xlsx-out", out, "--md-out", os.path.join(self.tmp, "out.md")])
        finally:
            F.read_xlsx = orig
        self.assertEqual(rc, 1)
        self.assertEqual([f for f in os.listdir(self.tmp) if f.endswith(".xlsx") or ".xlsx" in f], [])


# ---------------------------------------------------------------- 7 extract_bioschemas_type
HEAD = ('<table><tr><th>Property</th><th>Expected Type</th><th>Description</th></tr>'
        '<tr><td colspan="3">Properties from <a href="x">Sample 0.3</a></td></tr>')


class ExtractFixesTest(unittest.TestCase):
    def test_nested_table_keeps_outer_row(self):
        html = HEAD + ('<tr><th><a href="https://schema.org/foo">foo</a></th><td><a href="t">Text</a></td>'
                       '<td>before <table><tr><td>inner</td></tr></table> after</td></tr>'
                       '<tr><th>bar</th><td>Text</td><td>d</td></tr></table>')
        rows = E.parse_roster(html)
        self.assertEqual([r["name"] for r in rows], ["foo", "bar"])
        self.assertIn("before", rows[0]["description"])
        self.assertIn("after", rows[0]["description"])

    def test_br_and_block_tags_separate_words(self):
        html = HEAD + ('<tr><th>foo</th><td>Text</td><td>one<br>two<p>three</p><div>four</div>'
                       '<ul><li>five</li><li>six</li></ul></td></tr></table>')
        self.assertEqual(E.parse_roster(html)[0]["description"], "one two three four five six")


if __name__ == "__main__":
    unittest.main()
