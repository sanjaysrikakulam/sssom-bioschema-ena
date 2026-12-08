import os, unittest
from tests._util import SOURCES
import xsd_paths


class XsdPathsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.paths = xsd_paths.xsd_paths(os.path.join(SOURCES, "ena_SRA.sample.xsd"),
                                        os.path.join(SOURCES, "ena_SRA.common.xsd"), root="SAMPLE")

    def test_taxon_id_required(self):
        self.assertTrue(self.paths["SAMPLE/SAMPLE_NAME/TAXON_ID"]["required"])

    def test_optional_elements(self):
        for p in ["SAMPLE/SAMPLE_NAME/SCIENTIFIC_NAME", "SAMPLE/SAMPLE_NAME/COMMON_NAME",
                  "SAMPLE/TITLE", "SAMPLE/DESCRIPTION"]:
            self.assertIn(p, self.paths)
            self.assertFalse(self.paths[p]["required"], p)

    def test_alias_attribute_inherited_from_object_type(self):
        self.assertIn("SAMPLE/@alias", self.paths)
        self.assertFalse(self.paths["SAMPLE/@alias"]["required"])

    def test_attribute_tag_path(self):
        self.assertIn("SAMPLE/SAMPLE_ATTRIBUTES/SAMPLE_ATTRIBUTE/TAG", self.paths)

    def test_unknown_root_raises(self):
        with self.assertRaises(KeyError):
            xsd_paths.xsd_paths(os.path.join(SOURCES, "ena_SRA.sample.xsd"),
                                os.path.join(SOURCES, "ena_SRA.common.xsd"), root="NOPE")
