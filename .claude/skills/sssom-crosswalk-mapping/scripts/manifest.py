#!/usr/bin/env python3
"""Source manifest: record and check sha256 of retrieved source files.

Manifest TSV columns: file, url, retrieved, sha256, licence, note.
CLI: manifest.py check MANIFEST [--base DIR]   (DIR defaults to the manifest's directory)
     manifest.py hash FILE...
"""
import argparse, csv, hashlib, os, sys

COLUMNS = ["file", "url", "retrieved", "sha256", "licence", "note"]


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def read_manifest(path: str) -> list:
    with open(path, newline="", encoding="utf-8") as fh:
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


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("manifest"); c.add_argument("--base")
    h = sub.add_parser("hash"); h.add_argument("files", nargs="+")
    a = ap.parse_args(argv)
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
