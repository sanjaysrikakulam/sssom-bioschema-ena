#!/usr/bin/env python3
"""Leak check: fail when the skill text gives away a (source property, target field) pair.

Usage: leak_check.py SKILL_DIR_OR_FILE --inventory inventory --allow leak_allow.tsv [--review]
A lexical scan: it finds names, not paraphrases. A single file is scanned with its file name as path.
Exit 1 if any FAIL, 0 otherwise, 2 on bad input (also when the folder holds no file).  See skill-eval/blind-test/BENCHMARK-details.md ("Leakage")
(Leakage: iteration 2).  Stdlib only.
"""
import argparse
import csv
import hashlib
import os
import re
import sys
from dataclasses import dataclass, field

GENERIC = {"name", "description", "url", "identifier", "project", "sex", "depth", "image",
           "relationship", "submitter"}
PREDICATES = ["exactMatch", "closeMatch", "broadMatch", "narrowMatch", "relatedMatch", "→", "->"]
LIST_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s")


def norm(x):
    """Same as compare_blind.norm: lower case, _ and - read as spaces."""
    return re.sub(r"\s+", " ", re.sub(r"[_\-]", " ", (x or "").strip().lower()))


@dataclass
class Finding:
    path: str
    line: int
    kind: str
    sources: list = field(default_factory=list)
    targets: list = field(default_factory=list)
    sha256: str = ""


def block_sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def split_blocks(text, markdown):
    """Return list of (first_line_no, block_text)."""
    lines = text.splitlines()
    blocks, cur, start = [], [], 0

    def flush():
        nonlocal cur
        if cur and any(l.strip() for l in cur):
            blocks.append((start, "\n".join(cur).rstrip()))
        cur = []

    for i, line in enumerate(lines, 1):
        if not line.strip():
            flush()
            continue
        if markdown and (LIST_RE.match(line) or line.lstrip().startswith("|")):
            flush()
            start = i
            cur = [line]
            if line.lstrip().startswith("|"):
                flush()  # a table row is one block
            continue
        if not cur:
            start = i
        cur.append(line)
    flush()
    return blocks


def _word_re(name, flags=0):
    return re.compile(r"(?<![A-Za-z0-9_])" + re.escape(name) + r"(?![A-Za-z0-9_])", flags)


def is_generic(name):
    return norm(name) in GENERIC


def read_text(path):
    try:
        with open(path, "rb") as f:
            data = f.read()
    except OSError:
        return None
    if b"\0" in data:
        return None
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return None


def scan(skill_dir, sources, targets, allow):
    src = sorted({s for s in sources if s})
    src_pats = [(s, _word_re(s)) for s in src]
    tgt = sorted({norm(t) for t in targets if t and norm(t)})
    tgt_pats = [(t, _word_re(t)) for t in tgt]
    findings = []
    walk = ([(os.path.dirname(skill_dir), [], [os.path.basename(skill_dir)])] if os.path.isfile(skill_dir)
            else os.walk(skill_dir))
    base = os.path.dirname(skill_dir) if os.path.isfile(skill_dir) else skill_dir
    for root, dirs, files in walk:
        dirs[:] = sorted(d for d in dirs if d != "__pycache__")
        for fn in sorted(files):
            if fn.endswith((".xlsx", ".pyc")):
                continue
            full = os.path.join(root, fn)
            text = read_text(full)
            if text is None:
                continue
            rel = os.path.relpath(full, base).replace(os.sep, "/")
            for line, btxt in split_blocks(text, fn.lower().endswith((".md", ".markdown"))):
                h = block_sha(btxt)
                if (rel, h) in allow:
                    continue
                ns = norm(btxt)
                s_found = [s for s, p in src_pats if p.search(btxt)]
                t_found = [t for t, p in tgt_pats if p.search(ns)]
                s_ng = [s for s in s_found if not is_generic(s)]
                t_ng = [t for t in t_found if not is_generic(t)]
                has_pred = any(p in btxt for p in PREDICATES)
                kind = None
                if s_ng and t_ng:
                    kind = "FAIL"
                elif s_found and t_found and has_pred:
                    kind = "FAIL"
                elif len(s_ng) + len(t_ng) >= 1:
                    kind = "REVIEW"
                if kind:
                    findings.append(Finding(rel, line, kind, s_found, t_found, h))
    return findings


def _read_tsv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def load_inventory(inv_dir):
    sp = os.path.join(inv_dir, "source_properties.tsv")
    tp = os.path.join(inv_dir, "target_fields.tsv")
    sources, targets = set(), set()
    for r in _read_tsv(sp):
        if r.get("label"):
            sources.add(r["label"].strip())
        if r.get("id"):
            sources.add(r["id"].split(":", 1)[-1].strip())
    for r in _read_tsv(tp):
        if r.get("label"):
            targets.add(norm(r["label"]))
    return sources, targets


def load_allow(path):
    allow = set()
    for r in _read_tsv(path):
        if r.get("path") and r.get("sha256"):
            allow.add((r["path"].strip(), r["sha256"].strip()))
    return allow


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("skill_dir")
    ap.add_argument("--inventory", required=True)
    ap.add_argument("--allow", required=True)
    ap.add_argument("--review", action="store_true", help="also print REVIEW findings")
    try:
        a = ap.parse_args(argv)
    except SystemExit as e:
        return 2 if e.code else 0
    try:
        if not os.path.exists(a.skill_dir):
            raise FileNotFoundError(a.skill_dir)
        if os.path.isdir(a.skill_dir) and not any(fs for _, _, fs in os.walk(a.skill_dir)):
            raise FileNotFoundError(f"no file to scan in {a.skill_dir}")
        sources, targets = load_inventory(a.inventory)
        allow = load_allow(a.allow)
        found = scan(a.skill_dir, sorted(sources), sorted(targets), allow)
    except (OSError, csv.Error, UnicodeDecodeError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    fails = 0
    for f in found:
        if f.kind == "FAIL":
            fails += 1
        elif not a.review:
            continue
        print(f"{f.kind}\t{f.path}:{f.line}\tsource={','.join(f.sources)}\ttarget={','.join(f.targets)}\tsha256={f.sha256}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
