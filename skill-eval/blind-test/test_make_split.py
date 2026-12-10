#!/usr/bin/env python3
"""Tests for make_split.py. Run: python3 -I skill-eval/blind-test/test_make_split.py"""
import hashlib, os, shutil, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_split as ms  # noqa: E402

ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
REAL = os.path.join(ROOT, "mapping", "versions", "1.4.3", "bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv")
COLS = ["subject_id", "subject_label", "object_id", "object_label", "disposition"]


def pairs_19_12_4():
    return ([("p%02d" % i, "f%02d" % i, "conditional") for i in range(19)]
            + [("c%02d" % i, "g%02d" % i, "carrier") for i in range(12)]
            + [("e%02d" % i, "h%02d" % i, "event") for i in range(4)])


class T(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.d, True)

    def sssom(self, rows):
        p = os.path.join(self.d, "ref.sssom.tsv")
        with open(p, "w", encoding="utf-8") as f:
            f.write("#curie_map:\n#  x: http://x/\n")
            f.write("\t".join(COLS) + "\n")
            for r in rows:
                f.write("\t".join(r) + "\n")
        return p

    def test_every_pair_once(self):
        out = ms.make_split(pairs_19_12_4(), 1, 21)
        self.assertEqual(len(out), 35)
        self.assertEqual(len({(p, f) for p, f, k, h in out}), 35)
        self.assertEqual(sum(h == "train" for *_, h in out), 21)
        self.assertEqual(out, sorted(out, key=lambda x: (x[2], x[0], x[1])))

    def test_deterministic_for_seed(self):
        a = ms.make_split(pairs_19_12_4(), 5, 21)
        self.assertEqual(a, ms.make_split(list(reversed(pairs_19_12_4())), 5, 21))
        self.assertNotEqual(a, ms.make_split(pairs_19_12_4(), 6, 21))

    def test_largest_remainder_quota(self):
        out = ms.make_split(pairs_19_12_4(), 3, 21)
        n = {k: sum(1 for *_, kk, h in out if kk == k and h == "train") for k in ("conditional", "carrier", "event")}
        self.assertEqual(n, {"conditional": 12, "carrier": 7, "event": 2})
        # tie: 3 kinds of 2 pairs, n_train 3 -> all remainders equal; larger kind first, then name
        t = [("a%d" % i, "x", "b") for i in range(2)] + [("c%d" % i, "x", "a") for i in range(2)] \
            + [("d", "x", "c")]
        out = ms.make_split(t, 1, 2)  # quotas 0.8/0.8/0.4 -> a 1, b 1, c 0 (tie a/b by name)
        n = {k: sum(1 for *_, kk, h in out if kk == k and h == "train") for k in "abc"}
        self.assertEqual(n, {"a": 1, "b": 1, "c": 0})

    def test_kind_of(self):
        self.assertEqual(ms.kind_of("sameAs", "original x", "conditional"), "carrier")
        self.assertEqual(ms.kind_of("foo", "original x", "conditional"), "event")
        self.assertEqual(ms.kind_of("foo", "y", "lookup"), "conditional")
        self.assertEqual(ms.kind_of("foo", "y", "direct"), "direct")

    def test_canonical_keys(self):
        p = self.sssom([
            ["schema:latitude", "latitude", "ERC000053:original_geographic_location_latitude",
             "original geographic location (latitude)", "direct"],
            ["schema:foo", "foo", "sssom:NoTermFound", "", "direct"],
        ])
        pairs, _ = ms.positive_pairs(p)
        self.assertEqual(len(pairs), 1)
        import compare_blind as cb
        tidx, _k = cb.target_index()
        want = tidx[cb.norm("original geographic location (latitude)")]
        self.assertEqual(pairs[0][:2], ("latitude", want))
        self.assertEqual(pairs[0][2], "event")

    def test_header_records_hash_seed_counts(self):
        out = os.path.join(self.d, "split.tsv")
        ms.write_split(REAL, 20261209, 21, out)
        lines = open(out, encoding="utf-8").read().split("\n")
        sha = hashlib.sha256(open(REAL, "rb").read()).hexdigest()
        self.assertEqual(lines[0], "# reference: mapping/versions/1.4.3/"
                         "bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv sha256 " + sha)
        self.assertEqual(lines[1], "# seed: 20261209")
        self.assertEqual(lines[2], "# train: 21 heldout: 14")
        self.assertEqual(lines[3], "# kinds: conditional 12/7 carrier 7/5 event 2/2")
        self.assertEqual(lines[4], "property\tfield\tkind\thalf")
        self.assertEqual(len(lines) - 1 - 5, 35)
        self.assertNotIn("/home/", "\n".join(lines))
        ref = {(p, f) for p, f, k in ms.positive_pairs(REAL)[0]}
        self.assertEqual(set(ms.read_split(out, ref)), ref)

    def test_read_split_rejects_duplicate_bad_half_and_mismatch(self):
        def w(body):
            p = os.path.join(self.d, "s.tsv")
            open(p, "w").write("# seed: 1\nproperty\tfield\tkind\thalf\n" + body)
            return p
        ok = "a\tb\tevent\ttrain\nc\td\tevent\theldout\n"
        self.assertEqual(ms.read_split(w(ok)), {("a", "b"): "train", ("c", "d"): "heldout"})
        for bad in (ok + "a\tb\tevent\theldout\n", "a\tb\tevent\tdev\n", "a\tb\ttrain\n"):
            with self.assertRaises(ValueError):
                ms.read_split(w(bad))
        with self.assertRaises(ValueError):
            ms.read_split(w(ok), {("a", "b")})

    def test_cli_bad_input_exits_2(self):
        s = os.path.join(HERE, "make_split.py")
        def run(*a):
            return subprocess.run([sys.executable, "-I", s, *a], capture_output=True, text=True)
        r = run(os.path.join(self.d, "nope.tsv"), "--seed", "1", "--train", "2", "--out", os.path.join(self.d, "o"))
        self.assertEqual(r.returncode, 2)
        self.assertTrue(r.stderr.strip())
        r = run(REAL, "--seed", "1", "--train", "99", "--out", os.path.join(self.d, "o"))
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()
