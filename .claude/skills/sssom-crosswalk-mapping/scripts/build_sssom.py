#!/usr/bin/env python3
"""Build an SSSOM/TSV mapping set from a hand-curated table + inventories + a set config.

Curation TSV (tab-separated, no quoting; one row per subject-object pair):
  subject_id  predicate_id  object_id  base_confidence  disposition  combination  value_transformation  comment
  - disposition: direct | conditional | lookup            (positive rows)
                 no-match   (object_id = sssom:NoTermFound: source property has no target)
                 external | gap  (subject_id = sssom:NoTermFound: target must be supplied from outside / unresolved)
  - combination: alone | alternative | joint (positive rows; empty for no-match)
  - value_transformation: source path, conversion, the condition that selects the target field, the joint or
    precedence partner; entries separated by ' || '
  - comment: why the correspondence holds (the curation rationale); for no-match rows the reason
Set config (YAML): sssom_schema, metadata (header slots verbatim), subject_inventory, object_inventory, curation,
  out, inherited_weight, require_subject_coverage, require_object_coverage, justification,
  subject_type (row value for real subjects, e.g. 'rdf property'), predicates (optional),
  promote: {author_id, reviewer_id, review_record}
The builder derives labels/categories from the inventories, applies the weighting rule, computes
mapping_cardinality, appends identity/inheritance notes to comments, sorts deterministically, validates
(conformance + project rules) and only then writes `out`.

CLI: build_sssom.py SET_CONFIG.yaml [--promote]
"""
import argparse, csv, os, sys, tempfile
from decimal import Decimal, InvalidOperation

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sssom_io  # noqa: E402
import validate_sssom as V  # noqa: E402

CUR_COLS = ["subject_id", "predicate_id", "object_id", "base_confidence", "disposition", "combination",
            "value_transformation", "comment"]
POSITIVE = {"direct", "conditional", "lookup"}
OUT_COLS = ["subject_id", "subject_label", "subject_category", "subject_type", "predicate_id", "object_id",
            "object_label", "object_category", "mapping_justification", "confidence", "base_confidence",
            "mapping_cardinality", "disposition", "combination", "value_transformation", "author_id", "reviewer_id",
            "comment"]
ZERO_ORCID = "orcid:0000-0000-0000-0000"


class BuildError(Exception):
    pass


def read_curation(path: str) -> list:
    """[(line_no, row_dict)]; raises BuildError on structural problems."""
    rows, errors = [], []
    with open(path, encoding="utf-8", newline="") as fh:
        lines = fh.read().split("\n")
    header = lines[0].split("\t")
    if header != CUR_COLS:
        raise BuildError(f"{path}: header must be {CUR_COLS}, got {header}")
    for n, line in enumerate(lines[1:], start=2):
        if not line.strip() or line.startswith("#"):
            continue
        if "\r" in line:
            errors.append(f"line {n}: carriage return in value")
        cells = line.split("\t")
        if len(cells) != len(CUR_COLS):
            errors.append(f"line {n}: {len(cells)} cells (tab inside a value?), expected {len(CUR_COLS)}")
            continue
        rows.append((n, {k: v.strip() for k, v in zip(CUR_COLS, cells)}))
    if errors:
        raise BuildError("\n".join(f"{path}: {e}" for e in errors))
    return rows


def _norm_schema(iri: str) -> str:
    for pre in ("https://pending.schema.org/", "http://pending.schema.org/", "https://schema.org/"):
        if iri.startswith(pre):
            return "http://schema.org/" + iri[len(pre):]
    return iri


def identity_note(inv_row: dict, prefixes: dict) -> str:
    pfx, local = inv_row["id"].split(":", 1)
    expanded = prefixes.get(pfx, "") + local
    notes = []
    html = _norm_schema(inv_row.get("html_iri") or "")
    markup = inv_row.get("markup_iri") or ""
    if (html and html != expanded) or (markup and markup != expanded):
        n = f"Identity note: declared as {expanded}"
        if html and html != expanded:
            n += f"; the type page links {inv_row['html_iri']}"
        if markup and markup != expanded:
            n += f"; markup using the schema.org context expands to {markup}"
        notes.append(n + ".")
    if inv_row.get("range_conflict") == "true":
        notes.append(f"Range note: JSON-LD ranges {inv_row.get('ranges_jsonld') or '-'}; "
                     f"type page lists {inv_row.get('ranges_html') or '-'}.")
    return " ".join(notes)


def build(config_path: str, promote: bool = False) -> str:
    cfg = V.load_config(config_path)
    schema = sssom_io.load_schema(cfg["sssom_schema"])
    s_inv = V.read_inventory(cfg["subject_inventory"])
    o_inv = V.read_inventory(cfg["object_inventory"])
    s_order = {k: i for i, k in enumerate(s_inv)}
    o_order = {k: i for i, k in enumerate(o_inv)}
    cat_order = {}
    for r in s_inv.values():
        cat_order.setdefault(r["category"], len(cat_order))
    meta = dict(cfg["metadata"])
    prefixes = dict(sssom_io.BUILTIN_PREFIXES)
    prefixes.update(meta.get("curie_map") or {})
    weight = cfg.get("inherited_weight", 1)
    justification = cfg.get("justification", "semapv:UnspecifiedMatching")
    author = reviewer = []
    if promote:
        pr = cfg.get("promote") or {}
        a, r, rec = pr.get("author_id"), pr.get("reviewer_id"), pr.get("review_record")
        if not a or not r or ZERO_ORCID in (a, r):
            raise BuildError("--promote needs promote.author_id and promote.reviewer_id (real ORCID CURIEs)")
        if not rec or not os.path.exists(rec):
            raise BuildError("--promote needs promote.review_record pointing to an existing review record")
        with open(rec, encoding="utf-8") as fh:
            txt = fh.read()
        for ident in (a, r):
            if ident.split(":", 1)[-1] not in txt:
                raise BuildError(f"review record does not name {ident}")
        justification = "semapv:ManualMappingCuration"
        author, reviewer = [a], [r]

    errors = []
    cur = read_curation(cfg["curation"])
    seen, mapped, unmapped = {}, set(), set()
    for n, c in cur:
        s, o, d = c["subject_id"], c["object_id"], c["disposition"]
        if (s, o) in seen:
            errors.append(f"line {n}: pair ({s}, {o}) already curated on line {seen[(s, o)]}")
        seen[(s, o)] = n
        if s == V.SENTINEL and o == V.SENTINEL:
            errors.append(f"line {n}: both sides NoTermFound")
            continue
        if s != V.SENTINEL and s not in s_inv:
            errors.append(f"line {n}: subject {s} not in subject inventory")
        if o != V.SENTINEL and o not in o_inv:
            errors.append(f"line {n}: object {o} not in object inventory")
        if o == V.SENTINEL:
            if d != "no-match":
                errors.append(f"line {n}: unmapped subject needs disposition no-match, got {d!r}")
            unmapped.add(s)
        elif s == V.SENTINEL:
            if d not in ("external", "gap"):
                errors.append(f"line {n}: unmapped object needs disposition external|gap, got {d!r}")
            unmapped.add(o)
        else:
            if d not in POSITIVE:
                errors.append(f"line {n}: positive row needs disposition {sorted(POSITIVE)}, got {d!r}")
            if c["combination"] not in ("alone", "alternative", "joint"):
                errors.append(f"line {n}: combination must be alone|alternative|joint")
            try:
                bc = Decimal(c["base_confidence"])
                ok = bc.is_finite() and Decimal("0.5") <= bc <= 1
            except InvalidOperation:
                ok = False
            if not ok:
                errors.append(f"line {n}: base_confidence {c['base_confidence']!r} must be a number in [0.5, 1] "
                              f"(decimal point, not comma; below 0.5 is not asserted)")
            mapped.update([s, o])
        if V.is_no_match(c):
            if c["predicate_id"] != "skos:exactMatch":
                errors.append(f"line {n}: no-match rows use skos:exactMatch")
            if c["base_confidence"] or c["combination"]:
                errors.append(f"line {n}: no-match rows have empty base_confidence and combination")
            if not c["comment"]:
                errors.append(f"line {n}: no-match rows need a reason in comment")
    for e in sorted(mapped & unmapped):
        errors.append(f"{e} is both mapped and marked no-match")
    if cfg.get("require_subject_coverage"):
        errors += [f"undecided source entity {e} (add a mapping or a no-match row)" for e in s_inv if e not in mapped | unmapped]
    if cfg.get("require_object_coverage"):
        errors += [f"undecided target entity {e} (add a mapping or an external/gap row)" for e in o_inv if e not in mapped | unmapped]
    if errors:
        raise BuildError(f"{cfg['curation']}:\n  " + "\n  ".join(errors))

    card = V.cardinalities([(c["subject_id"], c["object_id"]) for _, c in cur if not V.is_no_match(c)])
    rows = []
    for _, c in cur:
        s, o = c["subject_id"], c["object_id"]
        si, oi = s_inv.get(s), o_inv.get(o)
        inherited = bool(si and si.get("inherited") == "true")
        notes = [c["comment"]] if c["comment"] else []
        if si:
            idn = identity_note(si, prefixes)
            if idn:
                notes.append(idn)
        row = {
            "subject_id": s, "subject_label": si["label"] if si else "",
            "subject_category": si["category"] if si else "",
            "subject_type": cfg.get("subject_type", "") if si else "",
            "predicate_id": c["predicate_id"], "object_id": o,
            "object_label": oi["label"] if oi else "", "object_category": oi["category"] if oi else "",
            "mapping_justification": justification,
            "author_id": author, "reviewer_id": reviewer,
        }
        if V.is_no_match(c):
            row.update(confidence="", base_confidence="", value_transformation="", combination="",
                       disposition=c["disposition"], mapping_cardinality="1:0" if o == V.SENTINEL else "0:1")
        else:
            row.update(confidence=V.weighted_confidence(c["base_confidence"], inherited, weight),
                       base_confidence=c["base_confidence"],
                       value_transformation=" ; ".join(t.strip() for t in c["value_transformation"].split("||") if t.strip()),
                       disposition=c["disposition"], combination=c["combination"],
                       mapping_cardinality=card[(s, o)])
            if inherited and Decimal(str(weight)) != 1:
                notes.append(f"Inherited from {si['category']}: confidence = base_confidence x {weight}.")
        row["comment"] = " ".join(notes)
        rows.append(row)

    def key(r):
        if r["subject_id"] == V.SENTINEL:
            return (1, 0, 0, o_order.get(r["object_id"], 0), "")
        si = s_inv[r["subject_id"]]
        return (0, cat_order[si["category"]], s_order[r["subject_id"]],
                o_order.get(r["object_id"], len(o_order)), r["object_id"])
    rows.sort(key=key)

    out = cfg["out"]
    tmp = tempfile.NamedTemporaryFile("w", delete=False, suffix=".sssom.tsv", dir=os.path.dirname(out) or ".")
    tmp.close()
    try:
        sssom_io.write_sssom(tmp.name, meta, rows, OUT_COLS, schema)
        doc = sssom_io.read_sssom(tmp.name, schema)
        issues = V.validate_conformance(doc, schema)
        issues += V.validate_project(doc, V.rules_from_config(cfg, justification), {"subject": s_inv, "object": o_inv})
        errs = [i for i in issues if i.level == "error"]
        for i in issues:
            print(i, file=sys.stderr)
        if errs:
            raise BuildError(f"built set fails validation ({len(errs)} errors); {out} not written")
        umask = os.umask(0)
        os.umask(umask)
        os.chmod(tmp.name, 0o666 & ~umask)
        os.replace(tmp.name, out)
    finally:
        if os.path.exists(tmp.name):
            os.remove(tmp.name)
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("config")
    ap.add_argument("--promote", action="store_true")
    a = ap.parse_args(argv)
    try:
        out = build(a.config, a.promote)
    except BuildError as e:
        print(f"BUILD FAILED: {e}", file=sys.stderr)
        return 1
    with open(out, encoding="utf-8") as fh:
        n = sum(1 for line in fh if line and not line.startswith("#")) - 1
    print(f"built {out} ({n} rows)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
