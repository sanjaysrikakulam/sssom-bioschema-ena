"""Build source and target inventories (stdlib only).

Usage: python3 -I extract_inventories.py INPUT_DIR OUTPUT_DIR

Source: BioSchemas BioSample 0.2-DRAFT type page (HTML spec table) + its JSON-LD,
        plus the Sample 0.3-DRAFT JSON-LD it inherits from.
Target: ENA checklist ERC000011 XML.
Inputs are only parsed as data.
"""
import csv, hashlib, html.parser, json, os, re, sys
import xml.etree.ElementTree as ET

IN_SCOPE = ["scientificName", "sex", "developmentalStage", "anatomicalStructure",
            "dateCollected", "collector", "locationOfOrigin", "environmentalSystem",
            "identifier", "name"]
BSD = "bioschemastypesdrafts"


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


class SpecTable(html.parser.HTMLParser):
    """Collect rows of the bioschemas_properties table: (section, property, href, expected types, description)."""

    def __init__(self):
        super().__init__()
        self.in_table = False; self.depth = 0; self.row = None; self.cell = None
        self.section = ""; self.rows = []; self.skip = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "table" and "bioschemas_properties" in (a.get("class") or ""):
            self.in_table = True
        if not self.in_table:
            return
        if tag in ("script", "style"):
            self.skip += 1
        if tag == "tr":
            self.row = {"cells": [], "hrefs": []}
        elif tag in ("td", "th") and self.row is not None:
            self.cell = []
            self.row["cells"].append(self.cell)
            self.row["hrefs"].append([])
        elif tag == "a" and self.row is not None and self.row["hrefs"]:
            self.row["hrefs"][-1].append(a.get("href", ""))

    def handle_endtag(self, tag):
        if not self.in_table:
            return
        if tag in ("script", "style"):
            self.skip -= 1
        if tag == "tr" and self.row is not None:
            cells = [re.sub(r"\s+", " ", "".join(c)).strip() for c in self.row["cells"]]
            if len(cells) == 1 or (cells and cells[0].startswith("Properties from")):
                self.section = cells[0]
            elif len(cells) >= 3:
                self.rows.append({"section": self.section, "property": cells[0],
                                  "href": (self.row["hrefs"][0] or [""])[0],
                                  "types": cells[1], "description": cells[2],
                                  "type_names": {h.rstrip("/").split("/types/")[-1].split("/")[0] if "/types/" in h
                                                 else h.rstrip("/").rsplit("/", 1)[-1] for h in self.row["hrefs"][1]}})
            self.row = None
        if tag == "table":
            self.in_table = False

    def handle_data(self, data):
        if self.in_table and self.cell is not None and not self.skip:
            self.cell.append(data)


def jsonld_props(path):
    d = json.load(open(path, encoding="utf-8"))
    ns = d["@context"][BSD]
    out = {}
    for g in d["@graph"]:
        if g.get("@type") != "rdf:Property":
            continue
        rng = g.get("schema:rangeIncludes", [])
        rng = rng if isinstance(rng, list) else [rng]
        out[g["rdfs:label"]] = {"curie": g["@id"], "ns": ns, "comment": g.get("rdfs:comment", "").strip(),
                                "range": " | ".join(r["@id"] for r in rng),
                                "domain": g.get("schema:domainIncludes", {}).get("@id", "")}
    return out


def main(indir, outdir):
    html_path = os.path.join(indir, "bioschemas_BioSample_type_v0.2-DRAFT.html")
    bs_path = os.path.join(indir, "bioschemas_BioSample_type_v0.2-DRAFT.jsonld")
    s_path = os.path.join(indir, "bioschemas_Sample_type_v0.3-DRAFT.jsonld")
    x_path = os.path.join(indir, "ENA_ERC000011.xml")

    p = SpecTable(); p.feed(open(html_path, encoding="utf-8").read())
    html_rows = {r["property"]: r for r in p.rows}
    bs, sm = jsonld_props(bs_path), jsonld_props(s_path)

    src_rows = []
    for name in sorted(set(html_rows) | set(bs) | set(sm)):
        h = html_rows.get(name, {})
        if name in bs:
            j, origin = bs[name], "BioSample 0.2-DRAFT JSON-LD"
        elif name in sm:
            j, origin = sm[name], "Sample 0.3-DRAFT JSON-LD (inherited)"
        else:
            j, origin = None, "schema.org (inherited via HTML spec table only)"
        if j:
            curie, iri = j["curie"], j["ns"] + j["curie"].split(":", 1)[1]
            definition = j["comment"]
        else:
            curie = "schema:" + name
            iri = "http://schema.org/" + name
            definition = h.get("description", "")
        notes = []
        if j and h:
            jr = {t.split(":", 1)[1] for t in j["range"].split(" | ") if t}
            hr = h["type_names"]
            if jr != hr:
                notes.append("range differs: JSON-LD={%s} HTML={%s}" % (",".join(sorted(jr)), ",".join(sorted(hr))))
        if j and j["ns"].startswith("http://"):
            notes.append("JSON-LD context uses http:// namespace (BioSample JSON-LD uses https://)")
        if j and h.get("href", "").startswith("https://schema.org/"):
            notes.append("HTML links property to %s" % h["href"])
        if not h:
            notes.append("not listed in HTML spec table")
        src_rows.append({
            "in_scope": "yes" if name in IN_SCOPE else "no",
            "property": name, "curie_in_source": curie, "iri_in_source": iri,
            "defined_in": origin, "html_section": h.get("section", ""),
            "definition": re.sub(r"\s+", " ", definition),
            "range_jsonld": j["range"] if j else "",
            "expected_types_html": h.get("types", ""),
            "notes": "; ".join(notes)})
    missing = [n for n in IN_SCOPE if n not in {r["property"] for r in src_rows}]
    if missing:
        sys.exit("in-scope properties not found in sources: %s" % missing)
    src_rows.sort(key=lambda r: (r["in_scope"] != "yes", IN_SCOPE.index(r["property"]) if r["property"] in IN_SCOPE else 0, r["property"]))
    with open(os.path.join(outdir, "source_inventory.tsv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(src_rows[0]), delimiter="\t", lineterminator="\n")
        w.writeheader(); w.writerows(src_rows)

    root = ET.parse(x_path).getroot()
    tgt_rows = []
    for g in root.iter("FIELD_GROUP"):
        for fld in g.findall("FIELD"):
            ft = fld.find("FIELD_TYPE")[0]
            rx = fld.find(".//REGEX_VALUE")
            vals = [v.findtext("VALUE") for v in ft.findall("TEXT_VALUE")]
            tgt_rows.append({
                "field_name": fld.findtext("NAME"), "object_id": "erc000011:" + fld.findtext("NAME"),
                "label": fld.findtext("LABEL"), "field_group": g.findtext("NAME"),
                "requirement": fld.findtext("MANDATORY"), "multiplicity": fld.findtext("MULTIPLICITY"),
                "field_type": ft.tag,
                "value_constraint": ("regex: " + rx.text) if rx is not None else ("%d allowed values" % len(vals) if vals else ""),
                "description": re.sub(r"\s+", " ", fld.findtext("DESCRIPTION") or "").strip()})
    with open(os.path.join(outdir, "target_inventory.tsv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(tgt_rows[0]), delimiter="\t", lineterminator="\n")
        w.writeheader(); w.writerows(tgt_rows)

    with open(os.path.join(outdir, "inventory_provenance.tsv"), "w", encoding="utf-8") as f:
        f.write("file\tsha256\trole\n")
        for pth, role in [(html_path, "source spec page"), (bs_path, "source JSON-LD"),
                          (s_path, "source parent-type JSON-LD"), (x_path, "target checklist")]:
            f.write("%s\t%s\t%s\n" % (os.path.basename(pth), sha256(pth), role))
    print("source rows: %d (in scope %d); target fields: %d (mandatory %d)" % (
        len(src_rows), sum(r["in_scope"] == "yes" for r in src_rows), len(tgt_rows),
        sum(r["requirement"] == "mandatory" for r in tgt_rows)))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
