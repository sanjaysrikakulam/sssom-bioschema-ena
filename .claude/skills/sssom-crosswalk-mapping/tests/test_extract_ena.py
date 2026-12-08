import os, unittest
from tests._util import SOURCES
import extract_ena_checklist as ena


class EnaChecklistTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = ena.parse_checklist(os.path.join(SOURCES, "ENA_ERC000053.xml"), "ERC000053")
        cls.by_id = {r["id"]: r for r in cls.rows}

    def test_42_fields_unique(self):
        self.assertEqual(len(self.rows), 42)
        self.assertEqual(len(self.by_id), 42)

    def test_requirement_counts(self):
        c = {}
        for r in self.rows:
            c[r["requirement"]] = c.get(r["requirement"], 0) + 1
        self.assertEqual(c, {"mandatory": 10, "recommended": 3, "optional": 29})

    def test_country_field(self):
        r = self.by_id["ERC000053:geographic_location_country_andor_sea"]
        self.assertEqual(r["label"], "geographic location (country and/or sea)")
        self.assertEqual(r["n_values"], "294")
        self.assertEqual(r["category"], "Organism characteristics")
        self.assertEqual(r["inherited"], "false")

    def test_lifestage_values(self):
        self.assertEqual(self.by_id["ERC000053:lifestage"]["n_values"], "23")

    def test_depth_units(self):
        self.assertEqual(self.by_id["ERC000053:depth"]["units"], "mm|m")

    def test_regex_kept(self):
        self.assertTrue(self.by_id["ERC000053:collection_date"]["regex"].startswith("(^[12][0-9]{3}"))
