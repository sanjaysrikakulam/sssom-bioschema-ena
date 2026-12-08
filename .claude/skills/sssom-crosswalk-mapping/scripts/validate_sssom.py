#!/usr/bin/env python3
"""Validate an SSSOM/TSV file.

Two layers, reported separately:
  conformance  SSSOM rules taken from the pinned schema (required slots, ranges, CURIE prefixes, enums,
               justification pattern, confidence range, propagation conflicts, extension slots)
  project      rules of this crosswalk method (allowed predicates, one row per pair, weighting, cardinality,
               coverage of the inventories, labels, shape of no-match rows, placeholders)

CLI:
  validate_sssom.py FILE --schema sssom_schema.yaml                 conformance only
  validate_sssom.py FILE --config set_config.yaml                   conformance + project (schema from config)
Exit code 1 if any error.
"""
import argparse, csv, datetime, os, re, sys
from decimal import Decimal, ROUND_HALF_UP, InvalidOperation

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sssom_io  # noqa: E402
from sssom_io import Issue, BUILTIN_PREFIXES  # noqa: E402

SENTINEL = "sssom:NoTermFound"
CURIE_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_.-]*):(\S*)$")
URI_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*://\S+$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
DOUBLE_RE = re.compile(r"^[+-]?(\d+(\.\d*)?|\.\d+)([eE][+-]?\d+)?$")   # xsd:double lexical form, finite only
DEFAULT_PREDICATES = ["skos:exactMatch", "skos:closeMatch", "skos:narrowMatch", "skos:broadMatch",
                      "skos:relatedMatch"]


# ---------------------------------------------------------------- shared rules (used by the builder too)
def weighted_confidence(base: str, inherited: bool, weight) -> str:
    """confidence = base x weight (inherited) rounded half-up to 3 decimals, else base; returned as text."""
    b = Decimal(str(base))
    v = (b * Decimal(str(weight))).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP) if inherited else b
    s = f"{v:f}"
    return s.rstrip("0").rstrip(".") if "." in s else s


def cardinalities(pairs: list) -> dict:
    """{(s, o): 'x:y'} from distinct positive (subject, object) pairs (no sentinels)."""
    objs, subs = {}, {}
    for s, o in set(pairs):
        objs.setdefault(s, set()).add(o)
        subs.setdefault(o, set()).add(s)
    return {(s, o): ("1" if len(subs[o]) == 1 else "n") + ":" + ("1" if len(objs[s]) == 1 else "n")
            for s, o in set(pairs)}


def is_no_match(row) -> bool:
    return row.get("subject_id") == SENTINEL or row.get("object_id") == SENTINEL


# ---------------------------------------------------------------- conformance
def _check_ref(value, prefixes, slot, line, issues):
    value = "" if value is None else str(value)
    m = CURIE_RE.match(value)
    if not m or "://" in value:
        issues.append(Issue("error", "not_curie", line, f"{slot}: {value!r} is not a CURIE"))
    elif m.group(1) not in prefixes:
        issues.append(Issue("error", "unknown_prefix", line, f"{slot}: prefix {m.group(1)!r} not in curie_map"))


def _check_value(slot, value, schema, prefixes, line, issues):
    rng = schema.ranges.get(slot, "string")
    if rng == "EntityReference":
        _check_ref(value, prefixes, slot, line, issues)
    elif rng == "uri":
        if not URI_RE.match(value):
            issues.append(Issue("error", "uri_slot_not_uri", line, f"{slot}: {value!r} is not a full URI"))
    elif rng == "double":
        if not DOUBLE_RE.match(value):
            issues.append(Issue("error", "not_double", line, f"{slot}: {value!r} is not a finite number"))
            return
        if slot in ("confidence", "similarity_score") and not 0 <= float(value) <= 1:
            issues.append(Issue("error", "confidence_range", line, f"{slot}: {value} outside [0,1]"))
    elif rng == "date":
        if not _is_date(str(value)):
            issues.append(Issue("error", "bad_date", line, f"{slot}: {value!r} is not a calendar date YYYY-MM-DD"))
    if slot in schema.enums and value not in schema.enums[slot]:
        issues.append(Issue("error", "bad_enum", line, f"{slot}: {value!r} not in {schema.enums[slot]}"))
    if slot in schema.patterns and not re.match(schema.patterns[slot], value):
        code = "bad_justification" if slot == "mapping_justification" else "bad_pattern"
        issues.append(Issue("error", code, line, f"{slot}: {value!r} does not match {schema.patterns[slot]}"))


def _is_date(value: str) -> bool:
    if not DATE_RE.match(value):
        return False
    try:
        datetime.date.fromisoformat(value)
    except ValueError:
        return False
    return True


def validate_conformance(doc, schema) -> list:
    issues = list(doc.problems)
    meta = doc.meta
    cmap = meta.get("curie_map") or {}
    if not isinstance(cmap, dict):
        issues.append(Issue("error", "bad_header_shape", None, "curie_map must be a mapping prefix -> namespace"))
        cmap = {}
    ext_defs = meta.get("extension_definitions") or []
    if not isinstance(ext_defs, list):
        issues.append(Issue("error", "bad_header_shape", None, "extension_definitions must be a list of mappings"))
        ext_defs = []
    prefixes = dict(BUILTIN_PREFIXES)
    for p, ns in cmap.items():
        if p in BUILTIN_PREFIXES and ns != BUILTIN_PREFIXES[p]:
            issues.append(Issue("error", "builtin_prefix_redefined", None, f"{p} redefined as {ns}"))
        prefixes[p] = ns
    for slot in sorted(schema.required_set):
        if slot in schema.set_slots and slot != "mapping_registry_id" and not meta.get(slot):
            issues.append(Issue("error", "missing_required", None, f"mapping set slot {slot!r} missing"))
    ext = {}
    for d in ext_defs:
        if not isinstance(d, dict):
            issues.append(Issue("error", "bad_header_shape", None,
                                f"extension_definitions entry {d!r} must be a mapping with slot_name/property/type_hint"))
            continue
        name = d.get("slot_name")
        if not isinstance(name, str) or not name:
            issues.append(Issue("error", "bad_header_shape", None, f"extension_definitions entry {d!r} needs a slot_name"))
            continue
        if name in schema.set_slots or name in schema.row_slots:
            issues.append(Issue("error", "extension_shadows_slot", None,
                                f"extension slot_name {name!r} is a standard SSSOM slot"))
            continue
        ext[name] = d
        for k in ("property", "type_hint"):
            if d.get(k):
                _check_ref(d[k], prefixes, f"extension_definitions.{name}.{k}", None, issues)
            elif k == "property":
                issues.append(Issue("error", "extension_not_curie", None, f"extension {name}: property missing"))
        if d.get("property") and "://" in str(d["property"]):
            issues.append(Issue("error", "extension_not_curie", None, f"extension {name}: property must be a CURIE"))
    for slot, value in meta.items():
        if slot in ("curie_map", "extension_definitions") or slot in ext:
            continue
        if slot not in schema.set_slots:
            issues.append(Issue("error", "unknown_set_slot", None, f"{slot!r} is not a mapping set slot"))
            continue
        if isinstance(value, dict):
            issues.append(Issue("error", "bad_header_shape", None, f"{slot}: a mapping is not a slot value: {value!r}"))
            continue
        if isinstance(value, list) and slot not in schema.multivalued:
            issues.append(Issue("error", "not_multivalued", None, f"{slot}: single-valued slot given a list: {value!r}"))
            continue
        for v in (value if isinstance(value, list) else [value]):
            _check_value(slot, str(v), schema, prefixes, None, issues)
    for c in doc.columns:
        if c not in schema.row_slots and c not in ext:
            issues.append(Issue("error", "undeclared_column", None, f"column {c!r} is neither an SSSOM slot nor a declared extension"))
    for slot in schema.propagatable:
        if meta.get(slot) not in (None, "") and slot in doc.columns and any(r.get(slot) for r in doc.rows):
            issues.append(Issue("error", "propagation_conflict", None,
                                f"{slot} set in the header and in rows (header value would not propagate)"))
    for (line, _), row in zip(doc.raw, doc.rows):
        for slot in schema.required_row:
            if not row.get(slot):
                issues.append(Issue("error", "missing_required", line, f"{slot} empty"))
        eff_s_type = row.get("subject_type") or meta.get("subject_type") or ""
        eff_o_type = row.get("object_type") or meta.get("object_type") or ""
        if eff_s_type != "rdfs literal" and not row.get("subject_id"):
            issues.append(Issue("error", "missing_row_value", line, "subject_id empty"))
        if eff_o_type != "rdfs literal" and not row.get("object_id"):
            issues.append(Issue("error", "missing_row_value", line, "object_id empty"))
        for slot, value in row.items():
            if slot in ext:
                if value and ext[slot].get("type_hint") == "xsd:double" and not DOUBLE_RE.match(value):
                    issues.append(Issue("error", "not_double", line, f"{slot}: {value!r} is not a number"))
                continue
            if slot not in schema.row_slots:
                continue
            for v in (value if isinstance(value, list) else ([value] if value else [])):
                _check_value(slot, v, schema, prefixes, line, issues)
    return issues


# ---------------------------------------------------------------- project rules
def validate_project(doc, rules: dict, inventories: dict | None = None) -> list:
    issues = []
    preds = set(rules.get("predicates") or DEFAULT_PREDICATES)
    weight = rules.get("inherited_weight", 1)
    justification = rules.get("justification")
    s_inv = (inventories or {}).get("subject") or {}
    o_inv = (inventories or {}).get("object") or {}
    seen_pairs = {}
    positive_pairs = []
    mapped, unmapped = set(), set()
    for (line, _), r in zip(doc.raw, doc.rows):
        s, o, p = r.get("subject_id", ""), r.get("object_id", ""), r.get("predicate_id", "")
        if p not in preds:
            issues.append(Issue("error", "predicate_not_allowed", line, f"{p!r} not in {sorted(preds)}"))
        if justification and r.get("mapping_justification") != justification:
            issues.append(Issue("error", "justification_mismatch", line,
                                f"{r.get('mapping_justification')!r} != configured {justification!r}"))
        if (s, o) in seen_pairs:
            issues.append(Issue("error", "duplicate_pair", line, f"({s}, {o}) already on line {seen_pairs[(s, o)]}"))
        seen_pairs[(s, o)] = line
        if is_no_match(r):
            if s == SENTINEL and o == SENTINEL:
                issues.append(Issue("error", "no_match_malformed", line, "both sides are NoTermFound"))
            if p != "skos:exactMatch":
                issues.append(Issue("error", "no_match_malformed", line, "no-match rows must use skos:exactMatch"))
            if r.get("confidence") or r.get("base_confidence"):
                issues.append(Issue("error", "confidence_on_no_match", line, "no-match rows carry no confidence"))
            if not r.get("comment"):
                issues.append(Issue("error", "no_match_malformed", line, "no-match row needs a reason in comment"))
            exp = "1:0" if o == SENTINEL else "0:1"
            if r.get("mapping_cardinality") and r["mapping_cardinality"] != exp:
                issues.append(Issue("error", "cardinality_mismatch", line, f"expected {exp}"))
            unmapped.add(s if o == SENTINEL else o)
            if s != SENTINEL and s_inv and s not in s_inv:
                issues.append(Issue("error", "unknown_id", line, f"subject {s} not in inventory"))
            if o != SENTINEL and o_inv and o not in o_inv:
                issues.append(Issue("error", "unknown_id", line, f"object {o} not in inventory"))
            continue
        positive_pairs.append((s, o))
        mapped.update([s, o])
        if not (r.get("value_transformation") or r.get("curation_rule_text")) or not r.get("comment"):
            issues.append(Issue("error", "positive_missing_rule", line,
                                "positive rows need value_transformation (or curation_rule_text) and comment"))
        base = r.get("base_confidence", "")
        try:
            bd = Decimal(base)
            if not Decimal("0.5") <= bd <= 1:
                issues.append(Issue("error", "base_below_threshold", line, f"base_confidence {base} outside [0.5, 1]"))
        except (InvalidOperation, TypeError):
            issues.append(Issue("error", "base_missing", line, f"base_confidence {base!r} not a number"))
            bd = None
        if s_inv and s not in s_inv:
            issues.append(Issue("error", "unknown_id", line, f"subject {s} not in inventory"))
        if o_inv and o not in o_inv:
            issues.append(Issue("error", "unknown_id", line, f"object {o} not in inventory"))
        if bd is not None and s in s_inv:
            exp = weighted_confidence(base, s_inv[s].get("inherited") == "true", weight)
            try:
                if Decimal(r.get("confidence") or "nan") != Decimal(exp):
                    issues.append(Issue("error", "weighting_mismatch", line, f"confidence {r.get('confidence')} != expected {exp}"))
            except InvalidOperation:
                issues.append(Issue("error", "weighting_mismatch", line, f"confidence {r.get('confidence')!r} not a number"))
    card = cardinalities(positive_pairs)
    for (line, _), r in zip(doc.raw, doc.rows):
        if is_no_match(r):
            continue
        exp = card.get((r.get("subject_id"), r.get("object_id")))
        if exp and r.get("mapping_cardinality") != exp:
            issues.append(Issue("error", "cardinality_mismatch", line, f"{r.get('mapping_cardinality')!r} != computed {exp}"))
        for side, inv in (("subject", s_inv), ("object", o_inv)):
            i = r.get(f"{side}_id")
            if inv and i in inv and r.get(f"{side}_label") and r[f"{side}_label"] != inv[i]["label"]:
                issues.append(Issue("error", "label_mismatch", line, f"{side}_label {r[f'{side}_label']!r} != {inv[i]['label']!r}"))
    for e in sorted(mapped & unmapped):
        issues.append(Issue("error", "mapped_and_no_match", None, f"{e} is both mapped and marked no-match"))
    if rules.get("require_subject_coverage") and s_inv:
        for e in s_inv:
            if e not in mapped and e not in unmapped:
                issues.append(Issue("error", "uncovered_entity", None, f"source {e} has no row"))
    if rules.get("require_object_coverage") and o_inv:
        for e in o_inv:
            if e not in mapped and e not in unmapped:
                issues.append(Issue("error", "uncovered_entity", None, f"target {e} has no row"))
    for k, v in doc.meta.items():
        if "TODO" in str(v):
            issues.append(Issue("warning", "todo_placeholder", None, f"metadata {k} contains TODO"))
    issues += fair_minimum_metadata(doc)
    return issues


# RDA FAIR Mappings WG recommendation T-Rec 2.1 (minimum SSSOM metadata); each element is satisfied by any of
# the listed slots, at set level or on every row. https://mapping-commons.github.io/rda-fair-mappings/recommendation/
FAIR_MIN = {
    "author": ["author_id", "author_label"],
    "creator": ["creator_id", "creator_label"],
    "reviewer": ["reviewer_id", "reviewer_label"],
    "date": ["publication_date", "mapping_date"],
    "license": ["license"],
    "source/target ids": ["subject_source", "object_source"],
    "method": ["mapping_justification"],
    "software": ["mapping_tool_id", "mapping_tool", "mapping_tool_version"],
    "labels": ["subject_label", "object_label"],
    "predicate": ["predicate_id", "predicate_label"],
    "accuracy": ["confidence", "similarity_score"],
    "version": ["mapping_set_version"],
    "source/target versions": ["subject_source_version", "object_source_version"],
}


def fair_minimum_metadata(doc) -> list:
    """Warnings for T-Rec 2.1 elements that are neither in the header nor filled on every applicable row."""
    out = []
    rows = [r for r in doc.rows if not is_no_match(r)] or doc.rows
    for element, slots in FAIR_MIN.items():
        ok = any(doc.meta.get(s) not in (None, "", []) for s in slots) or any(
            rows and all(r.get(s) not in (None, "", []) for r in rows) for s in slots)
        if not ok:
            out.append(Issue("warning", "fair_min_metadata", None,
                             f"RDA T-Rec 2.1 element '{element}' missing (any of {slots})"))
    return out


# ---------------------------------------------------------------- config helpers
def read_inventory(path: str) -> dict:
    with open(path, encoding="utf-8", newline="") as fh:
        return {r["id"]: r for r in csv.DictReader(fh, delimiter="\t")}


def load_config(config_path: str) -> dict:
    import yaml
    with open(config_path, encoding="utf-8") as fh:
        cfg = yaml.safe_load(fh)
    base = os.path.dirname(os.path.abspath(config_path))
    for k in ("sssom_schema", "subject_inventory", "object_inventory", "curation", "out"):
        if cfg.get(k) and not os.path.isabs(cfg[k]):
            cfg[k] = os.path.normpath(os.path.join(base, cfg[k]))
    if (cfg.get("promote") or {}).get("review_record") and not os.path.isabs(cfg["promote"]["review_record"]):
        cfg["promote"]["review_record"] = os.path.normpath(os.path.join(base, cfg["promote"]["review_record"]))
    return cfg


def rules_from_config(cfg: dict, justification=None) -> dict:
    return {"predicates": cfg.get("predicates") or DEFAULT_PREDICATES,
            "inherited_weight": cfg.get("inherited_weight", 1),
            "require_subject_coverage": cfg.get("require_subject_coverage", False),
            "require_object_coverage": cfg.get("require_object_coverage", False),
            "justification": justification or cfg.get("justification")}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--schema")
    ap.add_argument("--config")
    a = ap.parse_args(argv)
    cfg = load_config(a.config) if a.config else None
    schema_path = a.schema or (cfg or {}).get("sssom_schema")
    if not schema_path:
        ap.error("--schema or --config with sssom_schema required")
    schema = sssom_io.load_schema(schema_path)
    doc = sssom_io.read_sssom(a.file, schema)
    issues = validate_conformance(doc, schema)
    n_conf = len([i for i in issues if i.level == "error"])
    if cfg:
        inv = {"subject": read_inventory(cfg["subject_inventory"]), "object": read_inventory(cfg["object_inventory"])}
        just = doc.rows[0].get("mapping_justification") if doc.rows else None
        issues += validate_project(doc, rules_from_config(cfg, justification=just), inv)
    for i in issues:
        print(i)
    errors = [i for i in issues if i.level == "error"]
    print(f"{a.file}: {len(doc.rows)} rows; conformance errors {n_conf}; total errors {len(errors)}; "
          f"warnings {len(issues) - len(errors)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
