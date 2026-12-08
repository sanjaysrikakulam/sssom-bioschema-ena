"""Validate an SSSOM/TSV crosswalk (stdlib + PyYAML). Exit 1 on any error.

Usage: python3 -I validate_sssom.py SSSOM_TSV INPUT_DIR
Checks (a) SSSOM 1.0 shape: YAML header, known slots, required slots, CURIEs expandable, enum values,
confidence range, dates, duplicate rows, NoTermFound usage, mapping_cardinality; and (b) task coverage,
re-derived from the raw inputs (not from the inventories): every in-scope property is a subject, every
mandatory ERC000011 field is an object (mapped or as an explicit row), every id exists in its source, and
object labels equal the checklist LABEL.
"""
import collections, csv, io, json, os, re, sys
import xml.etree.ElementTree as ET
import yaml

IN_SCOPE = ["scientificName", "sex", "developmentalStage", "anatomicalStructure", "dateCollected", "collector",
            "locationOfOrigin", "environmentalSystem", "identifier", "name"]
SET_SLOTS = {"curie_map", "mapping_set_id", "mapping_set_version", "mapping_set_source", "mapping_set_title",
             "mapping_set_description", "creator_id", "creator_label", "author_id", "author_label", "reviewer_id",
             "reviewer_label", "license", "subject_type", "subject_source", "subject_source_version", "object_type",
             "object_source", "object_source_version", "mapping_provider", "mapping_tool", "mapping_tool_version",
             "mapping_date", "publication_date", "subject_match_field", "object_match_field",
             "subject_preprocessing", "object_preprocessing", "see_also", "issue_tracker", "other", "comment",
             "extension_definitions", "predicate_type", "mapping_justification", "sssom_version",
             "mapping_set_confidence", "cardinality_scope", "curation_rule", "curation_rule_text"}
ROW_SLOTS = {"record_id", "subject_id", "subject_label", "subject_category", "subject_type", "subject_source",
             "subject_source_version", "subject_match_field", "subject_preprocessing", "predicate_id",
             "predicate_label", "predicate_modifier", "predicate_type", "object_id", "object_label",
             "object_category", "object_type", "object_source", "object_source_version", "object_match_field",
             "object_preprocessing", "mapping_justification", "author_id", "author_label", "reviewer_id",
             "reviewer_label", "creator_id", "creator_label", "license", "mapping_provider", "mapping_tool",
             "mapping_tool_version", "mapping_date", "publication_date", "review_date", "confidence",
             "reviewer_agreement", "curation_rule", "curation_rule_text", "mapping_cardinality",
             "cardinality_scope", "mapping_source", "match_string", "similarity_score", "similarity_measure",
             "see_also", "issue_tracker_item", "other", "comment", "issue_tracker", "subject_preprocessing"}
REQUIRED_SET = {"curie_map", "mapping_set_id", "license"}
REQUIRED_ROW = {"subject_id", "predicate_id", "object_id", "mapping_justification"}
BUILTIN = {"sssom", "owl", "rdf", "rdfs", "skos", "semapv", "xsd", "linkml", "oboInOwl", "dcterms", "pav", "prov"}
PREDICATES = {"skos:exactMatch", "skos:closeMatch", "skos:broadMatch", "skos:narrowMatch", "skos:relatedMatch"}
JUSTIFICATIONS = {"semapv:" + x for x in ["LexicalMatching", "LogicalReasoning", "CompositeMatching",
                  "UnspecifiedMatching", "SemanticSimilarityThresholdMatching", "LexicalSimilarityThresholdMatching",
                  "MappingChaining", "MappingReview", "ManualMappingCuration", "MappingInversion"]}
ENTITY_TYPES = {"owl class", "owl object property", "owl data property", "owl annotation property",
                "owl named individual", "skos concept", "rdfs resource", "rdfs class", "rdfs literal",
                "rdfs datatype", "rdf property", "composed entity"}
CARD = {"1:1", "1:n", "n:1", "1:0", "0:1", "n:n"}
NTF = "sssom:NoTermFound"
CURIE = re.compile(r"^[A-Za-z_][A-Za-z0-9_.-]*:[^\s]+$")


def load(path):
    head, body = [], []
    for line in open(path, encoding="utf-8"):
        (head if line.startswith("#") else body).append(line)
    meta = yaml.safe_load("".join(l[1:] for l in head)) or {}
    rows = list(csv.DictReader(io.StringIO("".join(body)), delimiter="\t"))
    return meta, rows, body[0].rstrip("\n").split("\t") if body else []


def source_terms(indir):
    terms = {}
    for fn in ["bioschemas_BioSample_type_v0.2-DRAFT.jsonld", "bioschemas_Sample_type_v0.3-DRAFT.jsonld"]:
        for g in json.load(open(os.path.join(indir, fn), encoding="utf-8"))["@graph"]:
            if g.get("@type") == "rdf:Property":
                terms[g["@id"]] = g["rdfs:label"]
    page = open(os.path.join(indir, "bioschemas_BioSample_type_v0.2-DRAFT.html"), encoding="utf-8").read()
    for name in re.findall(r'<th><a href="https://schema\.org/([A-Za-z]+)">\1</a></th>', page):
        terms.setdefault("schema:" + name, name)  # schema.org properties listed in the type page table
    return terms


def target_fields(indir):
    root = ET.parse(os.path.join(indir, "ENA_ERC000011.xml")).getroot()
    return {f.findtext("NAME"): (f.findtext("LABEL"), f.findtext("MANDATORY")) for f in root.iter("FIELD")}


def validate(path, indir):
    errs = []
    meta, rows, cols = load(path)
    cmap = meta.get("curie_map") or {}
    for k in REQUIRED_SET - set(meta):
        errs.append("header: missing required slot %s" % k)
    for k in set(meta) - SET_SLOTS:
        errs.append("header: unknown mapping-set slot %s" % k)
    for k in ("mapping_set_id", "license"):
        if k in meta and not re.match(r"^[a-z][a-z0-9+.-]*:", str(meta[k])):
            errs.append("header: %s is not an IRI" % k)
    for c in cols:
        if c not in ROW_SLOTS:
            errs.append("columns: unknown slot %s" % c)
    for c in REQUIRED_ROW - set(cols):
        errs.append("columns: missing required column %s" % c)
    if "mapping_date" in meta and not re.match(r"^\d{4}-\d{2}-\d{2}$", str(meta["mapping_date"])):
        errs.append("header: mapping_date not YYYY-MM-DD")

    def check_curie(v, where):
        if not CURIE.match(v):
            errs.append("%s: %r is not a CURIE" % (where, v)); return
        if v.split(":", 1)[0] not in cmap and v.split(":", 1)[0] not in BUILTIN:
            errs.append("%s: prefix of %s not in curie_map" % (where, v))

    terms, fields = source_terms(indir), target_fields(indir)
    seen = collections.Counter()
    for i, r in enumerate(rows, start=2):
        w = "row %d" % i
        for k in REQUIRED_ROW:
            if not (r.get(k) or "").strip():
                errs.append("%s: empty %s" % (w, k))
        for k in ("subject_id", "predicate_id", "object_id", "mapping_justification"):
            if r.get(k):
                check_curie(r[k], w)
        if r["predicate_id"] not in PREDICATES:
            errs.append("%s: predicate %s not allowed by protocol" % (w, r["predicate_id"]))
        if r["mapping_justification"] not in JUSTIFICATIONS:
            errs.append("%s: unknown mapping_justification %s" % (w, r["mapping_justification"]))
        for k in ("subject_type", "object_type"):
            if r.get(k) and r[k] not in ENTITY_TYPES:
                errs.append("%s: bad %s %r" % (w, k, r[k]))
        if r.get("confidence"):
            try:
                c = float(r["confidence"])
                if not 0 <= c <= 1:
                    errs.append("%s: confidence out of [0,1]" % w)
            except ValueError:
                errs.append("%s: confidence not a number" % w)
        if r.get("mapping_cardinality") and r["mapping_cardinality"] not in CARD:
            errs.append("%s: bad mapping_cardinality" % w)
        if r["subject_id"] == NTF and r["object_id"] == NTF:
            errs.append("%s: NoTermFound on both sides" % w)
        if r["subject_id"] != NTF and r["subject_id"] not in terms:
            errs.append("%s: subject %s not defined in the source files" % (w, r["subject_id"]))
        elif r["subject_id"] != NTF and r.get("subject_label") and r["subject_label"] != terms[r["subject_id"]]:
            errs.append("%s: subject_label %r != source label %r" % (w, r["subject_label"], terms[r["subject_id"]]))
        if r["object_id"] != NTF:
            pfx, local = r["object_id"].split(":", 1)
            if pfx != "erc000011" or local not in fields:
                errs.append("%s: object %s is not an ERC000011 field" % (w, r["object_id"]))
            elif r.get("object_label") != fields[local][0]:
                errs.append("%s: object_label %r != checklist LABEL %r" % (w, r.get("object_label"), fields[local][0]))
        if r["object_id"] == NTF and r.get("object_label"):
            errs.append("%s: NoTermFound row has an object_label" % w)
        seen[(r["subject_id"], r.get("predicate_modifier", ""), r["predicate_id"], r["object_id"])] += 1
    for k, n in seen.items():
        if n > 1:
            errs.append("duplicate mapping %s x%d" % (k, n))

    # cardinality recomputed independently
    mapped = [r for r in rows if NTF not in (r["subject_id"], r["object_id"])]
    sn = collections.Counter(r["subject_id"] for r in mapped)
    on = collections.Counter(r["object_id"] for r in mapped)
    for i, r in enumerate(rows, start=2):
        if r["object_id"] == NTF:
            exp = "1:0"
        elif r["subject_id"] == NTF:
            exp = "0:1"
        else:
            exp = "%s:%s" % ("n" if on[r["object_id"]] > 1 else "1", "n" if sn[r["subject_id"]] > 1 else "1")
        if r.get("mapping_cardinality") and r["mapping_cardinality"] != exp:
            errs.append("row %d: mapping_cardinality %s, expected %s" % (i, r["mapping_cardinality"], exp))

    # coverage
    subj_labels = {terms.get(r["subject_id"]) for r in rows}
    for p in IN_SCOPE:
        if p not in subj_labels:
            errs.append("coverage: in-scope property %s neither mapped nor explicitly unmapped" % p)
    for r in rows:
        if r["subject_id"] != NTF and terms.get(r["subject_id"]) not in IN_SCOPE:
            errs.append("coverage: out-of-scope subject %s" % r["subject_id"])
    objs = {r["object_id"] for r in rows}
    mand = [n for n, (_, m) in fields.items() if m == "mandatory"]
    for n in mand:
        if "erc000011:" + n not in objs:
            errs.append("coverage: mandatory field %s neither mapped nor explicitly unmapped" % n)
    return errs, len(rows), mand


if __name__ == "__main__":
    errs, n, mand = validate(sys.argv[1], sys.argv[2])
    print("file: %s\nrows: %d\nmandatory ERC000011 fields checked: %s" % (os.path.basename(sys.argv[1]), n, ", ".join(mand)))
    for e in errs:
        print("ERROR", e)
    print("RESULT:", "FAIL (%d errors)" % len(errs) if errs else "PASS")
    sys.exit(1 if errs else 0)
