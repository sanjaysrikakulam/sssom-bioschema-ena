#!/usr/bin/env python3
"""Compare a blind run's SSSOM output with the reference mapping (set 1.4.2 by default, --ref VERSION for another snapshot) and write a Markdown report.

Agents choose their own identifiers, so rows are matched on normalised names: the subject on the property name
(local part of subject_id, or subject_label), the object on the ENA field (its label or the local part of
object_id, lower-cased, '_' and '-' read as spaces), resolved against the reference inventories.

CLI: compare_blind.py RUN_DIR NAME --out report.md [--ref VERSION]   (run from the repository root; RUN_DIR is data, never executed)
"""
import argparse, csv, glob, io, os, re, subprocess, sys
from collections import Counter

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
SK = os.path.join(ROOT, ".claude", "skills", "sssom-crosswalk-mapping", "scripts")
SSSOM_FILES = ("bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv",
               "bioschemas-biosample-0.2-draft_to_ena-sample-core.sssom.tsv")


def ref_paths(version="1.4.2"):
    return [os.path.join(ROOT, "mapping", "versions", version, f) for f in SSSOM_FILES]


def inv_dir(version="1.4.2"):
    return os.path.join(ROOT, "mapping", "versions", version, "inventory")


def version_exists(version):
    return re.fullmatch(r"[0-9A-Za-z][\w.\-]*", version or "") is not None and \
        os.path.isdir(os.path.join(ROOT, "mapping", "versions", version)) and \
        all(os.path.isfile(p) for p in ref_paths(version)) and os.path.isdir(inv_dir(version))


REF = ref_paths()
INV = inv_dir()
NTF = "sssom:NoTermFound"


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.read().split("\n")
    i = 0
    while i < len(lines) and lines[i].startswith("#"):
        i += 1
    return list(csv.DictReader(io.StringIO("\n".join(lines[i:])), delimiter="\t"))


def local(x):
    return re.split(r"[:/#]", x or "")[-1]


def norm(x):
    return re.sub(r"\s+", " ", re.sub(r"[_\-]", " ", (x or "").strip().lower()))


def target_index(version="1.4.2"):
    INV = inv_dir(version)
    idx, kind = {}, {}
    for fn, k in (("target_fields.tsv", "checklist"), ("ena_sample_core_fields.tsv", "core")):
        for r in csv.DictReader(open(os.path.join(INV, fn), encoding="utf-8"), delimiter="\t"):
            canon = r["label"] if k == "core" else local(r["id"]).replace("_", " ")
            kind[canon] = k
            for key in (norm(r["label"]), norm(local(r["id"]))):
                idx.setdefault(key, canon)
    return idx, kind


def source_names(version="1.4.2"):
    INV = inv_dir(version)
    return [r["label"] for r in csv.DictReader(open(os.path.join(INV, "source_properties.tsv"), encoding="utf-8"),
                                                delimiter="\t")]


def canon_rows(rows, tidx):
    out = []
    for r in rows:
        s, o = r.get("subject_id", ""), r.get("object_id", "")
        if s == NTF:
            subj, obj = NTF, tidx.get(norm(r.get("object_label")), tidx.get(norm(local(o)), "?" + (r.get("object_label") or o)))
        else:
            subj = r.get("subject_label") or local(s)
            obj = NTF if o == NTF else tidx.get(norm(r.get("object_label")), tidx.get(norm(local(o)),
                                                                                    "?" + (r.get("object_label") or o)))
        out.append(dict(r, _s=subj, _o=obj))
    return out


def validate(path):
    p = subprocess.run([sys.executable, "-I", os.path.join(SK, "validate_sssom.py"), path, "--schema",
                        os.path.join(ROOT, "sources", "sssom_schema_v1.0.0.yaml")],
                       capture_output=True, text=True, timeout=300)
    last = (p.stdout.strip().splitlines() or [p.stderr.strip()[:200]])[-1]
    m = re.search(r"total errors (\d+)", last)
    return (int(m.group(1)) if m else None), last


def f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def report(run_dir, name, version="1.4.2"):
    INV = inv_dir(version)
    tidx, kind = target_index(version)
    srcs = source_names(version)
    ref = canon_rows([r for p in ref_paths(version) for r in read(p)], tidx)
    files = sorted(p for p in glob.glob(os.path.join(run_dir, "**", "*.sssom.tsv"), recursive=True)
                   if "/versions/" not in p and "/.claude/" not in p and "/.agents/" not in p)
    out = [f"# Blind run: {name}", "", f"Run folder: `{os.path.basename(run_dir.rstrip('/'))}`", ""]
    if not files:
        return "\n".join(out + ["**No .sssom.tsv file produced.**", ""]), {"name": name, "files": 0}
    out += ["## Files and validation (reference validator, SSSOM 1.0.0 conformance only)", "", "| File | Rows | Validator |", "|---|---|---|"]
    rows, verrs = [], 0
    for p in files:
        try:
            rs = read(p)
        except Exception as e:  # malformed file is a finding, not a crash
            out.append(f"| `{os.path.relpath(p, run_dir)}` | unreadable | {e} |")
            continue
        n, last = validate(p)
        verrs += n if n is not None else 1
        out.append(f"| `{os.path.relpath(p, run_dir)}` | {len(rs)} | {'0 errors' if n == 0 else last.replace('|', '/')} |")
        rows += rs
    got = canon_rows(rows, tidx)
    out.append("")

    def pos(rs):
        d = {}
        for r in rs:
            if NTF not in (r["_s"], r["_o"]):
                d.setdefault((r["_s"], r["_o"]), r)      # a repeated pair keeps its first row
        return d

    seen_p, dups = set(), []
    for r in got:
        if NTF not in (r["_s"], r["_o"]):
            k = (r["_s"], r["_o"])
            if k in seen_p and k not in dups:
                dups.append(k)
            seen_p.add(k)

    rp, gp = pos(ref), pos(got)
    unresolved = sorted({r["_o"] for r in got if r["_o"].startswith("?")})
    subj_seen = {r["_s"] for r in got if r["_s"] != NTF}
    obj_seen = {r["_o"] for r in got if r["_o"] != NTF}
    miss_s = [s for s in srcs if s not in subj_seen]
    chk = [t for t, k in kind.items() if k == "checklist"]
    miss_t = [t for t in chk if t not in obj_seen]
    both = sorted(set(rp) & set(gp))
    same_pred = [k for k in both if rp[k]["predicate_id"] == gp[k]["predicate_id"]]
    only_ref, only_got = sorted(set(rp) - set(gp)), sorted(set(gp) - set(rp))
    pc_ref = Counter(r["predicate_id"] for r in rp.values())
    pc_got = Counter(r["predicate_id"] for r in gp.values())

    out += ["## Coverage", "",
            f"- Source properties with at least one row: {len(srcs) - len(miss_s)} of {len(srcs)}"
            + (f"; missing: {', '.join(miss_s)}" if miss_s else ""),
            f"- ERC000053 fields with at least one row: {len(chk) - len(miss_t)} of {len(chk)}"
            + (f"; missing: {', '.join(miss_t)}" if miss_t else ""),
            f"- Objects that match no reference field: {', '.join(unresolved) if unresolved else 'none'}"]
    out += [f"- Warning: duplicate pair {s_} → {o_} (first row kept)" for s_, o_ in dups]
    out.append("")
    out += ["## Positive rows", "", f"| Predicate | reference {version} | {name} |", "|---|---|---|"]
    for p in sorted(set(pc_ref) | set(pc_got)):
        out.append(f"| {p} | {pc_ref[p]} | {pc_got[p]} |")
    split = []
    for setname in ("checklist", "core"):
        r_ = {k for k in rp if kind.get(k[1]) == setname}
        g_ = {k for k in gp if kind.get(k[1]) == setname}
        s_ = {k for k in r_ & g_ if rp[k]["predicate_id"] == gp[k]["predicate_id"]}
        split.append((setname, len(r_), len(g_), len(r_ & g_), len(s_)))
    out += [f"| **total** | {len(rp)} | {len(gp)} |", "",
            "| Set | reference pairs | " + name + " pairs | in both | same predicate |", "|---|---|---|---|---|"]
    out += [f"| {s} | {a_} | {b_} | {c_} | {d_} |" for s, a_, b_, c_, d_ in split]
    out += ["",
            f"- Pairs in both: {len(both)} (same predicate: {len(same_pred)})",
            f"- Pairs only in the reference: {len(only_ref)}", f"- Pairs only in {name}: {len(only_got)}", ""]

    def line(k, a, b):
        ra = a.get(k) if a else None
        rb = b.get(k) if b else None
        cell = lambda r: (f"{r['predicate_id'].replace('skos:', '')} {r.get('base_confidence') or r.get('confidence') or ''}"
                          f" {r.get('disposition', '')}".strip()) if r else "—"
        return f"| {k[0]} → {k[1]} | {kind.get(k[1], '?')} | {cell(ra)} | {cell(rb)} |"

    hdr = ["| Pair | Set | Reference (predicate base disposition) | " + name + " |", "|---|---|---|---|"]
    diff = [k for k in both if k not in same_pred]
    out += ["### Same pair, different predicate", ""] + (hdr + [line(k, rp, gp) for k in diff] if diff else ["None."])
    out += ["", "### Only in the reference", ""] + (hdr + [line(k, rp, gp) for k in only_ref] if only_ref else ["None."])
    out += ["", f"### Only in {name}", ""] + (hdr + [line(k, rp, gp) for k in only_got] if only_got else ["None."])

    # weighting check: inherited rows must have confidence = base x 0.75 (when both columns exist)
    inh = {r["label"]: r["inherited"] == "true" for r in
           csv.DictReader(open(os.path.join(INV, "source_properties.tsv"), encoding="utf-8"), delimiter="\t")}
    wbad, wn = [], 0
    for k, r in gp.items():
        b, c = f(r.get("base_confidence")), f(r.get("confidence"))
        if b is None or c is None or k[0] not in inh:
            continue
        wn += 1
        want = round(b * (0.75 if inh[k[0]] else 1.0), 4)
        if abs(want - c) > 0.006:
            wbad.append(f"{k[0]} → {k[1]} (base {b}, confidence {c}, expected {want})")
    out += ["", "## Owner decisions applied", "",
            f"- Weighting (confidence = base × 0.75 for inherited): checked on {wn} rows with both columns; "
            + (f"{len(wbad)} wrong: " + "; ".join(wbad[:10]) if wbad else "all correct" if wn else "not checkable (no base_confidence column)"),
            f"- Rows below 0.5 base: {sum(1 for r in gp.values() if (f(r.get('base_confidence')) or f(r.get('confidence')) or 1) < 0.5)}",
            f"- No-match rows: {sum(1 for r in got if NTF in (r['_s'], r['_o']))} "
            f"(reference: {sum(1 for r in ref if NTF in (r['_s'], r['_o']))})",
            f"- Positive rows without value_transformation: {sum(1 for r in gp.values() if not r.get('value_transformation'))}; "
            f"without comment: {sum(1 for r in gp.values() if not r.get('comment'))}", ""]
    summ = {"name": name, "files": len(files), "verrs": verrs, "src": len(srcs) - len(miss_s), "nsrc": len(srcs),
            "tgt": len(chk) - len(miss_t), "ntgt": len(chk), "pos": len(gp), "refpos": len(rp), "both": len(both),
            "same": len(same_pred), "split": split, "only_ref": len(only_ref), "only_got": len(only_got), "wbad": len(wbad), "wn": wn}
    return "\n".join(out) + "\n", summ


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir")
    ap.add_argument("name")
    ap.add_argument("--out")
    ap.add_argument("--ref", default="1.4.2", metavar="VERSION", help="reference snapshot in mapping/versions/")
    a = ap.parse_args(argv)
    if not version_exists(a.ref):
        print(f"error: no reference snapshot mapping/versions/{a.ref}/ (with both SSSOM files and inventory)",
              file=sys.stderr)
        return 2
    md, summ = report(a.run_dir, a.name, a.ref)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(md)
    else:
        sys.stdout.write(md)
    print("SUMMARY", summ, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
