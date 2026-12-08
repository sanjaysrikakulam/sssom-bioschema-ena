#!/usr/bin/env python3
"""Row-level diff of a blind run against the reference set 1.4.2, or of two runs, with the skill's compare_sets.py.

Agents mint their own identifiers, so both sides are first rewritten to the reference identifiers (matched by
property name and ENA field name, as in compare_blind.py) and reduced to the decision columns: predicate,
base_confidence, confidence, disposition, combination. Long texts (comment, value_transformation) are left out:
every agent words them differently, and the decisions are what can be compared. Rows that match no reference field
keep their own object id.

CLI (from the repository root):
  diff_runs.py OLD_DIR NEW_DIR --set checklist|core --out report.md [--old-name N] [--new-name N]
  OLD_DIR / NEW_DIR: a run folder with *.sssom.tsv files, or the word "reference" for set 1.4.2.
"""
import argparse, csv, glob, os, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", ".claude", "skills", "sssom-crosswalk-mapping", "scripts"))
import compare_blind as C  # noqa: E402
import compare_sets  # noqa: E402

COLS = ["subject_id", "subject_label", "predicate_id", "object_id", "object_label", "base_confidence", "confidence",
        "disposition", "combination"]


def id_maps():
    src = {r["label"]: r["id"] for r in csv.DictReader(open(os.path.join(C.INV, "source_properties.tsv"),
                                                            encoding="utf-8"), delimiter="\t")}
    tgt = {}
    for fn, k in (("target_fields.tsv", "checklist"), ("ena_sample_core_fields.tsv", "core")):
        for r in csv.DictReader(open(os.path.join(C.INV, fn), encoding="utf-8"), delimiter="\t"):
            canon = r["label"] if k == "core" else C.local(r["id"]).replace("_", " ")
            tgt[canon] = (r["id"], r["label"], k)
    return src, tgt


def rows_of(where):
    files = C.REF if where == "reference" else sorted(
        p for p in glob.glob(os.path.join(where, "**", "*.sssom.tsv"), recursive=True) if "/versions/" not in p)
    return [r for p in files for r in C.read(p)]


def normalise(where, setname, out_path, version):
    tidx, kind = C.target_index()
    src, tgt = id_maps()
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
    for row in out:                 # a run may repeat a pair across its own files; keep the first
        k = (row["subject_id"], row["object_id"])
        if k not in seen:
            seen.add(k)
            uniq.append(row)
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
    on, nn = a.old_name or os.path.basename(a.old.rstrip("/")), a.new_name or os.path.basename(a.new.rstrip("/"))
    with tempfile.TemporaryDirectory() as d:
        op, np_ = os.path.join(d, f"{on}.{a.set}.tsv"), os.path.join(d, f"{nn}.{a.set}.tsv")
        normalise(a.old, a.set, op, on)
        normalise(a.new, a.set, np_, nn)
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
