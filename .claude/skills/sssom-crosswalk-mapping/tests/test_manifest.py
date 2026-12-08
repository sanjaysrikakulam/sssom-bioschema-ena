import os, tempfile, unittest
from tests._util import SCRIPTS  # noqa: F401  (sets sys.path)
import manifest


class ManifestTest(unittest.TestCase):
    def _setup(self, content=b"hello\n"):
        d = tempfile.mkdtemp()
        with open(os.path.join(d, "a.txt"), "wb") as fh:
            fh.write(content)
        return d

    def _write_manifest(self, d, sha):
        p = os.path.join(d, "manifest.tsv")
        with open(p, "w") as fh:
            fh.write("file\turl\tretrieved\tsha256\tlicence\tnote\n")
            fh.write(f"a.txt\thttp://x\t2026-12-08\t{sha}\tCC0\t\n")
        return p

    def test_check_manifest_ok(self):
        d = self._setup()
        p = self._write_manifest(d, manifest.sha256_file(os.path.join(d, "a.txt")))
        self.assertEqual(manifest.check_manifest(p, d), [])

    def test_check_manifest_detects_hash_mismatch(self):
        d = self._setup()
        p = self._write_manifest(d, "0" * 64)
        errs = manifest.check_manifest(p, d)
        self.assertEqual(len(errs), 1)
        self.assertIn("a.txt", errs[0])

    def test_check_manifest_missing_file(self):
        d = self._setup()
        p = self._write_manifest(d, "0" * 64)
        os.remove(os.path.join(d, "a.txt"))
        errs = manifest.check_manifest(p, d)
        self.assertEqual(len(errs), 1)
        self.assertIn("missing", errs[0])

    def test_sha256_known_value(self):
        d = self._setup(b"abc")
        self.assertEqual(manifest.sha256_file(os.path.join(d, "a.txt")),
                         "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
