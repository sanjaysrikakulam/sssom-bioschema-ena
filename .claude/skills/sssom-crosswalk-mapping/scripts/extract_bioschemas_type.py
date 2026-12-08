#!/usr/bin/env python3
"""Extract a source-property inventory from a BioSchemas/schema.org type page + its JSON-LD definitions.

The HTML type page is the roster (which properties, in which "Properties from X" group); the JSON-LD files give
the declared IRIs and ranges. Output columns (inventory contract):
  id, label, category, inherited, declared_iri, html_iri, markup_iri, ranges_jsonld, ranges_html,
  range_conflict, description

CLI:
  extract_bioschemas_type.py --html PAGE.html --jsonld A.jsonld [B.jsonld ...] \
      --prefixes PREFIXES.yaml --own-group BioSample --out inventory.tsv
PREFIXES.yaml maps prefix -> namespace IRI (exact scheme matters).
"""
import argparse, csv, json, re, sys
from html.parser import HTMLParser

COLUMNS = ["id", "label", "category", "inherited", "declared_iri", "html_iri", "markup_iri",
           "ranges_jsonld", "ranges_html", "range_conflict", "description"]
SCHEMA_LINK = re.compile(r"^https?://(pending\.)?schema\.org/([A-Za-z0-9_]+)$")
MARKUP_NS = "http://schema.org/"


class _TableParser(HTMLParser):
    """Collects every table as a list of rows; a row is a list of cells (tag, text, hrefs).

    Row/cell state is kept per table level, so a table nested inside a cell does not clobber the outer row; the
    nested table's text also counts as text of the enclosing cell(s). <br> and block tags (p, li, div) separate words.
    """

    BLOCK = ("br", "p", "li", "div")

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tables, self._stack = [], []     # _stack: one frame {rows, row, cell} per open table
        self._in_a = False

    @property
    def _top(self):
        return self._stack[-1] if self._stack else None

    def _open_cells(self):
        return [f["cell"] for f in self._stack if f["cell"] is not None]

    def handle_starttag(self, tag, attrs):
        top = self._top
        if tag == "table":
            self._stack.append({"rows": [], "row": None, "cell": None})
        elif tag in self.BLOCK:
            for cell in self._open_cells():
                cell["text"].append(" ")
        elif top is None:
            return
        elif tag == "tr":
            top["row"] = []
        elif tag in ("td", "th") and top["row"] is not None:
            top["cell"] = {"tag": tag, "text": [], "hrefs": [], "links": []}
        elif tag == "a" and top["cell"] is not None:
            href = dict(attrs).get("href", "")
            top["cell"]["hrefs"].append(href)
            top["cell"]["links"].append([href, []])
            self._in_a = True

    def handle_endtag(self, tag):
        top = self._top
        if tag == "a":
            self._in_a = False
        elif tag in self.BLOCK:
            for cell in self._open_cells():
                cell["text"].append(" ")
        elif top is None:
            return
        elif tag in ("td", "th") and top["cell"] is not None and top["row"] is not None:
            cell = top["cell"]
            cell["text"] = " ".join("".join(cell["text"]).split())
            for link in cell["links"]:
                link[1] = " ".join("".join(link[1]).split())
            top["row"].append(cell)
            top["cell"] = None
        elif tag == "tr" and top["row"] is not None:
            if top["row"]:
                top["rows"].append(top["row"])
            top["row"] = None
        elif tag == "table":
            self.tables.append(self._stack.pop()["rows"])

    def handle_data(self, data):
        for cell in self._open_cells():
            cell["text"].append(data)
        top = self._top
        if top and top["cell"] is not None and top["cell"]["links"] and self._in_a:
            top["cell"]["links"][-1][1].append(data)


def _group_name(text: str) -> str:
    # "Sample 0.3-DRAFT" -> "Sample"
    return re.sub(r"\s+\d.*$", "", text.strip())


def parse_roster(html: str) -> list:
    """Return [{name, group, html_iri, ranges_html, description}] from the property table of a type page."""
    p = _TableParser()
    p.feed(html)
    table = None
    for t in p.tables:
        if t and [c["text"] for c in t[0]] == ["Property", "Expected Type", "Description"]:
            table = t
            break
    if table is None:
        raise ValueError("no table with header Property / Expected Type / Description")
    out, group = [], None
    for row in table[1:]:
        first = row[0]
        if first["tag"] == "td" and first["text"].startswith("Properties from"):
            if not first["links"]:
                raise ValueError(f"group header without link: {first['text']!r}")
            group = _group_name(first["links"][0][1])
            continue
        if first["tag"] != "th" or not first["text"]:
            continue
        if group is None:
            raise ValueError(f"property row {first['text']!r} before any 'Properties from' header")
        cells = row[1:]
        ranges = []
        for c in cells[:-1]:
            ranges += [label for _, label in c["links"] if label]
        out.append({
            "name": first["text"],
            "group": group,
            "html_iri": first["hrefs"][0] if first["hrefs"] else "",
            "ranges_html": "|".join(ranges),
            "description": cells[-1]["text"] if cells else "",
        })
    return out


def _expand(curie: str, ctx: dict) -> str:
    if ":" in curie:
        pfx, local = curie.split(":", 1)
        if pfx in ctx and isinstance(ctx[pfx], str):
            return ctx[pfx] + local
    return curie


def _as_list(v):
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


def load_declarations(paths: list) -> dict:
    """name -> {declared_iri, ranges_jsonld, declared_in} for every rdf:Property in the given JSON-LD files."""
    decls = {}
    for path in paths:
        with open(path, encoding="utf-8") as fh:
            doc = json.load(fh)
        ctx = doc.get("@context", {})
        for node in _as_list(doc.get("@graph")):
            types = [_expand(t, ctx) for t in _as_list(node.get("@type"))]
            if "http://www.w3.org/1999/02/22-rdf-syntax-ns#Property" not in types:
                continue
            iri = _expand(node["@id"], ctx)
            name = re.split(r"[/#]", iri)[-1]
            ranges = [_expand(r["@id"], ctx) for r in _as_list(node.get("schema:rangeIncludes")) if "@id" in r]
            if name in decls and decls[name]["declared_iri"] != iri:
                raise ValueError(f"{name} declared with two IRIs: {decls[name]['declared_iri']} and {iri}")
            decls[name] = {"declared_iri": iri,
                           "ranges_jsonld": "|".join(re.split(r"[/#]", r)[-1] for r in ranges),
                           "declared_in": path}
    return decls


def contract(iri: str, prefixes: dict) -> str:
    best = None
    for pfx, ns in prefixes.items():
        if iri.startswith(ns) and (best is None or len(ns) > len(prefixes[best])):
            best = pfx
    if best is None:
        raise ValueError(f"no prefix for {iri}")
    return f"{best}:{iri[len(prefixes[best]):]}"


def build_inventory(roster: list, decls: dict, prefixes: dict, own_group: str) -> list:
    rows = []
    for r in roster:
        name = r["name"]
        d = decls.get(name)
        if d:
            ident = contract(d["declared_iri"], prefixes)
        else:
            m = SCHEMA_LINK.match(r["html_iri"] or "")
            if not m:
                raise ValueError(f"{name}: not declared in JSON-LD and no schema.org link on the page")
            ident = contract(MARKUP_NS + m.group(2), prefixes)
        r_json = d["ranges_jsonld"] if d else ""
        conflict = "false"
        if d:
            conflict = "true" if set(filter(None, r["ranges_html"].split("|"))) != set(filter(None, r_json.split("|"))) else "false"
        rows.append({
            "id": ident, "label": name, "category": r["group"],
            "inherited": "false" if r["group"] == own_group else "true",
            "declared_iri": d["declared_iri"] if d else "",
            "html_iri": r["html_iri"], "markup_iri": MARKUP_NS + name,
            "ranges_jsonld": r_json, "ranges_html": r["ranges_html"], "range_conflict": conflict,
            "description": r["description"],
        })
    return rows


def write_tsv(rows: list, out: str, columns=COLUMNS) -> None:
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=columns, delimiter="\t", lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def main(argv=None) -> int:
    import yaml
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--html", required=True)
    ap.add_argument("--jsonld", nargs="*", default=[])
    ap.add_argument("--prefixes", required=True)
    ap.add_argument("--own-group", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    with open(a.html, encoding="utf-8") as fh:
        roster = parse_roster(fh.read())
    with open(a.prefixes, encoding="utf-8") as fh:
        prefixes = yaml.safe_load(fh)
    rows = build_inventory(roster, load_declarations(a.jsonld), prefixes, a.own_group)
    write_tsv(rows, a.out)
    counts = {}
    for r in rows:
        counts[r["category"]] = counts.get(r["category"], 0) + 1
    print(f"{len(rows)} properties {counts} -> {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
