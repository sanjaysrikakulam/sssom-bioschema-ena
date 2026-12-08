#!/usr/bin/env python3
"""SSSOM/TSV reading and writing driven by the pinned SSSOM LinkML schema (e.g. 1.0.0).

- load_schema(path) -> Schema      slot ranges, required slots, multivalued, propagatable, enums, patterns
- read_sssom(path, schema) -> SSSOMDoc   meta (YAML from leading '#' lines), columns, rows (lists for
                                         multivalued slots), raw cells with file line numbers, problems
- write_sssom(path, meta, rows, columns, schema)  '#'-prefixed YAML + TSV; lists joined with '|'
Only the embedded-metadata TSV variant is supported.
"""
import csv, io
from dataclasses import dataclass, field

import yaml

BUILTIN_PREFIXES = {
    "owl": "http://www.w3.org/2002/07/owl#",
    "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
    "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "semapv": "https://w3id.org/semapv/vocab/",
    "sssom": "https://w3id.org/sssom/",
}


@dataclass
class Issue:
    level: str          # "error" | "warning"
    code: str
    line: int | None
    msg: str

    def __str__(self):
        where = f"line {self.line}: " if self.line else ""
        return f"{self.level.upper()} [{self.code}] {where}{self.msg}"


@dataclass
class Schema:
    slots: dict                     # slot name -> schema slot dict
    set_slots: list
    row_slots: list
    required_set: set
    required_row: set
    multivalued: set
    propagatable: set
    enums: dict                     # slot -> permissible values
    patterns: dict                  # slot -> regex
    ranges: dict                    # slot -> range name


@dataclass
class SSSOMDoc:
    meta: dict
    columns: list
    rows: list
    raw: list = field(default_factory=list)       # [(line_no, cells)]
    problems: list = field(default_factory=list)


def load_schema(path: str) -> Schema:
    with open(path, encoding="utf-8") as fh:
        s = yaml.safe_load(fh)
    slots = s["slots"]
    cls = s["classes"]
    set_slots = list(cls["mapping set"]["slots"])
    row_slots = list(cls["mapping"]["slots"])
    required_set = {n for n in set_slots if slots.get(n, {}).get("required")}
    required_set |= {n for n, u in (cls["mapping set"].get("slot_usage") or {}).items() if u.get("required")}
    required_row = {n for n in row_slots if slots.get(n, {}).get("required")}
    multivalued = {n for n, v in slots.items() if v.get("multivalued")}
    propagatable = {n for n, v in slots.items() if "Propagatable" in str(v.get("instantiates", ""))}
    enums = {}
    for n, v in slots.items():
        rng = v.get("range", "")
        if rng in s.get("enums", {}):
            enums[n] = list(s["enums"][rng]["permissible_values"])
    patterns = {n: v["pattern"] for n, v in slots.items() if v.get("pattern")}
    ranges = {n: v.get("range", "string") for n, v in slots.items()}
    return Schema(slots, set_slots, row_slots, required_set, required_row, multivalued, propagatable,
                  enums, patterns, ranges)


def read_sssom(path: str, schema: Schema) -> SSSOMDoc:
    with open(path, encoding="utf-8", newline="") as fh:
        text = fh.read()
    lines = text.split("\n")
    header = []
    i = 0
    while i < len(lines) and lines[i].startswith("#"):
        header.append(lines[i][1:])
        i += 1
    problems = []
    try:
        meta = yaml.safe_load("\n".join(header)) or {}
    except (yaml.YAMLError, ValueError) as e:     # ValueError: impossible unquoted date such as 2026-02-31
        meta = {}
        problems.append(Issue("error", "bad_yaml", None, f"metadata block is not valid YAML: {e}"))
    if not isinstance(meta, dict):
        problems.append(Issue("error", "bad_yaml", None, "metadata block is not a mapping"))
        meta = {}
    body = "\n".join(lines[i:])
    reader = csv.reader(io.StringIO(body), delimiter="\t")
    first_line = i + 1
    columns, rows, raw = [], [], []
    try:
        columns = next(reader)
    except StopIteration:
        problems.append(Issue("error", "no_table", None, "no mapping table"))
        return SSSOMDoc(meta, [], [], [], problems)
    seen = set()
    for c in columns:
        if c in seen:
            problems.append(Issue("error", "duplicate_column", first_line, f"column {c!r} appears twice"))
        seen.add(c)
    prev = reader.line_num
    for cells in reader:
        line_no = first_line + prev  # physical line where this record starts
        prev = reader.line_num
        if not cells or (len(cells) == 1 and cells[0] == ""):
            continue
        if len(cells) != len(columns):
            problems.append(Issue("error", "row_width", line_no,
                                  f"{len(cells)} cells, header has {len(columns)}"))
        raw.append((line_no, cells))
        row = {}
        for col, val in zip(columns, cells):
            if col in row:
                continue
            if col in schema.multivalued and col in schema.row_slots:
                row[col] = [v for v in val.split("|") if v != ""] if val else []
            else:
                row[col] = val
        rows.append(row)
    return SSSOMDoc(meta, columns, rows, raw, problems)


def _cell(value) -> str:
    if value is None:
        return ""
    if isinstance(value, (list, tuple)):
        for v in value:
            if "|" in str(v):
                raise ValueError(f"list item contains '|': {v!r}")
        value = "|".join(str(v) for v in value)
    value = str(value)
    if any(ch in value for ch in "\t\r\n"):
        raise ValueError(f"value contains tab or line break: {value!r}")
    return value


def write_sssom(path: str, meta: dict, rows: list, columns: list, schema: Schema) -> None:
    out = io.StringIO()
    y = yaml.safe_dump(meta, sort_keys=False, allow_unicode=True, width=10000, default_flow_style=False)
    for line in y.rstrip("\n").split("\n"):
        out.write("#" + line + "\n")
    w = csv.writer(out, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
    w.writerow(columns)
    for r in rows:
        w.writerow([_cell(r.get(c)) for c in columns])
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(out.getvalue())
