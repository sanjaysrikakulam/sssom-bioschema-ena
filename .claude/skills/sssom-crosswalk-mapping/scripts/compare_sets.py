#!/usr/bin/env python3
"""Compare two versions of an SSSOM/TSV mapping set and write a Markdown report.

Rows are matched on (subject_id, object_id); a file with a duplicate pair is rejected. The report lists header
changes, added or removed columns, predicate counts (positive rows, plus the number of no-match rows), added and
removed rows with their values, changed fields per row (over the union of both files' columns), and the full old
and new text of changed long-text fields (comment, value_transformation, and header values over 80 characters).
Parsing follows sssom_io.read_sssom: only the leading '#' block is metadata, and the table is read with standard
CSV quoting, so a quoted cell may contain tabs, newlines or lines starting with '#'.

CLI: compare_sets.py OLD.sssom.tsv NEW.sssom.tsv [--out report.md]   (exit 2 on an unreadable or ambiguous file)
"""
import argparse, csv, io, sys

import yaml

SENTINEL = "sssom:NoTermFound"
PREDICATES = ["skos:exactMatch", "skos:closeMatch", "skos:broadMatch", "skos:narrowMatch", "skos:relatedMatch"]
TEXT_FIELDS = ("comment", "value_transformation")


def read_set(path: str):
    """Return (metadata dict, column list, list of row dicts). Raises ValueError on a malformed file."""
    with open(path, encoding="utf-8-sig", newline="") as f:  # a leading BOM is dropped
        lines = f.read().split("\n")
    i = 0
    while i < len(lines) and lines[i].startswith("#"):
        i += 1
    try:
        meta = yaml.safe_load("\n".join(l[1:] for l in lines[:i])) or {}
    except (yaml.YAMLError, ValueError) as e:
        raise ValueError(f"{path}: metadata block is not valid YAML: {e}") from e
    if not isinstance(meta, dict):
        raise ValueError(f"{path}: metadata block is not a mapping")
    reader = csv.reader(io.StringIO("\n".join(lines[i:])), delimiter="\t", strict=True)
    try:
        cols = next(reader)
        dup = sorted({c for c in cols if cols.count(c) > 1})
        if dup:
            raise ValueError(f"{path}: duplicate column(s) {', '.join(dup)}")
        rows = []
        for cells in reader:
            if not cells or cells == [""]:
                continue
            if len(cells) != len(cols):
                raise ValueError(f"{path}: a row has {len(cells)} cells, the header has {len(cols)}")
            rows.append(dict(zip(cols, cells)))
    except StopIteration:
        raise ValueError(f"{path}: no mapping table") from None
    except csv.Error as e:
        raise ValueError(f"{path}: malformed TSV ({e})") from e
    return meta, cols, rows


def _index(path, rows):
    out = {}
    for r in rows:
        k = (r.get("subject_id", ""), r.get("object_id", ""))
        if k in out:
            raise ValueError(f"{path}: duplicate pair {k[0]} → {k[1]}; rows cannot be matched")
        out[k] = r
    return out


def _cell(v) -> str:
    """Markdown-safe and lossless for whitespace: '|' is escaped, CR/LF/TAB are shown as \\r, \\n, \\t."""
    return (str(v).replace("\\", "\\\\").replace("|", "\\|").replace("\r", "\\r").replace("\n", "\\n")
            .replace("\t", "\\t"))


def _short(v, n=80) -> str:
    s = _cell(v)
    return s if len(s) <= n else s[: n - 1] + "…"


def _name(r):
    """Label pair plus the ids, e.g. 'gamma → gamma field (s:gamma → o:gamma)'; ids only when there are no labels."""
    sid, oid = r.get("subject_id", ""), r.get("object_id", "")
    s, o = r.get("subject_label") or sid, r.get("object_label") or oid
    ids = f"{sid} → {oid}"
    label = f"{s} → {o}"
    return _cell(label if label == ids else f"{label} ({ids})")


def _row_summary(r):
    """Every populated field except the ids: short fields as 'name value', long-text fields as 'name: text'."""
    vals = [r.get("predicate_id", "")]
    for c, v in r.items():
        if not v or c in ("subject_id", "object_id", "predicate_id"):
            continue
        vals.append(f"{c}: {v}" if c in TEXT_FIELDS else f"{c} {v}")
    return _cell("; ".join(v for v in vals if v))


def _counts(rows):
    c = {p: 0 for p in PREDICATES}
    nomatch = 0
    for r in rows:
        if SENTINEL in (r.get("subject_id"), r.get("object_id")):
            nomatch += 1
        else:
            c[r.get("predicate_id", "")] = c.get(r.get("predicate_id", ""), 0) + 1
    return c, nomatch


def compare(old_path: str, new_path: str) -> str:
    om, ocols, orows = read_set(old_path)
    nm, ncols, nrows = read_set(new_path)
    ov, nv = om.get("mapping_set_version", "?"), nm.get("mapping_set_version", "?")
    old, new = _index(old_path, orows), _index(new_path, nrows)
    added = [new[k] for k in new if k not in old]
    removed = [old[k] for k in old if k not in new]
    cols = [c for c in ncols + [c for c in ocols if c not in ncols] if c not in ("subject_id", "object_id")]
    changes, texts = [], []
    for k, n in new.items():
        o = old.get(k)
        if o is None:
            continue
        diff = [c for c in cols if (o.get(c) or "") != (n.get(c) or "")]
        if diff:
            changes.append((n, o, diff))

    out = [f"# Comparison: version {ov} → {nv}", "",
           f"- Old: `{old_path}` (version {ov}, {len(orows)} rows)",
           f"- New: `{new_path}` (version {nv}, {len(nrows)} rows)",
           f"- Changed rows: {len(changes)} · Added rows: {len(added)} · Removed rows: {len(removed)}",
           "", "Rows are matched on (subject_id, object_id).", ""]
    if om.get("mapping_set_id") != nm.get("mapping_set_id"):
        out += [f"**Warning: the two files have different mapping_set_id** ({om.get('mapping_set_id')} vs "
                f"{nm.get('mapping_set_id')}); they may not be versions of the same set.", ""]
    gone, new_cols = [c for c in ocols if c not in ncols], [c for c in ncols if c not in ocols]
    if gone:
        out += [f"Columns removed: {', '.join(gone)}", ""]
    if new_cols:
        out += [f"Columns added: {', '.join(new_cols)}", ""]

    out += ["## Header changes", ""]
    hk = [k for k in sorted(set(om) | set(nm)) if om.get(k) != nm.get(k)]
    if hk:
        out += ["| Key | Old | New |", "|---|---|---|"]
        out += [f"| {k} | {_short(om.get(k, ''))} | {_short(nm.get(k, ''))} |" for k in hk]
    else:
        out.append("None.")
    out.append("")

    oc, onm = _counts(orows)
    ncount, nnm = _counts(nrows)
    out += ["## Predicate counts", "", f"| Predicate | {ov} | {nv} |", "|---|---|---|"]
    for p in sorted(set(oc) | set(ncount), key=lambda p: (PREDICATES + [p]).index(p)):
        out.append(f"| {_cell(p)} | {oc.get(p, 0)} | {ncount.get(p, 0)} |")
    out += [f"| no-match rows ({SENTINEL}) | {onm} | {nnm} |", ""]

    out += ["## Changed rows", ""]
    if changes:
        out += ["| Row | Field | Old | New |", "|---|---|---|---|"]
        for n, o, diff in changes:
            for c in diff:
                if c in TEXT_FIELDS:
                    out.append(f"| {_name(n)} | {c} | (text, see below) | (text, see below) |")
                    texts.append((n, o, c))
                else:
                    out.append(f"| {_name(n)} | {c} | {_cell(o.get(c, ''))} | {_cell(n.get(c, ''))} |")
    else:
        out.append("No row changes.")
    out.append("")

    out += ["## Added rows", ""]
    out += [f"- {_name(r)}: {_row_summary(r)}" for r in added] or ["None."]
    out += ["", "## Removed rows", ""]
    out += [f"- {_name(r)}: {_row_summary(r)}" for r in removed] or ["None."]
    out.append("")

    long_hk = [k for k in hk if len(_cell(om.get(k, ""))) > 80 or len(_cell(nm.get(k, ""))) > 80]
    if texts or long_hk:
        out += ["## Text changes", ""]
        for k in long_hk:
            out += [f"### Header: {k}", "", f"- Old: {_cell(om.get(k, ''))}", f"- New: {_cell(nm.get(k, ''))}", ""]
        for n, o, c in texts:
            out += [f"### {_name(n)}: {c}", "", f"- Old: {_cell(o.get(c, ''))}", f"- New: {_cell(n.get(c, ''))}", ""]
    return "\n".join(out).rstrip() + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("old")
    ap.add_argument("new")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    try:
        md = compare(a.old, a.new)
    except (OSError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(md)
    else:
        sys.stdout.write(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
