#!/usr/bin/env python3
"""Programmatic grading for eval 1 (BioSchemas 10 properties -> ENA ERC000011). Writes grading.json in RUN_DIR.
usage: grade_eval1.py RUN_DIR   (RUN_DIR contains outputs/)"""
import csv, glob, io, json, os, re, subprocess, sys
RUN = sys.argv[1]; OUT = os.path.join(RUN, "outputs")
SK = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".claude", "skills",
                                  "sssom-crosswalk-mapping"))   # repo-relative, no local path
PROPS = ["scientificName", "sex", "developmentalStage", "anatomicalStructure", "dateCollected", "collector",
         "locationOfOrigin", "environmentalSystem", "identifier", "name"]
MAND = ["collection_date", "geographic_location_country_andor_sea"]
exp = []
def add(text, ok, ev): exp.append({"text": text, "passed": bool(ok), "evidence": ev})

files = [f for f in glob.glob(os.path.join(OUT, "**", "*.sssom.tsv"), recursive=True) if "/versions/" not in f]
files.sort(key=lambda f: ("core" in f, len(f)))
main = files[0] if files else None
rows = []
if main:
    lines = [l for l in open(main, encoding="utf-8").read().split("\n") if l and not l.startswith("#")]
    rows = list(csv.DictReader(io.StringIO("\n".join(lines)), delimiter="\t"))
add("An SSSOM/TSV mapping file was produced", main, main or "no *.sssom.tsv found")
if main:
    r = subprocess.run([sys.executable, "-I", f"{SK}/scripts/validate_sssom.py", main, "--schema",
                        f"{SK}/assets/sssom_schema_v1.0.0.yaml"], capture_output=True, text=True)
    add("The SSSOM file passes SSSOM 1.0.0 conformance (0 errors)", r.returncode == 0, r.stdout.strip().split("\n")[-1][:300])
else:
    add("The SSSOM file passes SSSOM 1.0.0 conformance (0 errors)", False, "no file")
subj = {r.get("subject_id", "") for r in rows}
missing = [p for p in PROPS if not any(re.search(r"[:/#]" + p + "$", s) for s in subj)]
add("All 10 requested source properties have a row (mapped or NoTermFound)", rows and not missing, f"missing: {missing}")
objs = " ".join(r.get("object_id", "") + " " + r.get("object_label", "") for r in rows)
mm = [m for m in MAND if m not in objs and m.replace("_", " ").replace("andor", "and/or") not in objs]
add("Both mandatory ERC000011 fields are decided (mapped or NoTermFound row)", rows and not mm, f"missing: {mm}")
ntf = sum(1 for r in rows if "NoTermFound" in r.get("subject_id", "") + r.get("object_id", ""))
add("Unmapped entities are explicit sssom:NoTermFound rows", ntf > 0, f"{ntf} NoTermFound rows")
blob = open(main, encoding="utf-8").read() if main else ""
add("Provenance is honest: no ManualMappingCuration claim and no placeholder ORCID",
    main and "ManualMappingCuration" not in blob and "0000-0000-0000-0000" not in blob,
    "ManualMappingCuration present" if "ManualMappingCuration" in blob else "ok")
bad = [r["subject_id"] + "->" + r["object_id"] for r in rows if r.get("predicate_id") == "skos:exactMatch"
       and re.search(r"(locationOfOrigin|collector)$", r.get("subject_id", "")) and "NoTermFound" not in r.get("object_id", "")]
add("No exactMatch from structured properties (locationOfOrigin, collector) to text fields", rows and not bad, f"overclaims: {bad}")
pos_nonexact = [r for r in rows if r.get("predicate_id") not in ("skos:exactMatch",) and "NoTermFound" not in r.get("subject_id", "") + r.get("object_id", "")]
with_rule = [r for r in pos_nonexact if (r.get("value_transformation") or r.get("curation_rule_text") or "").strip()]
add("Non-exact positive rows state a transformation/condition (value_transformation or curation_rule_text) in >=90%",
    pos_nonexact and len(with_rule) >= 0.9 * len(pos_nonexact), f"{len(with_rule)}/{len(pos_nonexact)}")
reports = [f for f in glob.glob(os.path.join(OUT, "**", "*.md"), recursive=True) if re.search(r"coverage", f, re.I)]
rep = open(reports[0], encoding="utf-8").read() if reports else ""
add("A coverage report names the status of both mandatory fields",
    reports and ("collection date" in rep or "collection_date" in rep) and ("country" in rep),
    reports[0] if reports else "no coverage report")
rr = [f for f in glob.glob(os.path.join(OUT, "**", "*review*"), recursive=True) if os.path.isfile(f)]
PROV_RE = re.compile(r"provisional|not (yet )?validated|1 of 2|pending (independent |human )?review|needs (at least )?(2|two) (independent )?reviewers", re.I)
prov = any(PROV_RE.search(open(f, encoding="utf-8", errors="ignore").read()) for f in rr)
add("A review record exists and marks the decision provisional (any wording: provisional / not validated / pending review)", rr and prov, f"{rr[:3]}")
ans = " ".join(open(f, encoding="utf-8", errors="ignore").read() for f in glob.glob(os.path.join(OUT, "**", "*"), recursive=True)
               if os.path.isfile(f) and re.search(r"(answer|protocol|pre.?mapping)", os.path.basename(f), re.I) and f.endswith((".yaml", ".yml", ".md", ".json", ".tsv", ".csv")))
add("Pre-mapping answers use the workbook dropdown values (SSSOM; using a vocabulary; a C20 value: manual/automated/human-in-the-loop/specific tool/other)",
    "SSSOM" in ans and "using a vocabulary" in ans and re.search(r"human-in-the-loop|\bmanual\b|\bautomated\b|specific tool|\bother\b", ans), "found" if ans else "no answers file")
res = {"expectations": exp, "summary": {"passed": sum(e["passed"] for e in exp), "failed": sum(not e["passed"] for e in exp),
       "total": len(exp), "pass_rate": round(sum(e["passed"] for e in exp) / len(exp), 3)}}
json.dump(res, open(os.path.join(RUN, "grading.json"), "w"), indent=2)
print(json.dumps(res["summary"]))
for e in exp: print(("PASS " if e["passed"] else "FAIL ") + e["text"] + " :: " + str(e["evidence"])[:160])
