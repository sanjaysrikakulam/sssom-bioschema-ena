#!/usr/bin/env python3
"""Score blind-run SSSOM files against a human-curated crosswalk sheet (ENA field -> BioSchemas property).

The sheet is NOT in the repository (kept locally until its curators agree); give its path with --sheet or the
environment variable CURATED_SHEET.

Usage (from anywhere; paths are taken as given):
  python3 -I score_curated.py --sheet SHEET.tsv [--split SPLIT.tsv] RUN.sssom.tsv [RUN.sssom.tsv ...]
  SHEET: the curated sheet as TSV (rows whose first cell starts with "ENA_53:"; columns subject_id = ENA field,
         subject_label, predicate_id, object_id, object_label = BioSchemas property, ...). A row with no predicate
         is a "no mapping" row for that field.
  SPLIT (optional, --split or CURATED_SPLIT): TSV property, field, kind, half (train|heldout); adds per-half columns.
  RUN: the checklist set of one run, direction BioSchemas property -> ENA field (SSSOM/TSV, '#' header lines).

Prints one TSV line per run: found (curated pairs the run also has) / curated pairs, same predicate / found (the
sheet's broadMatch and narrowMatch turned round, because the sheet runs field -> property), and not_in_sheet (run
pairs on the sheet's fields that the sheet does not map; a run pair on a "no mapping" field counts here). With a
split, the same found / same-predicate figures per half follow. Files are data, never executed.
Exit status: 0 ok, 2 usage error (no sheet, unreadable file, a split that does not match the sheet).
"""
import argparse
import csv
import os
import sys

FLIP = {"broadMatch": "narrowMatch", "narrowMatch": "broadMatch"}


def norm(s):
    return " ".join(s.replace("_", " ").lower().split())


def short(p):
    return p.split(":")[-1].strip()


def read_sheet(path):
    """({(property, field): predicate as property -> field}, {fields}) from the curated sheet."""
    pos, fields = {}, set()
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.reader(f, delimiter="\t"):
            if not r or not r[0].startswith("ENA_53:"):
                continue
            r = (r + [""] * 7)[:7]
            field, pred, prop = norm(r[1]), short(r[2]), norm(r[4])
            fields.add(field)
            if pred:
                pos[(prop, field)] = FLIP.get(pred, pred)
    return pos, fields


def read_split(path, pos):
    """{(property, field): half} for the sheet's mapped pairs; SystemExit when a mapped pair has no half."""
    half = {}
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader((l for l in f if not l.startswith("#")), delimiter="\t"):
            half[(norm(r["property"]), norm(r["field"]))] = r["half"].strip()
    missing = [k for k in pos if k not in half]
    if missing:
        raise SystemExit(f"score_curated: split lacks {len(missing)} mapped pair(s) of the sheet, e.g. {missing[0]}")
    return half


def run_pairs(path):
    with open(path, encoding="utf-8") as f:
        lines = [l for l in f if not l.startswith("#")]
    out = {}
    for r in csv.DictReader(lines, delimiter="\t"):
        if "sssom:NoTermFound" in (r.get("subject_id", ""), r.get("object_id", "")):
            continue
        out.setdefault((norm(r["subject_label"]), norm(r["object_label"])), short(r["predicate_id"]))
    return out


def counts(got, ref):
    found = [k for k in ref if k in got]
    same = sum(got[k] == ref[k] for k in found)
    return [f"{len(found)}/{len(ref)}", f"{same}/{len(found)}" if found else "-"]


def score(path, pos, fields, half=None):
    got = run_pairs(path)
    res = counts(got, pos)
    res.append(str(len([k for k in got if k[1] in fields and k not in pos])))
    if half is not None:
        for h in ("train", "heldout"):
            res += counts(got, {k: v for k, v in pos.items() if half[k] == h})
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description="Score SSSOM files against a curated crosswalk sheet.")
    ap.add_argument("runs", nargs="+", help="SSSOM/TSV files (checklist set of a run)")
    ap.add_argument("--sheet", default=os.environ.get("CURATED_SHEET"),
                    help="the curated sheet as TSV (default: $CURATED_SHEET); not in the repository")
    ap.add_argument("--split", default=os.environ.get("CURATED_SPLIT"),
                    help="optional TSV property, field, kind, half (default: $CURATED_SPLIT)")
    a = ap.parse_args(argv)
    if not a.sheet:
        ap.error("no curated sheet: give --sheet PATH or set CURATED_SHEET (the sheet is kept locally, "
                 "not in the repository)")
    for p in [a.sheet] + ([a.split] if a.split else []) + a.runs:
        if not os.path.isfile(p):
            ap.error(f"not a file: {p}")
    pos, fields = read_sheet(a.sheet)
    half = read_split(a.split, pos) if a.split else None
    head = ["run", "found", "same_pred", "not_in_sheet"]
    if half is not None:
        head += ["train_found", "train_same_pred", "heldout_found", "heldout_same_pred"]
    print("\t".join(head))
    for p in a.runs:
        print("\t".join([p] + score(p, pos, fields, half)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
