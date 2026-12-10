#!/usr/bin/env python3
"""Snapshot one or more built mapping sets with every input needed to rebuild them.

For each set config: copies the built SSSOM file, the curation table and both inventories into DEST
(inventories under DEST/inventory/) and writes a copy of the config whose paths point at the copies (the SSSOM
schema is copied too, so the snapshot rebuilds on its own). Extra files (report, worked example, checklist answers,
the conventions file the rows cite) are copied as-is, flat into DEST's top level (their folders are dropped).
Refuses to overwrite an existing snapshot directory. Files are stored by basename: two different files with the
same basename (two configs, or a config and an --extra) are an error; identical copies (same sha256) are shared.
If the snapshot fails midway, the half-written DEST (created by this run) is removed so a retry is possible.

This script does not rebuild or compare anything. Check by hand: copy DEST to a temp dir, run build_sssom.py on
the copied config, `cmp` with the snapshot TSV.

CLI: snapshot.py --dest mapping/versions/1.1.0 --config mapping/set_config.main.yaml [--config ...] [--extra FILE ...]
"""
import argparse, hashlib, os, shutil, sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import validate_sssom as V  # noqa: E402


def _sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def _copy(src: str, target: str, origin: dict) -> None:
    """Copy src to target unless target already holds an identical file; a different file with the same name is an error."""
    if os.path.exists(target):
        if _sha256(src) != _sha256(target):
            raise SystemExit(f"basename clash: {src} and {origin.get(target, target)} would both be stored as {target} "
                             f"but differ; rename one of them")
        return
    shutil.copy2(src, target)
    origin[target] = src


def snapshot(dest: str, configs: list, extras: list) -> list:
    if os.path.exists(dest):
        raise SystemExit(f"{dest} exists; snapshots are immutable")
    os.makedirs(os.path.join(dest, "inventory"))
    try:
        return _fill(dest, configs, extras)
    except BaseException:
        shutil.rmtree(dest, ignore_errors=True)
        raise


def _fill(dest: str, configs: list, extras: list) -> list:
    written, origin = [], {}
    for config in configs:
        cfg = V.load_config(config)
        with open(config, encoding="utf-8") as fh:
            raw = yaml.safe_load(fh)
        for key, sub in (("subject_inventory", "inventory"), ("object_inventory", "inventory"),
                         ("curation", ""), ("out", "")):
            target = os.path.join(dest, sub, os.path.basename(cfg[key]))
            _copy(cfg[key], target, origin)
            raw[key] = os.path.join(sub, os.path.basename(cfg[key])) if sub else os.path.basename(cfg[key])
            written.append(target)
        schema_copy = os.path.join(dest, os.path.basename(cfg["sssom_schema"]))
        _copy(cfg["sssom_schema"], schema_copy, origin)
        raw["sssom_schema"] = os.path.basename(cfg["sssom_schema"])
        if (raw.get("promote") or {}).get("review_record"):
            raw["promote"]["review_record"] = os.path.relpath(cfg["promote"]["review_record"], dest)
        out_cfg = os.path.join(dest, os.path.basename(config))
        if os.path.exists(out_cfg):
            raise SystemExit(f"basename clash: config {config} and {origin.get(out_cfg, out_cfg)} would both be "
                             f"stored as {out_cfg}; rename one of them")
        with open(out_cfg, "w", encoding="utf-8") as fh:
            yaml.safe_dump(raw, fh, sort_keys=False, allow_unicode=True, width=120)
        origin[out_cfg] = config
        written.append(out_cfg)
    for e in extras:
        target = os.path.join(dest, os.path.basename(e))
        _copy(e, target, origin)
        written.append(target)
    return written


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dest", required=True)
    ap.add_argument("--config", action="append", required=True)
    ap.add_argument("--extra", action="append", default=[])
    a = ap.parse_args(argv)
    for w in snapshot(a.dest, a.config, a.extra):
        print("snapshot", w)
    return 0


if __name__ == "__main__":
    sys.exit(main())
