#!/usr/bin/env python3
"""Extract a target-field inventory from an ENA sample checklist XML (e.g. ERC000053).

Columns: id, label, category, inherited, requirement, multiplicity, units, regex, n_values, description
  id = <prefix>:<FIELD/NAME>; label = <FIELD/LABEL> (the attribute TAG used in an ENA submission);
  category = <FIELD_GROUP/NAME>; units pipe-joined; n_values = size of a TEXT_CHOICE_FIELD value list.
CLI: extract_ena_checklist.py --xml ERC000053.xml --prefix ERC000053 --out target_fields.tsv
"""
import argparse, csv, sys
import xml.etree.ElementTree as ET

COLUMNS = ["id", "label", "category", "inherited", "requirement", "multiplicity", "units", "regex",
           "n_values", "description"]


def _text(el, path):
    return " ".join((el.findtext(path) or "").split())


def parse_checklist(xml_path: str, prefix: str) -> list:
    root = ET.parse(xml_path).getroot()
    rows = []
    for group in root.iter("FIELD_GROUP"):
        gname = _text(group, "NAME")
        for f in group.findall("FIELD"):
            ftype = f.find("FIELD_TYPE")
            kind = list(ftype)[0] if ftype is not None and len(ftype) else None
            rows.append({
                "id": f"{prefix}:{_text(f, 'NAME')}",
                "label": _text(f, "LABEL"),
                "category": gname,
                "inherited": "false",
                "requirement": _text(f, "MANDATORY"),
                "multiplicity": _text(f, "MULTIPLICITY"),
                "units": "|".join(u.text.strip() for u in f.iter("UNIT") if u.text),
                "regex": (kind.findtext("REGEX_VALUE") or "") if kind is not None else "",
                "n_values": str(len(list(f.iter("TEXT_VALUE")))) if kind is not None and kind.tag == "TEXT_CHOICE_FIELD" else "",
                "description": _text(f, "DESCRIPTION"),
            })
    ids = [r["id"] for r in rows]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate field names in checklist")
    return rows


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--xml", required=True); ap.add_argument("--prefix", required=True); ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    rows = parse_checklist(a.xml, a.prefix)
    with open(a.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS, delimiter="\t", lineterminator="\n")
        w.writeheader(); w.writerows(rows)
    req = {}
    for r in rows:
        req[r["requirement"]] = req.get(r["requirement"], 0) + 1
    print(f"{len(rows)} fields {req} -> {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
