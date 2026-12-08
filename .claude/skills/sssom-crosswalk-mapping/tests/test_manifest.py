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

    def test_add_creates_manifest_with_hash_and_todo_licence(self):
        d = self._setup()
        p = os.path.join(d, "manifest.tsv")
        self.assertEqual(manifest.main(["add", p, "a.txt", "--url", "http://x/a", "--retrieved", "2026-12-08"]), 0)
        rows = manifest.read_manifest(p)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["sha256"], manifest.sha256_file(os.path.join(d, "a.txt")))
        self.assertEqual((rows[0]["url"], rows[0]["retrieved"]), ("http://x/a", "2026-12-08"))
        self.assertTrue(rows[0]["licence"].startswith("TODO"))
        self.assertEqual(manifest.check_manifest(p, d), [])

    def test_add_same_file_again_replaces_row(self):
        d = self._setup()
        p = os.path.join(d, "manifest.tsv")
        manifest.main(["add", p, "a.txt", "--url", "http://x/a", "--retrieved", "2026-12-08"])
        manifest.main(["add", p, "a.txt", "--url", "http://x/a", "--retrieved", "2026-12-09", "--licence", "CC0"])
        rows = manifest.read_manifest(p)
        self.assertEqual([(r["retrieved"], r["licence"]) for r in rows], [("2026-12-09", "CC0")])

    def test_add_missing_file_fails(self):
        d = self._setup()
        p = os.path.join(d, "manifest.tsv")
        self.assertEqual(manifest.main(["add", p, "nope.txt", "--url", "u", "--retrieved", "2026-12-08"]), 2)
        self.assertFalse(os.path.exists(p))

    def test_add_keeps_extra_columns_and_existing_licence(self):
        d = self._setup()
        p = os.path.join(d, "manifest.tsv")
        with open(p, "w", encoding="utf-8-sig") as fh:   # BOM, as some editors write it
            fh.write("file\turl\tretrieved\tsha256\tlicence\tnote\towner\n")
            fh.write(f"a.txt\thttp://x\t2026-12-01\t{'0' * 64}\tCC0\tkept\tme\n")
        self.assertEqual(manifest.main(["add", p, "a.txt", "--url", "http://x", "--retrieved", "2026-12-08"]), 0)
        rows = manifest.read_manifest(p)
        self.assertEqual(len(rows), 1)
        r = rows[0]
        self.assertEqual((r["licence"], r["note"], r["owner"], r["retrieved"]), ("CC0", "kept", "me", "2026-12-08"))
        self.assertEqual(manifest.check_manifest(p, d), [])

    def test_add_rejects_manifest_without_standard_columns(self):
        d = self._setup()
        p = os.path.join(d, "manifest.tsv")
        with open(p, "w", encoding="utf-8") as fh:
            fh.write("name\thash\nx\ty\n")
        self.assertEqual(manifest.main(["add", p, "a.txt", "--url", "u", "--retrieved", "2026-12-08"]), 2)
        with open(p, encoding="utf-8") as fh:
            self.assertEqual(fh.read(), "name\thash\nx\ty\n")

    def test_add_normalises_path_and_rejects_unsafe_ones(self):
        d = self._setup()
        p = os.path.join(d, "manifest.tsv")
        manifest.main(["add", p, "a.txt", "--url", "u", "--retrieved", "2026-12-08"])
        manifest.main(["add", p, "./a.txt", "--url", "u2", "--retrieved", "2026-12-08"])
        self.assertEqual([(r["file"], r["url"]) for r in manifest.read_manifest(p)], [("a.txt", "u2")])
        for bad in ("../a.txt", os.path.join(d, "a.txt"), "manifest.tsv"):
            self.assertEqual(manifest.main(["add", p, bad, "--url", "u", "--retrieved", "2026-12-08"]), 2, bad)

    def test_add_rejects_impossible_date(self):
        d = self._setup()
        p = os.path.join(d, "manifest.tsv")
        self.assertEqual(manifest.main(["add", p, "a.txt", "--url", "u", "--retrieved", "2026-02-31"]), 2)
