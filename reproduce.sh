#!/usr/bin/env bash
# Re-checks everything this project claims, without changing the project.
# Work happens in a temporary directory; nothing in the project folder is written.
# Usage: bash reproduce.sh            (from the project root)
# Needs: Python 3.10+ with PyYAML; no network.
set -u
ROOT="$(cd "$(dirname "$0")" && pwd)"
S="$ROOT/.claude/skills/sssom-crosswalk-mapping/scripts"
V="$(ls -d "$ROOT"/mapping/versions/*/ | sort -V | tail -1)"; V="${V%/}"   # latest snapshot
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
fails=0
step() { printf '%-62s' "$1"; }
ok()   { echo "PASS"; }
bad()  { echo "FAIL  $1"; fails=$((fails+1)); }
run()  { "$@" >"$T/log" 2>&1; }

cd "$ROOT"

step "1. Python 3.10+ and PyYAML"
if python3 -I -c 'import sys, yaml; sys.exit(sys.version_info < (3, 10))' 2>/dev/null; then ok; else bad "need Python >= 3.10 with PyYAML"; fi

step "2. Source files match their sha256 (sources/manifest.tsv)"
if run python3 -I "$S/manifest.py" check sources/manifest.tsv; then ok; else bad "$(tail -1 "$T/log")"; fi

step "3. Source inventory re-extracts identically"
if run python3 -I "$S/extract_bioschemas_type.py" --html sources/bioschemas_BioSample_type_v0.2-DRAFT.html \
     --jsonld sources/bioschemas_BioSample_type_v0.2-DRAFT.jsonld sources/bioschemas_Sample_type_v0.3-DRAFT.jsonld \
     --prefixes inventory/prefixes.yaml --own-group BioSample --out "$T/src.tsv" \
   && cmp -s "$T/src.tsv" inventory/source_properties.tsv; then ok; else bad "differs from inventory/source_properties.tsv"; fi

step "4. Target inventory re-extracts identically"
if run python3 -I "$S/extract_ena_checklist.py" --xml sources/ENA_ERC000053.xml --prefix ERC000053 --out "$T/tgt.tsv" \
   && cmp -s "$T/tgt.tsv" inventory/target_fields.tsv; then ok; else bad "differs from inventory/target_fields.tsv"; fi

step "5. Core-field ids exist in the ENA sample XSD"
if run python3 -I "$S/xsd_paths.py" sources/ena_SRA.sample.xsd sources/ena_SRA.common.xsd \
   && python3 -I - "$T/log" inventory/ena_sample_core_fields.tsv <<'EOF'
import csv, sys
paths = {l.split("\t")[0] for l in open(sys.argv[1], encoding="utf-8")}
ids = [r["id"].split(":", 1)[1] for r in csv.DictReader(open(sys.argv[2], encoding="utf-8"), delimiter="\t")]
missing = [i for i in ids if i not in paths]
sys.exit(1 if missing else 0)
EOF
then ok; else bad "an id in inventory/ena_sample_core_fields.tsv is not an XSD path"; fi

step "6. Live mapping files equal the latest snapshot ($(basename "$V"))"
same=1
for f in "$V"/*.sssom.tsv; do cmp -s "$f" "mapping/$(basename "$f")" || same=0; done
if [ "$same" = 1 ]; then ok; else bad "mapping/*.sssom.tsv differ from $V (rebuild + snapshot a new version)"; fi

step "7. Snapshot rebuilds byte-identically from its own inputs"
cp -r "$V" "$T/snap"; rebuilt=1
for c in "$T"/snap/set_config.*.yaml; do (cd "$T/snap" && python3 -I "$S/build_sssom.py" "$(basename "$c")" >/dev/null 2>&1) || rebuilt=0; done
for f in "$V"/*.sssom.tsv; do cmp -s "$f" "$T/snap/$(basename "$f")" || rebuilt=0; done
if [ "$rebuilt" = 1 ]; then ok; else bad "rebuild differs from $V"; fi

step "8. Both SSSOM files pass the validator (0 errors)"
valid=1
for c in mapping/set_config.*.yaml; do
  out="$(python3 -I -c 'import sys,yaml,os; c=yaml.safe_load(open(sys.argv[1])); print(os.path.join(os.path.dirname(sys.argv[1]), c["out"]))' "$c")"
  python3 -I "$S/validate_sssom.py" "$out" --config "$c" >"$T/log" 2>&1 || valid=0
done
if [ "$valid" = 1 ]; then ok; else bad "$(tail -1 "$T/log")"; fi

step "9. Checklist answers are valid for the workbook"
if run python3 -I "$S/fill_checklist.py" --template GBH2026-mapping-checklist.xlsx --answers protocol/checklist_answers.yaml \
     --cells .claude/skills/sssom-crosswalk-mapping/assets/checklist_cells.yaml --check-only; then ok; else bad "$(tail -1 "$T/log")"; fi

step "10. Skill unit tests"
if (cd .claude/skills/sssom-crosswalk-mapping && python3 -I -m unittest discover -s tests -t . >"$T/log" 2>&1); then
  echo "PASS  ($(grep -o 'Ran [0-9]* tests' "$T/log"))"; else bad "$(tail -3 "$T/log" | tr '\n' ' ')"; fi

step "11. Version comparisons match their snapshots and regenerate"
cmpok=1
for d in mapping/comparison/*_vs_*/; do
  [ -d "$d" ] || continue
  for f in "$d"*.v*.sssom.tsv; do                      # <set>.v<version>.sssom.tsv == mapping/versions/<version>/<set>.sssom.tsv
    b="$(basename "$f" .sssom.tsv)"; ver="${b##*.v}"; set="${b%.v*}"
    cmp -s "$f" "mapping/versions/$ver/$set.sssom.tsv" || cmpok=0
  done
  pair="$(basename "$d")"; old="${pair%_vs_*}"; new="${pair#*_vs_}"
  for r in "$d"*.diff.md; do
    set="$(basename "$r" .diff.md)"
    (cd "$d" && python3 -I "$S/compare_sets.py" "$set.v$old.sssom.tsv" "$set.v$new.sssom.tsv" --out "$T/diff.md" >/dev/null 2>&1) \
      && cmp -s "$T/diff.md" "$r" || cmpok=0
  done
done
if [ "$cmpok" = 1 ]; then ok; else bad "a file in mapping/comparison/ differs from its snapshot or report"; fi

step "12. No absolute local paths (/home/, /Users/) in shared files"
LP="(^|[[:space:](\`'\"=])/(home|Users)/[A-Za-z]"   # tracked files in git; else all but ignored dirs
if { if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then git ls-files -z | xargs -0 grep -sIlE "$LP"
     else grep -rIlE "$LP" --exclude-dir=.git --exclude-dir=.venv --exclude-dir=.superpowers --exclude-dir=superpowers \
          --exclude='CHECKPOINT*' --exclude='design-review-*' --exclude='plan-review-*' .; fi; } >"$T/log"
   [ -s "$T/log" ]; then
  bad "local path in: $(head -3 "$T/log" | tr '\n' ' ')"
else ok; fi

step "13. Reference validator sssom-py (optional)"
SSSOM="$(command -v sssom || true)"; [ -x .venv/bin/sssom ] && SSSOM=.venv/bin/sssom
if [ -z "$SSSOM" ]; then
  echo "SKIP  (not installed; bash .claude/skills/sssom-crosswalk-mapping/scripts/setup_sssom_py.sh)"
else
  refok=1
  for f in mapping/*.sssom.tsv; do "$SSSOM" validate "$f" >"$T/log" 2>&1 || { refok=0; break; }; done
  if [ "$refok" = 1 ]; then ok; else bad "$f: $(grep -m1 "^Error:" "$T/log")"; fi
fi

step "14. Skill and blind brief name no crosswalk pair (lexical leak scan; it finds names, not paraphrases)"
# the brief is scanned as one file (path "BRIEF.md"), so no skill passage in the allow list can exempt it
if run python3 -I skill-eval/blind-test/leak_check.py .claude/skills/sssom-crosswalk-mapping --inventory inventory \
     --allow skill-eval/blind-test/leak_allow.tsv \
   && run python3 -I skill-eval/blind-test/leak_check.py skill-eval/blind-test/BRIEF.md --inventory inventory \
     --allow skill-eval/blind-test/leak_allow.tsv; then ok; else bad "$(grep -m1 '^FAIL' "$T/log")"; fi

echo
if [ "$fails" = 0 ]; then echo "All checks passed."; else echo "$fails check(s) failed."; fi
exit "$fails"
