#!/usr/bin/env python3
"""Resolve element/attribute paths below a root element of an XML Schema (handles one imported schema).

Paths look like SAMPLE/SAMPLE_NAME/TAXON_ID and SAMPLE/@alias. `required` is true when the node and all its
ancestors are required (minOccurs != 0 / use="required"); children of xs:choice are optional. Supports named and
inline complexTypes, complexContent/extension (attributes and content of the base are inherited), attributeGroup refs,
named model groups (xs:group ref) and element refs (resolved to the global element; the referencing minOccurs counts).
A recursive type is expanded once per path: the nested occurrence is listed but not descended into.
CLI: xsd_paths.py MAIN.xsd IMPORTED.xsd --root SAMPLE
"""
import argparse, os, sys
import xml.etree.ElementTree as ET

XS = "{http://www.w3.org/2001/XMLSchema}"


def _load(paths):
    types, groups, elements, models = {}, {}, {}, {}
    for p in paths:
        root = ET.parse(p).getroot()
        for ct in root.findall(f"{XS}complexType"):
            types[ct.get("name")] = ct
        for ag in root.findall(f"{XS}attributeGroup"):
            groups[ag.get("name")] = ag
        for el in root.findall(f"{XS}element"):
            elements[el.get("name")] = el
        for g in root.findall(f"{XS}group"):
            models[g.get("name")] = g
    return types, groups, elements, models


def _local(qname):
    return qname.split(":", 1)[-1] if qname else qname


def xsd_paths(main_xsd: str, imported_xsd: str, root: str = "SAMPLE") -> dict:
    types, groups, elements, models = _load([main_xsd, imported_xsd])
    if root not in elements:
        raise KeyError(root)
    out = {}

    def walk_type(ct, path, req, seen):
        creq = req and ct.tag != f"{XS}choice"   # each alternative of a choice is optional
        for child in ct:
            tag = child.tag
            if tag in (f"{XS}sequence", f"{XS}choice", f"{XS}all"):
                walk_type(child, path, creq and child.get("minOccurs", "1") != "0", seen)
            elif tag == f"{XS}group" and child.get("ref"):
                name = _local(child.get("ref"))
                if ("group", name) not in seen:
                    walk_type(models[name], path, creq and child.get("minOccurs", "1") != "0",
                              seen | {("group", name)})
            elif tag == f"{XS}element":
                walk_element(child, path, creq, seen)
            elif tag == f"{XS}attribute":
                out[f"{path}/@{child.get('name')}"] = {"required": req and child.get("use") == "required"}
            elif tag == f"{XS}attributeGroup" and child.get("ref"):
                walk_type(groups[_local(child.get("ref"))], path, req, seen)
            elif tag in (f"{XS}complexContent", f"{XS}simpleContent"):
                walk_type(child, path, req, seen)
            elif tag in (f"{XS}extension", f"{XS}restriction"):
                base = _local(child.get("base"))
                if base in types and ("type", base) not in seen:
                    walk_type(types[base], path, req, seen | {("type", base)})
                walk_type(child, path, req, seen)

    def walk_element(el, parent, req, seen):
        decl = el
        if el.get("ref"):
            ref = _local(el.get("ref"))
            if ("element", ref) in seen:
                decl = None
            else:
                decl, seen = elements.get(ref, el), seen | {("element", ref)}
        name = el.get("name") or _local(el.get("ref"))
        path = f"{parent}/{name}" if parent else name
        r = req and el.get("minOccurs", "1") != "0"
        out[path] = {"required": r}
        if decl is None:
            return
        inline = decl.find(f"{XS}complexType")
        if inline is not None:
            walk_type(inline, path, r, seen)
        elif decl.get("type") and _local(decl.get("type")) in types:
            t = _local(decl.get("type"))
            if ("type", t) not in seen:
                walk_type(types[t], path, r, seen | {("type", t)})

    walk_element(elements[root], "", True, frozenset())
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("main_xsd"); ap.add_argument("imported_xsd"); ap.add_argument("--root", default="SAMPLE")
    a = ap.parse_args(argv)
    for f in (a.main_xsd, a.imported_xsd):
        if not os.path.isfile(f):
            ap.error(f"{f}: no such file (download the XSDs into sources/ and pin them with manifest.py first)")
    for p, v in xsd_paths(a.main_xsd, a.imported_xsd, a.root).items():
        print(f"{p}\t{'required' if v['required'] else 'optional'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
