#!/usr/bin/env python3
"""Row-level diff of a blind run against the reference set (1.4.2 by default), or of two runs, with the skill's compare_sets.py.

Agents mint their own identifiers, so both sides are first rewritten to the reference identifiers (matched by
property name and ENA field name, as in compare_blind.py) and reduced to the decision columns: predicate,
base_confidence, confidence, disposition, combination. Long texts (comment, value_transformation) are left out:
every agent words them differently, and the decisions are what can be compared. Rows that match no reference field
keep their own object id.

CLI (from the repository root):
  diff_runs.py OLD_DIR NEW_DIR --set checklist|core --out report.md [--old-name N] [--new-name N]
  OLD_DIR / NEW_DIR: a run folder with *.sssom.tsv files, the word "reference" (set 1.4.2) or
  "reference@VERSION" (another snapshot in mapping/versions/). Identifiers are rewritten with the inventory of the
  reference version named (the old side first); two run folders use 1.4.2.
"""
import argparse, csv, glob, os, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", ".claude", "skills", "sssom-crosswalk-mapping", "scripts"))
import compare_blind as C  # noqa: E402
import compare_sets  # noqa: E402

COLS = ["subject_id", "subject_label", "predicate_id", "object_id", "object_label", "base_confidence", "confidence",
        "disposition", "combination"]


def ref_version(where):
    """Version named by a side ('reference' -> 1.4.2, 'reference@V' -> V), or None for a run folder."""
    if where == "reference":
        return "1.4.2"
    if where.startswith("reference@"):
        return where[len("reference@"):]
    return None


def id_maps(version="1.4.2"):
    INV = C.inv_dir(version)
    src = {r["label"]: r["id"] for r in csv.DictReader(open(os.path.join(INV, "source_properties.tsv"),
                                                            encoding="utf-8"), delimiter="\t")}
    tgt = {}
    for fn, k in (("target_fields.tsv", "checklist"), ("ena_sample_core_fields.tsv", "core")):
        for r in csv.DictReader(open(os.path.join(INV, fn), encoding="utf-8"), delimiter="\t"):
            canon = r["label"] if k == "core" else C.local(r["id"]).replace("_", " ")
            tgt[canon] = (r["id"], r["label"], k)
    return src, tgt


def rows_of(where):
    v = ref_version(where)
    files = C.ref_paths(v) if v else sorted(
        p for p in glob.glob(os.path.join(where, "**", "*.sssom.tsv"), recursive=True) if "/versions/" not in p)
    return [r for p in files for r in C.read(p)]


def normalise(where, setname, out_path, version, inv="1.4.2"):
    tidx, kind = C.target_index(inv)
    src, tgt = id_maps(inv)
    out = []
    for r in C.canon_rows(rows_of(where), tidx):
        s, o = r["_s"], r["_o"]
        if o != C.NTF and kind.get(o, "checklist" if o.startswith("?") else None) != setname:
            continue
        if o == C.NTF and setname == "core":
            continue          # source no-match rows are compared in the checklist set only
        if s == C.NTF and kind.get(o) != setname:
            continue
        row = {c: r.get(c, "") for c in COLS}
        row["subject_id"] = C.NTF if s == C.NTF else src.get(s, r.get("subject_id", ""))
        row["subject_label"] = "" if s == C.NTF else s
        if o == C.NTF:
            row["object_id"], row["object_label"] = C.NTF, ""
        elif o in tgt:
            row["object_id"], row["object_label"] = tgt[o][0], tgt[o][1]
        out.append(row)
    seen, uniq = set(), []
    dups = []
    for row in out:                 # a run may repeat a pair across its own files; keep the first
        k = (row["subject_id"], row["object_id"])
        if k not in seen:
            seen.add(k)
            uniq.append(row)
        elif k not in dups:
            dups.append(k)
            print(f"- Warning: duplicate pair {row['subject_label'] or row['subject_id']} → "
                  f"{row['object_label'] or row['object_id']} (first row kept)", file=sys.stderr)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(f"#mapping_set_id: https://example.org/blind-test/{setname}\n#mapping_set_version: {version}\n")
        w = csv.DictWriter(f, fieldnames=COLS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(uniq)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("old")
    ap.add_argument("new")
    ap.add_argument("--set", choices=["checklist", "core"], default="checklist")
    ap.add_argument("--old-name", default=None)
    ap.add_argument("--new-name", default=None)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    vs = [ref_version(x) for x in (a.old, a.new)]
    for v in vs:
        if v is not None and not C.version_exists(v):
            print(f"error: no reference snapshot mapping/versions/{v}/ (with both SSSOM files and inventory)",
                  file=sys.stderr)
            return 2
    inv = next((v for v in vs if v), "1.4.2")

    def default_name(x):
        return f"reference-{ref_version(x)}" if x.startswith("reference@") else os.path.basename(x.rstrip("/"))

    on, nn = a.old_name or default_name(a.old), a.new_name or default_name(a.new)
    with tempfile.TemporaryDirectory() as d:
        op, np_ = os.path.join(d, f"{on}.{a.set}.tsv"), os.path.join(d, f"{nn}.{a.set}.tsv")
        normalise(a.old, a.set, op, on, inv)
        normalise(a.new, a.set, np_, nn, inv)
        md = compare_sets.compare(op, np_)
    md = md.replace(f"`{op}`", f"`{on}` ({a.set} set, decision columns)").replace(
        f"`{np_}`", f"`{nn}` ({a.set} set, decision columns)")
    head = (f"Row-level comparison of {on} → {nn}, {a.set} set. Identifiers are rewritten to the reference ids by "
            "name; only decision columns are compared (predicate, base_confidence, confidence, disposition, "
            "combination). Produced by `diff_runs.py` with the skill's `compare_sets.py`.\n\n")
    open(a.out, "w", encoding="utf-8").write(head + md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
