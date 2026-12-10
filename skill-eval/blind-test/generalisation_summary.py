#!/usr/bin/env python3
"""Generalisation test summary: counts per run and the pairs where runs disagree, for a target with no reference.

Usage (from the repository root):
  generalisation_summary.py --xml sources/ENA_ERC000011.xml --prefix ERC000011 AGENT=RUN.sssom.tsv [AGENT=...]
      [--out report.md]
Per run: rows, positive rows, no-match rows (source side and target side), predicates, target fields with at least
one positive row (all and mandatory), source properties with a positive row, conformance validator errors.
Across runs: every (source property, target field) pair asserted by at least one run, with each run's predicate;
pairs not asserted by all runs, or with different predicates, are the disagreements. Rows are matched on normalised
names, as in compare_blind.py. The run files are data: read, never executed. Stdlib only (plus the skill's scripts).
"""
import argparse, collections, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import compare_blind as cb  # noqa: E402

SK = os.path.join(cb.ROOT, ".claude", "skills", "sssom-crosswalk-mapping", "scripts")
sys.path.insert(0, SK)
import extract_ena_checklist as ex  # noqa: E402

NTF = "sssom:NoTermFound"


def target_index(fields):
    idx = {}
    for r in fields:
        canon = cb.local(r["id"])
        for key in (cb.norm(r["label"]), cb.norm(canon)):
            idx.setdefault(key, canon)
    return idx


def summarise(path, fields, idx):
    rows = cb.read(path)
    mand = {cb.local(r["id"]) for r in fields if r["requirement"] == "mandatory"}
    pos, s_ntf, o_ntf, preds, pairs = [], 0, 0, collections.Counter(), {}
    for r in rows:
        s, o = r.get("subject_id", ""), r.get("object_id", "")
        if s == NTF:
            o_ntf += 1
            continue
        if o == NTF:
            s_ntf += 1
            continue
        subj = r.get("subject_label") or cb.local(s)
        obj = idx.get(cb.norm(r.get("object_label")), idx.get(cb.norm(cb.local(o)), "?" + (r.get("object_label") or o)))
        pred = cb.local(r.get("predicate_id", ""))
        pos.append((subj, obj, pred))
        preds[pred] += 1
        pairs.setdefault((subj, obj), pred)
    covered = {o for _, o, _ in pos if not o.startswith("?")}
    errors, last = cb.validate(path)
    return {"rows": len(rows), "positive": len(pos), "ntf_source": s_ntf, "ntf_target": o_ntf,
            "predicates": dict(preds), "fields_covered": len(covered), "mandatory_covered": len(covered & mand),
            "unknown_fields": sorted({o for _, o, _ in pos if o.startswith("?")}),
            "sources_mapped": len({s for s, _, _ in pos}), "validator_errors": errors, "validator_last": last,
            "pairs": pairs}


def disagreements(runs):
    """Pairs not asserted by every run, or asserted with different predicates: {pair: {agent: predicate or ''}}."""
    agents = list(runs)
    allp = sorted(set().union(*(runs[a]["pairs"] for a in agents)))
    out = {}
    for p in allp:
        got = {a: runs[a]["pairs"].get(p, "") for a in agents}
        if len(set(got.values())) > 1:
            out[p] = got
    return out


def render(prefix, fields, runs):
    agents = list(runs)
    mand = sum(1 for r in fields if r["requirement"] == "mandatory")
    L = [f"# Generalisation summary: BioSample 0.2-DRAFT -> ENA {prefix}", "",
         f"Target: {len(fields)} fields ({mand} mandatory). No reference set exists for this target, so nothing here "
         "is scored as right or wrong; the table counts what each run asserted.", "",
         "| Run | Rows | Positive rows | No-match (source) | No-match (target) | Fields with a positive row | "
         "Mandatory fields with a positive row | Source properties mapped | Validator (conformance) errors | Predicates |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for a in agents:
        r = runs[a]
        pr = ", ".join(f"{k} {v}" for k, v in sorted(r["predicates"].items()))
        L.append(f"| {a} | {r['rows']} | {r['positive']} | {r['ntf_source']} | {r['ntf_target']} | "
                 f"{r['fields_covered']} of {len(fields)} | {r['mandatory_covered']} of {mand} | {r['sources_mapped']} | "
                 f"{r['validator_errors']} | {pr} |")
    for a in agents:
        if runs[a]["unknown_fields"]:
            L.append(f"\n{a}: object not in the checklist: {', '.join(runs[a]['unknown_fields'])}")
    d = disagreements(runs)
    allp = set().union(*(runs[a]["pairs"] for a in agents))
    agree = len(allp) - len(d)
    L += ["", f"## Pairs across runs", "",
          f"{len(allp)} distinct pairs in all; {agree} asserted by every run with the same predicate; "
          f"{len(d)} differ (missing in at least one run, or another predicate).", ""]
    if len(agents) > 1:
        for i, a in enumerate(agents):
            for b in agents[i + 1:]:
                pa, pb = set(runs[a]["pairs"]), set(runs[b]["pairs"])
                both = pa & pb
                same = sum(1 for p in both if runs[a]["pairs"][p] == runs[b]["pairs"][p])
                L.append(f"- {a} vs {b}: {len(both)} shared pairs ({same} same predicate), {len(pa - pb)} only {a}, "
                         f"{len(pb - pa)} only {b}.")
    L += ["", "| Source property | Target field | " + " | ".join(agents) + " |",
          "|---|---|" + "---|" * len(agents)]
    for (s, o), got in sorted(d.items()):
        L.append(f"| {s} | {o} | " + " | ".join(got[a] or "–" for a in agents) + " |")
    return "\n".join(L) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--xml", required=True)
    ap.add_argument("--prefix", required=True)
    ap.add_argument("--out")
    ap.add_argument("runs", nargs="+", help="AGENT=RUN.sssom.tsv")
    a = ap.parse_args(argv)
    fields = ex.parse_checklist(a.xml, a.prefix)
    idx = target_index(fields)
    runs = {}
    for spec in a.runs:
        if "=" not in spec:
            ap.error(f"run must be AGENT=PATH: {spec}")
        agent, path = spec.split("=", 1)
        runs[agent] = summarise(path, fields, idx)
    text = render(a.prefix, fields, runs)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
