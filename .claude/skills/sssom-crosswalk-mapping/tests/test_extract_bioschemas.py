import os, unittest
from tests._util import FIXTURES, SOURCES
import extract_bioschemas_type as ex

MINI_PREFIXES = {"d": "http://draft.example.org/ns/", "schema": "http://schema.org/"}
REAL_PREFIXES = {
    "bioschemastypesdrafts": "https://discovery.biothings.io/ns/bioschemastypesdrafts/",
    "bioschemastypesdraftshttp": "http://discovery.biothings.io/ns/bioschemastypesdrafts/",
    "schema": "http://schema.org/",
}


def _read(p):
    with open(p, encoding="utf-8") as fh:
        return fh.read()


class MiniFixtureTest(unittest.TestCase):
    def setUp(self):
        roster = ex.parse_roster(_read(os.path.join(FIXTURES, "mini_type.html")))
        decls = ex.load_declarations([os.path.join(FIXTURES, "mini_type.jsonld")])
        self.inv = {r["label"]: r for r in ex.build_inventory(roster, decls, MINI_PREFIXES, own_group="Mini")}

    def test_groups_and_version_suffix_stripped(self):
        self.assertEqual(self.inv["ownProp"]["category"], "Mini")
        self.assertEqual(self.inv["linkedButDraft"]["category"], "Parent")
        self.assertEqual(self.inv["pendingProp"]["category"], "Chem")

    def test_unlinked_draft_property(self):
        r = self.inv["ownProp"]
        self.assertEqual(r["id"], "d:ownProp")
        self.assertEqual(r["html_iri"], "")
        self.assertEqual(r["inherited"], "false")
        self.assertEqual(r["ranges_html"], "Text|Foo")
        self.assertEqual(r["range_conflict"], "true")  # Foo not in JSON-LD

    def test_linked_but_declared_in_draft_keeps_both(self):
        r = self.inv["linkedButDraft"]
        self.assertEqual(r["id"], "d:linkedButDraft")
        self.assertEqual(r["declared_iri"], "http://draft.example.org/ns/linkedButDraft")
        self.assertEqual(r["html_iri"], "https://schema.org/linkedButDraft")
        self.assertEqual(r["inherited"], "true")
        self.assertEqual(r["range_conflict"], "false")

    def test_two_range_cells_and_description(self):
        r = self.inv["twoRangeCells"]
        self.assertEqual(r["ranges_html"], "Boolean|Enumeration")
        self.assertEqual(r["description"], "Odd row with two range cells.")

    def test_pending_schema_org_falls_back_to_schema_prefix(self):
        r = self.inv["pendingProp"]
        self.assertEqual(r["id"], "schema:pendingProp")
        self.assertEqual(r["declared_iri"], "")
        self.assertEqual(r["markup_iri"], "http://schema.org/pendingProp")

    def test_row_before_group_header_raises(self):
        bad = ("<table><tr><th>Property</th><th>Expected Type</th><th>Description</th></tr>"
               "<tr><th>orphan</th><td>Text</td><td>d</td></tr></table>")
        with self.assertRaises(ValueError):
            ex.parse_roster(bad)

    def test_no_property_table_raises(self):
        with self.assertRaises(ValueError):
            ex.parse_roster("<table><tr><th>Group</th></tr></table>")

    def test_unresolvable_identifier_raises(self):
        roster = [{"name": "x", "group": "G", "html_iri": "", "ranges_html": "", "description": ""}]
        with self.assertRaises(ValueError):
            ex.build_inventory(roster, {}, MINI_PREFIXES, own_group="G")


class RealSourceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        roster = ex.parse_roster(_read(os.path.join(SOURCES, "bioschemas_BioSample_type_v0.2-DRAFT.html")))
        decls = ex.load_declarations([
            os.path.join(SOURCES, "bioschemas_BioSample_type_v0.2-DRAFT.jsonld"),
            os.path.join(SOURCES, "bioschemas_Sample_type_v0.3-DRAFT.jsonld")])
        cls.rows = ex.build_inventory(roster, decls, REAL_PREFIXES, own_group="BioSample")
        cls.inv = {r["label"]: r for r in cls.rows}

    def test_counts_per_group(self):
        counts = {}
        for r in self.rows:
            counts[r["category"]] = counts.get(r["category"], 0) + 1
        self.assertEqual(counts, {"BioSample": 7, "BioChemEntity": 5, "Sample": 37, "Thing": 11})

    def test_scientific_name(self):
        r = self.inv["scientificName"]
        self.assertEqual(r["id"], "bioschemastypesdrafts:scientificName")
        self.assertEqual(r["declared_iri"], "https://discovery.biothings.io/ns/bioschemastypesdrafts/scientificName")
        self.assertEqual(r["range_conflict"], "true")
        self.assertEqual(r["inherited"], "false")

    def test_date_collected(self):
        r = self.inv["dateCollected"]
        self.assertEqual(r["id"], "bioschemastypesdraftshttp:dateCollected")
        self.assertEqual(r["declared_iri"], "http://discovery.biothings.io/ns/bioschemastypesdrafts/dateCollected")
        self.assertEqual(r["markup_iri"], "http://schema.org/dateCollected")
        self.assertEqual(r["inherited"], "true")

    def test_additional_property(self):
        r = self.inv["additionalProperty"]
        self.assertEqual(r["declared_iri"], "http://discovery.biothings.io/ns/bioschemastypesdrafts/additionalProperty")
        self.assertEqual(r["html_iri"], "https://schema.org/additionalProperty")

    def test_biochem_and_thing_use_schema(self):
        self.assertEqual(self.inv["associatedDisease"]["id"], "schema:associatedDisease")
        self.assertEqual(self.inv["url"]["id"], "schema:url")

    def test_only_own_group_not_inherited(self):
        own = sorted(r["label"] for r in self.rows if r["inherited"] == "false")
        self.assertEqual(own, sorted(["scientificName", "anatomicalSystem", "anatomicalStructure", "sex",
                                      "developmentalStage", "associatedPhenotype", "cellType"]))

    def test_ids_unique_and_prefixed(self):
        ids = [r["id"] for r in self.rows]
        self.assertEqual(len(ids), len(set(ids)))
        for i in ids:
            self.assertIn(i.split(":", 1)[0], REAL_PREFIXES)


if __name__ == "__main__":
    unittest.main()
