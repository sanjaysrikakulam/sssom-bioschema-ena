#!/usr/bin/env python3
"""Source manifest: record and check sha256 of retrieved source files.

Manifest TSV columns: file, url, retrieved, sha256, licence, note.
CLI: manifest.py check MANIFEST [--base DIR]   (DIR defaults to the manifest's directory)
     manifest.py hash FILE...
     manifest.py add MANIFEST FILE --url URL --retrieved YYYY-MM-DD [--licence L] [--note N]
         (FILE relative to the manifest's directory; computes sha256; creates the manifest if needed and
          replaces an existing row for FILE; the licence defaults to a TODO you must resolve)
"""
import argparse, csv, datetime, hashlib, os, sys

COLUMNS = ["file", "url", "retrieved", "sha256", "licence", "note"]


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def read_manifest(path: str) -> list:
    with open(path, newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def check_manifest(path: str, base_dir: str) -> list:
    errors = []
    for row in read_manifest(path):
        fp = os.path.join(base_dir, row["file"])
        if not os.path.exists(fp):
            errors.append(f"{row['file']}: missing")
        elif sha256_file(fp) != row["sha256"]:
            errors.append(f"{row['file']}: sha256 mismatch")
    return errors


def add_entry(path: str, file: str, url: str, retrieved: str, licence: str = "", note: str = "") -> None:
    """Add or replace the row for FILE (a path relative to the manifest's directory). Raises ValueError/OSError.

    Extra columns of an existing manifest are kept; on replacement, licence, note and extra values are kept unless
    given again. The file is written to a temporary file first and then moved into place."""
    base = os.path.dirname(os.path.abspath(path))
    key = os.path.normpath(file)
    if os.path.isabs(file) or key == ".." or key.startswith(".." + os.sep):
        raise ValueError(f"{file}: give a path inside {base}, relative to the manifest")
    key = key.replace(os.sep, "/")
    fp = os.path.join(base, key)
    if os.path.abspath(fp) == os.path.abspath(path):
        raise ValueError("the manifest cannot list itself")
    if not os.path.isfile(fp):
        raise FileNotFoundError(f"{file}: not found in {base}")
    try:
        datetime.date.fromisoformat(retrieved)
    except ValueError:
        raise ValueError(f"--retrieved {retrieved!r} is not a real YYYY-MM-DD date") from None
    cols, rows = list(COLUMNS), []
    if os.path.exists(path):
        with open(path, newline="", encoding="utf-8-sig") as fh:
            reader = csv.DictReader(fh, delimiter="\t")
            cols = list(reader.fieldnames or [])
            missing = [c for c in COLUMNS if c not in cols]
            if missing:
                raise ValueError(f"{path}: not a manifest (missing column(s) {', '.join(missing)}); not changed")
            for r in reader:
                if None in r or None in r.values():
                    raise ValueError(f"{path}: a row has the wrong number of cells; not changed")
                rows.append(r)
    old = next((r for r in rows if os.path.normpath(r["file"]).replace(os.sep, "/") == key), {})
    new = dict(old, file=key, url=url, retrieved=retrieved, sha256=sha256_file(fp),
               licence=licence or old.get("licence") or "TODO: check the licence", note=note or old.get("note", ""))
    rows = [r for r in rows if os.path.normpath(r["file"]).replace(os.sep, "/") != key] + [new]
    tmp = path + ".tmp"
    with open(tmp, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", lineterminator="\n", restval="")
        w.writeheader()
        w.writerows(rows)
    os.replace(tmp, path)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("manifest"); c.add_argument("--base")
    h = sub.add_parser("hash"); h.add_argument("files", nargs="+")
    n = sub.add_parser("add"); n.add_argument("manifest"); n.add_argument("file")
    n.add_argument("--url", required=True); n.add_argument("--retrieved", required=True)
    n.add_argument("--licence", default=""); n.add_argument("--note", default="")
    a = ap.parse_args(argv)
    if a.cmd == "add":
        try:
            add_entry(a.manifest, a.file, a.url, a.retrieved, a.licence, a.note)
        except (OSError, ValueError) as e:
            print(f"error: {e}", file=sys.stderr)
            return 2
        print(f"added {a.file} to {a.manifest}")
        return 0
    if a.cmd == "hash":
        for f in a.files:
            print(f"{sha256_file(f)}\t{f}")
        return 0
    errs = check_manifest(a.manifest, a.base or os.path.dirname(os.path.abspath(a.manifest)))
    for e in errs:
        print("ERROR", e)
    print("manifest OK" if not errs else f"{len(errs)} error(s)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
