#!/usr/bin/env python3
"""Fill the GBH2026 mapping checklist workbook from a YAML answers file (stdlib only, no openpyxl).

answers YAML:
  protocol_version: "1.0"
  sheets:
    Pre-mapping:
      C4: "no"                 # dropdown cells: a quoted string from the cell's dropdown list
      C5: "free text"
    ...
  notes:                       # optional, written into the sheet's notes column (see cells YAML)
    Pre-mapping: {C4: "why"}
cells YAML (assets/checklist_cells.yaml): per sheet the expected answer cells, the question column(s) and the
notes column. Every expected cell must be answered (a value, or "deferred" with a note).

The workbook is patched at string level: only the answer/note <c> elements inside their <row> are replaced
by inline-string cells (style attribute kept); the root element, namespace declarations, data validations and
every other zip member stay byte-identical.

CLI: fill_checklist.py --template T.xlsx --answers A.yaml --cells C.yaml --xlsx-out OUT.xlsx --md-out OUT.md
     fill_checklist.py --template T.xlsx --dump        (print text cells + inline-list dropdowns)
"""
import argparse, os, re, sys, tempfile, zipfile
from html import escape, unescape
import xml.etree.ElementTree as ET

import yaml

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
M = "{%s}" % NS["m"]
XML_FORBIDDEN = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")   # control characters XML 1.0 does not allow


def _col_num(col):
    n = 0
    for ch in col:
        n = n * 26 + ord(ch) - 64
    return n


def _split(ref):
    m = re.match(r"^([A-Z]+)(\d+)$", ref)
    return m.group(1), int(m.group(2))


def _expand_sqref(sqref):
    cells = []
    for part in sqref.split():
        if ":" in part:
            a, b = part.split(":")
            ca, ra = _split(a); cb, rb = _split(b)
            for r in range(ra, rb + 1):
                for c in range(_col_num(ca), _col_num(cb) + 1):
                    name = ""
                    while c:
                        c, rem = divmod(c - 1, 26)
                        name = chr(65 + rem) + name
                    cells.append(f"{name}{r}")
        else:
            cells.append(part)
    return cells


def sheet_paths(z):
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    rmap = {r.get("Id"): r.get("Target") for r in rels}
    out = {}
    for s in wb.find("m:sheets", NS):
        tgt = rmap[s.get("{%s}id" % NS["r"])].lstrip("/")
        out[s.get("name")] = tgt if tgt.startswith("xl/") else "xl/" + tgt
    return out


def read_xlsx(path):
    """-> (cells {sheet: {ref: text}}, validations {sheet: {ref: [options]}})"""
    z = zipfile.ZipFile(path)
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", NS):
            shared.append("".join(t.text or "" for t in si.iter(M + "t")))
    cells, vals = {}, {}
    for name, p in sheet_paths(z).items():
        root = ET.fromstring(z.read(p))
        d = {}
        for c in root.iter(M + "c"):
            t, v = c.get("t"), c.find("m:v", NS)
            if t == "s" and v is not None:
                d[c.get("r")] = shared[int(v.text)]
            elif t == "inlineStr":
                d[c.get("r")] = "".join(x.text or "" for x in c.iter(M + "t"))
            elif v is not None:
                d[c.get("r")] = v.text or ""
        cells[name] = d
        dv = {}
        for v in root.iter(M + "dataValidation"):
            f = v.find("m:formula1", NS)
            if v.get("type") == "list" and f is not None and f.text and f.text.startswith('"'):
                opts = f.text.strip('"').split(",")
                for ref in _expand_sqref(v.get("sqref", "")):
                    dv[ref] = opts
        vals[name] = dv
    return cells, vals


def check_answers(answers, expected, validations):
    errs = []
    sheets = answers.get("sheets") or {}
    notes = answers.get("notes") or {}
    for sheet, spec in expected.items():
        given = sheets.get(sheet) or {}
        for ref in spec["cells"]:
            if ref not in given or given[ref] in (None, ""):
                errs.append(f"{sheet}!{ref}: not answered")
        for ref, val in given.items():
            if not isinstance(val, str):
                errs.append(f"{sheet}!{ref}: value {val!r} must be a quoted string (YAML turns yes/no into booleans)")
                continue
            opts = (validations.get(sheet) or {}).get(ref)
            has_note = bool((notes.get(sheet) or {}).get(ref))
            if val == "deferred":
                if not has_note:
                    errs.append(f"{sheet}!{ref}: 'deferred' needs a note")
                continue
            if opts and val not in opts:
                errs.append(f"{sheet}!{ref}: {val!r} not in dropdown {opts}")
            if opts and val.lower().startswith("other") and not has_note:
                errs.append(f"{sheet}!{ref}: 'other' needs a note")
    for sheet in sheets:
        if sheet not in expected:
            errs.append(f"unknown sheet {sheet!r}")
    for kind, block in (("answer", sheets), ("note", notes)):
        for sheet, vals in block.items():
            for ref, val in (vals or {}).items():
                if isinstance(val, str) and XML_FORBIDDEN.search(val):
                    errs.append(f"{sheet}!{ref}: {kind} contains a control character XML does not allow: {val!r}")
    return errs


def _cell_xml(ref, style, text):
    s = f' s="{style}"' if style else ""
    return f'<c r="{ref}"{s} t="inlineStr"><is><t xml:space="preserve">{escape(text, quote=False)}</t></is></c>'


def patch_sheet_xml(xml: str, values: dict) -> str:
    for ref, text in values.items():
        col, rown = _split(ref)
        row_re = re.compile(r'<row r="%d"[^>]*?(?:/>|>.*?</row>)' % rown, re.S)
        m = row_re.search(xml)
        if not m:
            # insert a new row in order inside sheetData
            new_row = f'<row r="{rown}">{_cell_xml(ref, None, text)}</row>'
            later = [mm for mm in re.finditer(r'<row r="(\d+)"', xml) if int(mm.group(1)) > rown]
            if later:
                pos = later[0].start()
            else:
                pos = xml.index("</sheetData>") if "</sheetData>" in xml else None
                if pos is None:
                    xml = xml.replace("<sheetData/>", "<sheetData></sheetData>")
                    pos = xml.index("</sheetData>")
            xml = xml[:pos] + new_row + xml[pos:]
            continue
        row = m.group(0)
        if row.endswith("/>"):
            row = row[:-2] + "></row>"
        cell_re = re.compile(r'<c r="%s"(?P<attrs>[^>]*?)(?:/>|>.*?</c>)' % ref, re.S)
        cm = cell_re.search(row)
        if cm:
            sm = re.search(r's="(\d+)"', cm.group("attrs"))
            row = row[:cm.start()] + _cell_xml(ref, sm.group(1) if sm else None, text) + row[cm.end():]
        else:
            cells = list(re.finditer(r'<c r="([A-Z]+)\d+"', row))
            after = [c for c in cells if _col_num(c.group(1)) > _col_num(col)]
            pos = after[0].start() if after else row.rindex("</row>")
            row = row[:pos] + _cell_xml(ref, None, text) + row[pos:]
        xml = xml[:m.start()] + row + xml[m.end():]
    return xml


def fill_xlsx(template, answers, expected, out):
    zin = zipfile.ZipFile(template)
    paths = sheet_paths(zin)
    per_path = {}
    for sheet, vals in (answers.get("sheets") or {}).items():
        per_path.setdefault(paths[sheet], {}).update({k: str(v) for k, v in vals.items()})
    for sheet, vals in (answers.get("notes") or {}).items():
        ncol = expected[sheet]["notes_column"]
        by_cell = {}   # several answer cells in one row (Top sheet B..F) share one notes cell: keep them all
        for ref, note in vals.items():
            _, r = _split(ref)
            by_cell.setdefault(f"{ncol}{r}", []).append((ref, str(note)))
        for cell, notes in by_cell.items():
            text = notes[0][1] if len(notes) == 1 else " | ".join(f"{ref}: {n}" for ref, n in notes)
            per_path.setdefault(paths[sheet], {})[cell] = text
    with zipfile.ZipFile(out, "w") as zout:
        for info in zin.infolist():
            data = zin.read(info.filename)
            if info.filename in per_path:
                data = patch_sheet_xml(data.decode("utf-8"), per_path[info.filename]).encode("utf-8")
            zout.writestr(info, data)


def render_protocol_md(template_cells, expected, answers):
    sheets = answers.get("sheets") or {}
    notes = answers.get("notes") or {}
    out = ["# Mapping protocol (GBH2026 checklist answers)", "",
           f"Protocol version: {answers.get('protocol_version', '?')}", ""]
    for sheet, spec in expected.items():
        out += [f"## {sheet}", "", "| Cell | Question | Answer | Note |", "|---|---|---|---|"]
        tc = template_cells.get(sheet, {})
        for ref in spec["cells"]:
            col, r = _split(ref)
            q = " / ".join(filter(None, [tc.get(f"{qc}{r}", "") for qc in spec["question_columns"]]))
            if spec.get("phase_header_row"):
                q = f"{q} — {tc.get(f'{col}{spec['phase_header_row']}', '')}"
            ans = str((sheets.get(sheet) or {}).get(ref, ""))
            note = str((notes.get(sheet) or {}).get(ref, ""))
            clean = lambda t: " ".join(unescape(t).split()).replace("|", "\\|")
            out.append(f"| {ref} | {clean(q)} | {clean(ans)} | {clean(note)} |")
        out.append("")
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--template", required=True)
    ap.add_argument("--answers"); ap.add_argument("--cells")
    ap.add_argument("--xlsx-out"); ap.add_argument("--md-out")
    ap.add_argument("--dump", action="store_true")
    ap.add_argument("--check-only", action="store_true")
    a = ap.parse_args(argv)
    tcells, vals = read_xlsx(a.template)
    if a.dump:
        for s, d in tcells.items():   # text cells and (usually empty) dropdown cells, in row/column order
            for ref in sorted(set(d) | set(vals[s]), key=lambda r: (_split(r)[1], _col_num(_split(r)[0]))):
                opts = vals[s].get(ref)
                print(f"{s}!{ref}\t{' '.join(d.get(ref, '').split())[:100]}\t{' | '.join(opts) if opts else ''}")
        return 0
    with open(a.answers, encoding="utf-8") as fh:
        answers = yaml.safe_load(fh)
    with open(a.cells, encoding="utf-8") as fh:
        expected = yaml.safe_load(fh)
    errs = check_answers(answers, expected, vals)
    for e in errs:
        print("ERROR", e)
    if errs:
        print(f"{len(errs)} error(s); nothing written")
        return 1
    if a.check_only:
        print("answers OK")
        return 0
    # write to a temp file next to the target; it replaces the target only after the read-back passes
    fd, tmp = tempfile.mkstemp(suffix=".xlsx.tmp", dir=os.path.dirname(os.path.abspath(a.xlsx_out)))
    os.close(fd)
    try:
        fill_xlsx(a.template, answers, expected, tmp)
        try:
            back, _ = read_xlsx(tmp)
        except (ET.ParseError, zipfile.BadZipFile) as e:
            print(f"ERROR read-back: written workbook does not parse ({e}); {a.xlsx_out} not written")
            return 1
        for sheet, d in (answers.get("sheets") or {}).items():
            for ref, v in d.items():
                if back[sheet].get(ref) != v:
                    print(f"ERROR read-back {sheet}!{ref}: {back[sheet].get(ref)!r} != {v!r}; {a.xlsx_out} not written")
                    return 1
        umask = os.umask(0)
        os.umask(umask)
        os.chmod(tmp, 0o666 & ~umask)
        os.replace(tmp, a.xlsx_out)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
    with open(a.md_out, "w", encoding="utf-8") as fh:
        fh.write(render_protocol_md(tcells, expected, answers))
    print(f"wrote {a.xlsx_out} and {a.md_out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
