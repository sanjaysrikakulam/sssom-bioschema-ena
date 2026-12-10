"""coverage_report.py: the "No-match rows" summary line agrees in number with its counts (no project files needed)."""
import unittest

from tests import _util  # noqa: F401  (puts scripts/ on sys.path)
import coverage_report


class NoMatchLineTest(unittest.TestCase):
    def test_counts_zero_one_two(self):
        word = {0: ("properties", "fields"), 1: ("property", "field"), 2: ("properties", "fields")}
        for n_src in (0, 1, 2):
            for n_tgt in (0, 1, 2):
                with self.subTest(n_src=n_src, n_tgt=n_tgt):
                    self.assertEqual(
                        coverage_report.no_match_line(n_src, n_tgt),
                        f"No-match rows: {n_src} unmapped source {word[n_src][0]}, "
                        f"{n_tgt} target {word[n_tgt][1]} without a source.")


if __name__ == "__main__":
    unittest.main()
