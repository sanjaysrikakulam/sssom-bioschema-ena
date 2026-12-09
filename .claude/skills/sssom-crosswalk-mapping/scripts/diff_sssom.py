#!/usr/bin/env python3
"""Diff two SSSOM/TSV files row by row and column by column; write one line per difference as TSV or CSV.

Rows are matched on a key (default: subject_id, object_id; change it with --key). Row order is ignored. Each
output line is one difference, in this order:

  metadata_changed / metadata_added / metadata_removed   a key of the '#' YAML header (nested keys as a.b)
  column_removed / column_added                          a column of the mapping table
  row_removed / row_added                                a row whose key is only in OLD / only in NEW; one line
                                                         per filled field (one line with an empty field when
                                                         only the id columns are filled)
  value_changed                                          a field of a row present in both files

Output columns: change, subject_id, subject_label, predicate_id, object_id, object_label, field, old_value,
new_value. The id and label columns name the row (taken from NEW, or from OLD for a removed row); they are empty
on metadata and column lines. Values are written verbatim; tabs, newlines and quotes are quoted by the CSV rules.
A short summary goes to stderr. Parsing is compare_sets.read_set (a leading UTF-8 BOM is dropped).

Forgiving by default (--strict turns it off): numeric columns (confidence, similarity_score, and extension slots
whose type_hint is a number type) compare by value, so 0.9 equals 0.90; multivalued columns of the SSSOM 1.0
schema ('|'-separated, e.g. author_id, see_also) and YAML lists in the header compare in any order. Values that
are equal only after this are counted in the summary. Output values are always written as they are in the files.

CLI: diff_sssom.py OLD.sssom.tsv NEW.sssom.tsv [--out FILE] [--format tsv|csv] [--key COLS] [--ignore NAMES]
                   [--strict]
Exit status like diff(1): 0 no differences, 1 differences found, 2 error (unreadable file, duplicate key).
"""
import argparse, csv, io, json, os, re, sys
from decimal import Decimal, InvalidOperation

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from compare_sets import read_set  # noqa: E402

ID_COLS = ["subject_id", "subject_label", "predicate_id", "object_id", "object_label"]
OUT_COLS = ["change"] + ID_COLS + ["field", "old_value", "new_value"]
DEFAULT_KEY = ("subject_id", "object_id")
# From the pinned SSSOM 1.0 schema (assets/sssom_schema_v1.0.0.yaml), slots of the mapping class.
MULTIVALUED = {"author_id", "author_label", "reviewer_id", "reviewer_label", "creator_id", "creator_label",
               "curation_rule", "curation_rule_text", "subject_match_field", "object_match_field", "match_string",
               "subject_preprocessing", "object_preprocessing", "see_also"}
NUMERIC = {"confidence", "similarity_score"}
PLAIN_NUMBER = re.compile(r"[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?")  # no spaces, '_', inf, nan
NUMBER_TYPES = {"double", "float", "decimal", "integer", "int", "long", "short", "nonnegativeinteger",
                "positiveinteger"}


def _text(v, canon=False) -> str:
    """A metadata value as text: strings as they are, lists as JSON, true/false, dates as ISO.
    canon=True sorts list items first (the form used to compare in forgiving mode)."""
    if canon and isinstance(v, (list, tuple)):
        v = sorted(v, key=lambda e: json.dumps(e, ensure_ascii=False, sort_keys=True, default=str))
    if v is None:
        return ""
    if isinstance(v, str):
        return v
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (list, tuple, dict)):
        return json.dumps(v, ensure_ascii=False, sort_keys=True, default=str)
    return str(v)


def _flatten(meta: dict, prefix: str = "", canon=False) -> dict:
    """{'curie_map': {'s': 'x'}} → {'curie_map.s': 'x'}; non-dict values become text."""
    out = {}
    for k, v in meta.items():
        name = f"{prefix}{k}"
        if isinstance(v, dict) and v:
            out.update(_flatten(v, name + ".", canon))
        else:
            out[name] = _text(v, canon)
    return out


def _numeric_columns(*metas) -> set:
    """confidence, similarity_score, plus extension slots whose type_hint is a number type (xsd:double, ...)."""
    cols = set(NUMERIC)
    for m in metas:
        for d in m.get("extension_definitions") or []:
            if isinstance(d, dict) and d.get("slot_name"):
                hint = str(d.get("type_hint", "")).replace("#", ":").rsplit(":", 1)[-1].lower()
                if hint in NUMBER_TYPES:
                    cols.add(str(d["slot_name"]))
    return cols


def _same(col, a, b, numeric) -> bool:
    """Forgiving equality of two cells: numbers by value in numeric columns, '|' lists in any order."""
    if col in numeric:
        if not (PLAIN_NUMBER.fullmatch(a) and PLAIN_NUMBER.fullmatch(b)):
            return False
        try:
            return Decimal(a) == Decimal(b)
        except InvalidOperation:
            return False
    if col in MULTIVALUED:
        return sorted(x for x in a.split("|") if x) == sorted(x for x in b.split("|") if x)
    return False


def _index(path, cols, rows, key):
    missing = [k for k in key if k not in cols]
    if missing:
        raise ValueError(f"{path}: key column {', '.join(missing)} is missing")
    out = {}
    for r in rows:
        k = tuple(r[c] for c in key)
        if k in out:
            raise ValueError(f"{path}: duplicate key {', '.join(k)} (key columns: {', '.join(key)}); "
                             "rows cannot be matched, try a longer --key")
        out[k] = r
    return out


def _line(change, row=None, field="", old="", new=""):
    row = row or {}
    return [change] + [row.get(c, "") for c in ID_COLS] + [field, old, new]


def diff_sets(old_path, new_path, key=DEFAULT_KEY, ignore=(), strict=False):
    """Return (lines, summary): lines are lists in OUT_COLS order; summary is a dict of counts and versions."""
    key, ignore = tuple(key), set(ignore) - set(key)
    om, ocols, orows = read_set(old_path)
    nm, ncols, nrows = read_set(new_path)
    old, new = _index(old_path, ocols, orows, key), _index(new_path, ncols, nrows, key)
    lines = []

    # Header (metadata) keys, sorted; --ignore matches the full dotted key or its top-level key.
    of, nf = _flatten(om), _flatten(nm)
    oc, nc = _flatten(om, canon=True), _flatten(nm, canon=True)
    normalised = 0
    for k in sorted(set(of) | set(nf)):
        if k in ignore or k.split(".")[0] in ignore or of.get(k) == nf.get(k):
            continue
        if not strict and k in oc and k in nc and oc[k] == nc[k]:
            normalised += 1
            continue
        change = "metadata_added" if k not in of else "metadata_removed" if k not in nf else "metadata_changed"
        lines.append(_line(change, field=k, old=of.get(k, ""), new=nf.get(k, "")))
    n_meta = len(lines)

    # Columns: removed (old order), then added (new order).
    gone = [c for c in ocols if c not in ncols and c not in ignore]
    added_cols = [c for c in ncols if c not in ocols and c not in ignore]
    lines += [_line("column_removed", field=c) for c in gone]
    lines += [_line("column_added", field=c) for c in added_cols]

    # Rows. Fields compared over both files' columns: NEW's order, then columns only OLD has.
    fields = [c for c in ncols + [c for c in ocols if c not in ncols] if c not in key and c not in ignore]
    extra = [c for c in fields if c not in ID_COLS]

    def whole_row(change, r, side):
        filled = [c for c in extra if r.get(c)]
        if not filled:
            return [_line(change, r)]
        return [_line(change, r, c, *((r[c], "") if side == "old" else ("", r[c]))) for c in filled]

    removed = [k for k in old if k not in new]
    added = [k for k in new if k not in old]
    for k in removed:
        lines += whole_row("row_removed", old[k], "old")
    for k in added:
        lines += whole_row("row_added", new[k], "new")
    changed_rows = n_values = 0
    numeric = _numeric_columns(om, nm)
    for k, n in new.items():
        o = old.get(k)
        if o is None:
            continue
        diff = []
        for c in fields:
            a, b = o.get(c) or "", n.get(c) or ""
            if a == b:
                continue
            if not strict and _same(c, a, b, numeric):
                normalised += 1
            else:
                diff.append(c)
        if diff:
            changed_rows += 1
            n_values += len(diff)
            lines += [_line("value_changed", n, c, o.get(c) or "", n.get(c) or "") for c in diff]

    summary = {"old_rows": len(orows), "new_rows": len(nrows), "key": key,
               "old_version": _text(om.get("mapping_set_version", "?")),
               "new_version": _text(nm.get("mapping_set_version", "?")),
               "metadata": n_meta, "columns_added": len(added_cols), "columns_removed": len(gone),
               "rows_added": len(added), "rows_removed": len(removed), "rows_changed": changed_rows,
               "values_changed": n_values, "normalised": normalised}
    return lines, summary


def render(lines, fmt="tsv") -> str:
    buf = io.StringIO()
    w = csv.writer(buf, delimiter="\t" if fmt == "tsv" else ",", lineterminator="\n")
    w.writerow(OUT_COLS)
    w.writerows(lines)
    return buf.getvalue()


def summary_text(s) -> str:
    n = s["metadata"]
    return (f"old: {s['old_rows']} rows, version {s['old_version']}; new: {s['new_rows']} rows, version "
            f"{s['new_version']} (rows matched on {', '.join(s['key'])})\n"
            f"metadata: {n} key{'' if n == 1 else 's'} changed; columns: {s['columns_added']} added, "
            f"{s['columns_removed']} removed; rows: {s['rows_added']} added, {s['rows_removed']} removed, "
            f"{s['rows_changed']} changed ({s['values_changed']} value{'' if s['values_changed'] == 1 else 's'})\n"
            + (f"forgiving: {s['normalised']} value{'' if s['normalised'] == 1 else 's'} equal after normalising "
               f"(numbers by value, lists in any order); --strict lists {'it' if s['normalised'] == 1 else 'them'}\n"
               if s.get("normalised") else ""))


def _names(v):
    return [x.strip() for x in v.split(",") if x.strip()]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0],
                                 epilog="Exit status: 0 no differences, 1 differences, 2 error.")
    ap.add_argument("old", help="the older SSSOM/TSV file")
    ap.add_argument("new", help="the newer SSSOM/TSV file")
    ap.add_argument("--out", help="write here instead of stdout; a .csv name selects CSV")
    ap.add_argument("--format", choices=["tsv", "csv"],
                    help="output format (default: csv when --out ends in .csv, else tsv)")
    ap.add_argument("--key", default=",".join(DEFAULT_KEY),
                    help="comma-separated columns that identify a row (default: %(default)s)")
    ap.add_argument("--strict", action="store_true",
                    help="compare values literally: 0.9 differs from 0.90, and list order counts")
    ap.add_argument("--ignore", default="",
                    help="comma-separated columns or metadata keys to leave out, e.g. mapping_date,comment")
    a = ap.parse_args(argv)
    fmt = a.format or ("csv" if (a.out or "").lower().endswith(".csv") else "tsv")
    key = _names(a.key)
    if not key:
        print("error: --key names no column", file=sys.stderr)
        return 2
    twice = sorted({k for k in key if key.count(k) > 1})
    if twice:
        print(f"error: --key names {', '.join(twice)} twice", file=sys.stderr)
        return 2
    try:
        lines, summary = diff_sets(a.old, a.new, key, _names(a.ignore), a.strict)
    except (OSError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    text = render(lines, fmt)
    if a.out:
        try:
            with open(a.out, "w", encoding="utf-8", newline="") as f:
                f.write(text)
        except OSError as e:
            print(f"error: cannot write {a.out}: {e}", file=sys.stderr)
            return 2
    else:
        sys.stdout.write(text)
    sys.stderr.write(summary_text(summary))
    return 1 if lines else 0


if __name__ == "__main__":
    sys.exit(main())
