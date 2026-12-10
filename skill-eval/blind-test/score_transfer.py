#!/usr/bin/env python3
"""Transfer agreement of blind runs, from the judge's TSV files (see fixtures/README.md).

CLI: score_transfer.py --expected fixtures/<target>/expected.tsv JUDGE.tsv [JUDGE.tsv ...]
Prints one TSV line per judge file. A judge file must have exactly one line per (record_id, field) of expected.tsv;
path_agrees/output_agrees are y, n or unscorable. Malformed input: exit 2.

Counts: value lines (expected a value) and none lines (expected NONE); agree_value = path and output agree;
agree_none = nothing written; false_writes = a value written where NONE was expected; missed = NONE where a value was
expected; wrong_value_or_path = a value written but path or output wrong; unscorable = the judge could not apply the
row text; mapped_value_lines / agree_mapped = value lines for which the run has a row (rows_used is not '-').
agree_value_lenient = agree_value plus value lines of the fields named with --lenient-separator (free-text fields whose
target gives no format, so the separator is our convention) where the path agrees and the output has the same items in
the same order, joined by any of ':' ',' ';' '|' or spaces.
"""
import argparse, os, re, sys

EXP_COLS = ["record_id", "field", "source_path", "expected", "pattern"]
JUDGE_COLS = ["record_id", "field", "rows_used", "source_path", "output", "path_agrees", "output_agrees", "reason"]
VALS = ("y", "n", "unscorable")
OUT = ["lines", "value_lines", "agree_value", "none_lines", "agree_none", "false_writes", "missed",
       "wrong_value_or_path", "unscorable", "mapped_value_lines", "agree_mapped", "agree_value_lenient"]


def _rows(path, cols):
    lines = [l for l in open(path, encoding="utf-8").read().split("\n") if l and not l.startswith("#")]
    if not lines or lines[0].split("\t") != cols:
        raise ValueError(f"{path}: header must be {' '.join(cols)}")
    out = {}
    for n, l in enumerate(lines[1:], 2):
        c = l.split("\t")
        if len(c) != len(cols):
            raise ValueError(f"{path} line {n}: {len(c)} columns, expected {len(cols)}")
        key = (c[0], c[1])
        if key in out:
            raise ValueError(f"{path} line {n}: duplicate {key}")
        out[key] = dict(zip(cols, c))
    return out


def read_expected(path):
    return _rows(path, EXP_COLS)


def read_judge(path):
    rows = _rows(path, JUDGE_COLS)
    for k, r in rows.items():
        if r["path_agrees"] not in VALS or r["output_agrees"] not in VALS:
            raise ValueError(f"{path}: {k}: path_agrees/output_agrees must be one of {VALS}")
    return rows


def _items(v):
    return [t for t in re.split(r"[\s:,;|]+", v) if t]


def score(expected, judged, lenient_fields=()):
    missing = sorted(set(expected) - set(judged))
    extra = sorted(set(judged) - set(expected))
    if missing or extra:
        raise ValueError(f"judge lines missing {missing[:5]} extra {extra[:5]}")
    s = dict.fromkeys(OUT, 0)
    for k, e in expected.items():
        j = judged[k]
        s["lines"] += 1
        uns = "unscorable" in (j["path_agrees"], j["output_agrees"])
        agree = j["path_agrees"] == "y" and j["output_agrees"] == "y"
        wrote = j["output"] != "NONE"
        if uns:
            s["unscorable"] += 1
        if e["expected"] == "NONE":
            s["none_lines"] += 1
            if wrote and not uns:
                s["false_writes"] += 1
            elif not wrote:
                s["agree_none"] += 1
            continue
        s["value_lines"] += 1
        mapped = j["rows_used"] not in ("-", "")
        s["mapped_value_lines"] += mapped
        if agree:
            s["agree_value"] += 1
            s["agree_mapped"] += mapped
            s["agree_value_lenient"] += 1
            continue
        if (k[1] in lenient_fields and j["path_agrees"] == "y" and wrote
                and _items(j["output"]) == _items(e["expected"])):
            s["agree_value_lenient"] += 1
        if not uns:
            if wrote:
                s["wrong_value_or_path"] += 1
            else:
                s["missed"] += 1
    return s


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--expected", required=True)
    ap.add_argument("--lenient-separator", default="", metavar="FIELD[,FIELD]",
                    help="fields whose separator is not scored (agree_value_lenient)")
    ap.add_argument("judge", nargs="+")
    a = ap.parse_args(argv)
    try:
        exp = read_expected(a.expected)
        res = [(os.path.basename(j), score(exp, read_judge(j), {f for f in a.lenient_separator.split(",") if f})) for j in a.judge]
    except (ValueError, OSError) as e:
        print(f"score_transfer: {e}", file=sys.stderr)
        return 2
    print("\t".join(["judge"] + OUT))
    for name, s in res:
        print("\t".join([name] + [str(s[k]) for k in OUT]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
