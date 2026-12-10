#!/usr/bin/env python3
"""Coverage report (Markdown) for one or more built mapping sets.

Per target field: status from the curation dispositions —
  alone/alternative rows each contribute their own disposition; all 'joint' rows to one target together
  contribute their weakest disposition; status = best contribution (direct > conditional > lookup);
  no positive row -> the no-match disposition (external | gap).
Sections: predicate/category counts, mandatory + recommended target table, unmapped source properties,
per-set target table. The first config is the main set (its inventories define 'mandatory').

CLI: coverage_report.py --config MAIN.yaml [--config CORE.yaml ...] --out coverage_report.md [--example worked_example.md]
"""
import argparse, os, sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sssom_io  # noqa: E402
import validate_sssom as V  # noqa: E402
from build_sssom import read_curation  # noqa: E402

RANK = {"direct": 3, "conditional": 2, "lookup": 1}


def classify_target(cur_rows: list) -> str:
    cands = []
    joint = [r["disposition"] for r in cur_rows if r.get("combination") == "joint"]
    if joint:
        cands.append(min(joint, key=lambda d: RANK[d]))
    cands += [r["disposition"] for r in cur_rows
              if r["disposition"] in RANK and r.get("combination") in ("alone", "alternative")]
    if cands:
        return max(cands, key=lambda d: RANK[d])
    nm = [r["disposition"] for r in cur_rows if r["disposition"] in ("external", "gap")]
    return nm[0] if nm else "undecided"


def _load(config):
    cfg = V.load_config(config)
    schema = sssom_io.load_schema(cfg["sssom_schema"])
    doc = sssom_io.read_sssom(cfg["out"], schema)
    cur = [c for _, c in read_curation(cfg["curation"])]
    return cfg, doc, cur, V.read_inventory(cfg["subject_inventory"]), V.read_inventory(cfg["object_inventory"])


def _cell(text):
    return " ".join((text or "").split()).replace("|", "\\|")


def no_match_line(n_src: int, n_tgt: int) -> str:
    """Summary line for the no-match rows, singular for a count of 1."""
    return (f"No-match rows: {n_src} unmapped source {'property' if n_src == 1 else 'properties'}, "
            f"{n_tgt} target {'field' if n_tgt == 1 else 'fields'} without a source.")


def render(configs: list, example: str | None = None) -> str:
    out = ["# Coverage report", ""]
    for idx, config in enumerate(configs):
        cfg, doc, cur, s_inv, o_inv = _load(config)
        meta = doc.meta
        by_obj = defaultdict(list)
        for c in cur:
            if c["object_id"] != V.SENTINEL:
                by_obj[c["object_id"]].append(c)
        out += [f"## {meta.get('mapping_set_title', cfg['out'])}", "",
                f"File: `{os.path.basename(cfg['out'])}` (next to its set config) · version {meta.get('mapping_set_version', '?')} · "
                f"{len(doc.rows)} rows", ""]
        pos = [r for r in doc.rows if not V.is_no_match(r)]
        pc = Counter(r["predicate_id"] for r in pos)
        n_src = sum(1 for r in doc.rows if r["object_id"] == V.SENTINEL)
        n_tgt = sum(1 for r in doc.rows if r["subject_id"] == V.SENTINEL)
        out += ["Positive rows per predicate: " + ", ".join(f"`{k}` {v}" for k, v in sorted(pc.items())), "",
                no_match_line(n_src, n_tgt), ""]
        status = {o: classify_target(by_obj.get(o, [])) for o in o_inv}
        sc = Counter(status.values())
        out += ["Target status counts: " + ", ".join(f"{k} {v}" for k, v in sorted(sc.items())), ""]
        has_req = any(r.get("requirement") for r in o_inv.values())
        title = "Mandatory and recommended target fields" if idx == 0 else "Target fields"
        out += [f"### {title}", "",
                "| Field (target label) | Requirement | Status | Source properties (predicate) | Submitter must still supply / note |",
                "|---|---|---|---|---|"]
        for o, inv in o_inv.items():
            if idx == 0 and has_req and inv.get("requirement") not in ("mandatory", "recommended"):
                continue
            rows = by_obj.get(o, [])
            srcs = ", ".join(
                f"{s_inv[c['subject_id']]['label']} ({c['predicate_id'].split(':')[1]}, {c['disposition']}"
                f"{', joint' if c['combination'] == 'joint' else ''})"
                for c in rows if c["subject_id"] in s_inv) or "—"
            note = next((c["comment"] for c in rows if c["subject_id"] == V.SENTINEL), "")
            if not note:
                note = " / ".join(f"{s_inv[c['subject_id']]['label']}: " + c["value_transformation"].replace("||", ";")
                                  for c in rows if c["subject_id"] in s_inv)
            out.append(f"| {inv['label']} | {inv.get('requirement', '')} | **{status[o]}** | {srcs} | {_cell(note)} |")
        out.append("")
        if idx == 0:
            un = defaultdict(list)
            for c in cur:
                if c["object_id"] == V.SENTINEL:
                    un[s_inv[c["subject_id"]]["category"]].append(s_inv[c["subject_id"]]["label"])
            out += [f"### Source properties without a target in `{meta.get('object_source', 'the target')}`", ""]
            for cat, labels in un.items():
                out.append(f"- **{cat}** ({len(labels)}): {', '.join(labels)}")
            out.append("")
            if has_req:
                opt = [o for o in o_inv if o_inv[o].get("requirement") == "optional"]
                oc = Counter(status[o] for o in opt)
                out += [f"Optional fields ({len(opt)}): " + ", ".join(f"{k} {v}" for k, v in sorted(oc.items())), ""]
    if example:
        out += ["## Worked example", "", f"See `{os.path.basename(example)}` (next to this report).", ""]
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", action="append", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--example")
    a = ap.parse_args(argv)
    text = render(a.config, a.example)
    with open(a.out, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
