#!/usr/bin/env bash
# Tests for run_blind.sh and archive_run.sh with a fake sandbox (never starts bwrap, never runs a real agent).
#   bash skill-eval/blind-test/test_run_scripts.sh      exit 0 = all pass
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
T="$(mktemp -d /tmp/test-run-scripts-XXXXXXXX)"
RUNDIRS=()
cleanup() { for d in "${RUNDIRS[@]+"${RUNDIRS[@]}"}"; do rm -rf -- "$d"; done; rm -rf -- "$T"; }
trap cleanup EXIT
# Safety net: if a script ever runs an agent outside the fake sandbox, it hits these stubs, not a real agent.
mkdir -p "$T/guardbin"
for a in claude codex pi; do printf '#!/bin/sh\necho "REAL AGENT CALLED: %s" >> "%s/REAL_AGENT_CALLED"\nexit 97\n' "$a" "$T" > "$T/guardbin/$a"; chmod +x "$T/guardbin/$a"; done
export PATH="$T/guardbin:$PATH"
pass=0; fail=0
ok()  { pass=$((pass + 1)); echo "ok   $1"; }
bad() { fail=$((fail + 1)); echo "FAIL $1: $2"; }
check() { # name, command...
  local n="$1"; shift; if "$@"; then ok "$n"; else bad "$n" "condition false: $*"; fi
}

# A minimal fake repository, so the scripts can be pointed at inputs the test may change.
R="$T/repo"; mkdir -p "$R/skill-eval/blind-test" "$R/sources" "$R/.claude/skills/sssom-crosswalk-mapping/scripts"
cp "$HERE/run_blind.sh" "$HERE/archive_run.sh" "$R/skill-eval/blind-test/"
echo skill > "$R/.claude/skills/sssom-crosswalk-mapping/SKILL.md"
echo code > "$R/.claude/skills/sssom-crosswalk-mapping/scripts/x.py"
# The blind package's sources: exactly these files (the allowlist in run_blind.sh), plus one manifest entry that must stay out.
ALLOWED="ENA_ERC000053.xml bioschemas_BioSample_type_v0.2-DRAFT.html bioschemas_BioSample_type_v0.2-DRAFT.jsonld
bioschemas_Sample_type_v0.3-DRAFT.jsonld ena_SRA.common.xsd ena_SRA.sample.xsd sssom_schema_v1.0.0.yaml
schemaorg_Place.html schemaorg_GeoCoordinates.html schemaorg_GeoShape.html schemaorg_PostalAddress.html
schemaorg_Person.html schemaorg_Organization.html schemaorg_PropertyValue.html schemaorg_DefinedTerm.html
schemaorg_ResearchProject.html schemaorg_QuantitativeValue.html schemaorg_DefinedTermSet.html
schemaorg_AnatomicalStructure.html schemaorg_AnatomicalSystem.html schemaorg_Taxon.html
schemaorg_Country.html schemaorg_AdministrativeArea.html"
printf 'file\turl\tretrieved\tsha256\tlicence\tnote\n' > "$R/sources/manifest.tsv"
for f in $ALLOWED extra_not_allowed.txt; do
  echo "data $f" > "$R/sources/$f"
  printf '%s\thttps://example.org/%s\t2026-12-09\tx\tL\tN\n' "$f" "$f" >> "$R/sources/manifest.tsv"
done
echo wb > "$R/GBH2026-mapping-checklist.xlsx"
echo brief > "$R/skill-eval/blind-test/BRIEF.md"
RB="$R/skill-eval/blind-test/run_blind.sh"; AR="$R/skill-eval/blind-test/archive_run.sh"

# Fake sandbox: checks "--cred X RUN -- cmd...", records the call, writes what the stub is told to, exits as told.
cat > "$T/fake_sandbox.sh" <<'FEOF'
#!/usr/bin/env bash
[ "${1:-}" = --cred ] && [ -n "${2:-}" ] && [ -d "${3:-}" ] && [ "${4:-}" = -- ] || { echo "bad sandbox args: $*" >&2; exit 2; }
cred=$2; run=$3; shift 4
{ echo "cred=$cred"; echo "run=$run"; printf 'cmd=%s\n' "$*"; } >> "$FAKE_CALLS"
prev=""; for a in "$@"; do [ "$prev" = -o ] && [ -n "${FAKE_FINAL:-}" ] && echo "$FAKE_FINAL" > "$a"; prev=$a; done
[ -z "${FAKE_SSSOM:-}" ] || { mkdir -p "$run/$(dirname "$FAKE_SSSOM")"; echo built > "$run/$FAKE_SSSOM"; }
exit "${FAKE_EXIT:-0}"
FEOF

# run_agent <agent> <logdir>: runs run_blind.sh with the fake sandbox; sets RC; registers the run folder for cleanup.
run_agent() {
  FAKE_CALLS="$2/calls" BLIND_SANDBOX="$T/fake_sandbox.sh" bash "$RB" "$1" "$2" > "$2/out.txt" 2>&1; RC=$?
  local d; d="$(sed -n 's/^dir=//p' "$2/$1.meta" 2>/dev/null)"; [ -z "$d" ] || RUNDIRS+=("$d")
}
export FAKE_CALLS
meta() { sed -n "s/^$2=//p" "$1/$3.meta" | tail -1; }
newlog() { local l; l="$(mktemp -d "$T/log-XXXX")"; echo "$l"; }
unset_fake() { unset FAKE_EXIT FAKE_SSSOM FAKE_FINAL; }

# cred_per_agent
unset_fake; ok_all=1
for pair in sonnet:claude codex:codex pi-qwen:pi pi-deepseek:pi opus:claude opus-high:claude codex-astra:codex; do
  a=${pair%%:*}; c=${pair##*:}; L="$(newlog)"; run_agent "$a" "$L"
  grep -qx "cred=$c" "$L/calls" 2>/dev/null || { ok_all=0; bad cred_per_agent "$a expected cred=$c, calls: $(cat "$L/calls" 2>/dev/null) out: $(head -3 "$L/out.txt")"; }
done
[ $ok_all = 1 ] && ok cred_per_agent

# opus_same_as_sonnet_but_model: the opus case is the sonnet command line with only --model changed
unset_fake; L1="$(newlog)"; run_agent sonnet "$L1"; L2="$(newlog)"; run_agent opus "$L2"
c1="$(grep '^cmd=' "$L1/calls")"; c2="$(grep '^cmd=' "$L2/calls")"
check opus_same_as_sonnet_but_model test -n "$c2" -a "${c1/--model sonnet/--model opus}" = "$c2"

# opus_high_same_as_sonnet_but_model_effort: the opus-high case is the sonnet command line with only
# --model sonnet replaced by --model claude-opus-5-5 --effort high
L3="$(newlog)"; run_agent opus-high "$L3"; c3="$(grep '^cmd=' "$L3/calls")"
check opus_high_same_as_sonnet_but_model_effort test -n "$c3" -a "${c1/--model sonnet/--model claude-opus-5-5 --effort high}" = "$c3"

# archive_opus: archive_run.sh copies an opus run like any other agent
unset_fake; export FAKE_SSSOM=set.sssom.tsv; L="$(newlog)"; run_agent opus "$L"; dest="$T/dest-opus"
bash "$AR" opus "$L" "$dest" > "$T/ar-opus.txt" 2>&1; arc=$?
check archive_opus test "$arc" = 0 -a -f "$dest/set.sssom.tsv" -a "$(sed -n 's/^status=//p' "$dest/RUN.meta")" = ok

# status_ok
unset_fake; export FAKE_SSSOM=mapping/set_main.sssom.tsv FAKE_EXIT=0; L="$(newlog)"; run_agent sonnet "$L"
check status_ok test "$(meta "$L" status sonnet)" = ok -a "$(meta "$L" exit sonnet)" = 0 -a "$RC" = 0

# status_failed_no_sssom: exit 0, no output; also core-only and versions/-only outputs do not count
unset_fake; export FAKE_EXIT=0; L="$(newlog)"; run_agent sonnet "$L"
check status_failed_no_sssom test "$(meta "$L" status sonnet)" = failed -a "$(meta "$L" exit sonnet)" = 0
unset_fake; export FAKE_SSSOM=mapping/set_core.sssom.tsv; L="$(newlog)"; run_agent sonnet "$L"
check status_failed_core_only test "$(meta "$L" status sonnet)" = failed
unset_fake; export FAKE_SSSOM=mapping/versions/1.0/set.sssom.tsv; L="$(newlog)"; run_agent sonnet "$L"
check status_failed_versions_only test "$(meta "$L" status sonnet)" = failed

# status_failed_exit1: output exists but exit 1
unset_fake; export FAKE_SSSOM=set.sssom.tsv FAKE_EXIT=1; L="$(newlog)"; run_agent pi-qwen "$L"
check status_failed_exit1 test "$(meta "$L" status pi-qwen)" = failed -a "$(meta "$L" exit pi-qwen)" = 1 -a "$RC" = 1

# status_timeout_124
unset_fake; export FAKE_EXIT=124; L="$(newlog)"; run_agent codex "$L"
check status_timeout_124 test "$(meta "$L" status codex)" = timeout -a "$(meta "$L" exit codex)" = 124 -a "$RC" = 124

# meta_written_on_failure (all lines present, existing ones kept)
unset_fake; export FAKE_EXIT=3; L="$(newlog)"; run_agent pi-deepseek "$L"; m="$L/pi-deepseek.meta"
check meta_written_on_failure test -n "$(meta "$L" dir pi-deepseek)" -a -n "$(meta "$L" start pi-deepseek)" -a -n "$(meta "$L" end pi-deepseek)" \
  -a "$(meta "$L" exit pi-deepseek)" = 3 -a "$(meta "$L" status pi-deepseek)" = failed -a -n "$(meta "$L" inputs_sha256 pi-deepseek)" \
  -a "$(meta "$L" sandbox_sha256 pi-deepseek)" = "$(sha256sum "$T/fake_sandbox.sh" | cut -d' ' -f1)" -a "$RC" = 3

# inputs_sha_stable
unset_fake; L1="$(newlog)"; run_agent sonnet "$L1"; L2="$(newlog)"; run_agent sonnet "$L2"
h1="$(meta "$L1" inputs_sha256 sonnet)"; h2="$(meta "$L2" inputs_sha256 sonnet)"
echo "brief changed" > "$R/skill-eval/blind-test/BRIEF.md"; L3="$(newlog)"; run_agent sonnet "$L3"; h3="$(meta "$L3" inputs_sha256 sonnet)"
echo brief > "$R/skill-eval/blind-test/BRIEF.md"
check inputs_sha_stable test -n "$h1" -a "$h1" = "$h2" -a "$h1" != "$h3"

# codex_final_copied_out: -o path inside the run folder, copy in the logdir
unset_fake; export FAKE_FINAL="final words"; L="$(newlog)"; run_agent codex "$L"
d="$(meta "$L" dir codex)"; o="$(grep '^cmd=' "$L/calls" | sed -n 's/.* -o \([^ ]*\).*/\1/p')"
check codex_final_copied_out test "$(cat "$L/codex-final.md" 2>/dev/null)" = "final words" -a -n "$o" -a "${o#"$d"/}" != "$o"

# codex_astra_same_as_codex_but_model: the codex-astra case is the codex command line with only -m changed
# (run folders differ, so the -o path is compared after removing the run folder)
unset_fake; L1="$(newlog)"; run_agent codex "$L1"; L2="$(newlog)"; run_agent codex-astra "$L2"
c1="$(grep '^cmd=' "$L1/calls")"; c1="${c1//$(meta "$L1" dir codex)/RUN}"
c2="$(grep '^cmd=' "$L2/calls")"; c2="${c2//$(meta "$L2" dir codex-astra)/RUN}"
check codex_astra_same_as_codex_but_model test -n "$c2" -a "${c1/-m gpt-6.2-sol/-m gpt-6.2-astra}" = "$c2"

# codex_astra_final_own_file: its final message goes to codex-astra-final.md (a shared log folder keeps the codex one),
# and archive_run.sh copies it as final-message.md
unset_fake; export FAKE_FINAL="astra words" FAKE_SSSOM=set.sssom.tsv; L="$(newlog)"; run_agent codex-astra "$L"; dest="$T/dest-astra"
bash "$AR" codex-astra "$L" "$dest" > "$T/ar-astra.txt" 2>&1; arc=$?
check codex_astra_final_own_file test "$(cat "$L/codex-astra-final.md" 2>/dev/null)" = "astra words" -a ! -e "$L/codex-final.md" \
  -a "$arc" = 0 -a "$(cat "$dest/final-message.md" 2>/dev/null)" = "astra words"

# archive_zero_files_exit4
unset_fake; L="$(newlog)"; run_agent sonnet "$L"; dest="$T/dest0"
bash "$AR" sonnet "$L" "$dest" > "$T/ar0.txt" 2>&1; arc=$?
check archive_zero_files_exit4 test "$arc" = 4 -a -s "$T/ar0.txt"

# archive_writes_RUN_meta
unset_fake; export FAKE_SSSOM=set.sssom.tsv; L="$(newlog)"; run_agent sonnet "$L"; dest="$T/dest1"
bash "$AR" sonnet "$L" "$dest" > "$T/ar1.txt" 2>&1; arc=$?
check archive_writes_RUN_meta test "$arc" = 0 -a -f "$dest/RUN.meta" -a "$(sed -n 's/^status=//p' "$dest/RUN.meta")" = ok \
  -a "$(sed -n 's/^inputs_sha256=//p' "$dest/RUN.meta")" = "$(meta "$L" inputs_sha256 sonnet)"

# skill_dir_override: BLIND_SKILL_DIR replaces the repository skill in the run folder and is recorded in .meta
unset_fake; ALT="$T/altskill"; mkdir -p "$ALT/scripts"; echo "alt skill" > "$ALT/SKILL.md"; L="$(newlog)"
BLIND_SKILL_DIR="$ALT" run_agent sonnet "$L"; d="$(meta "$L" dir sonnet)"
check skill_dir_override test "$(cat "$d/.claude/skills/sssom-crosswalk-mapping/SKILL.md" 2>/dev/null)" = "alt skill" \
  -a "$(meta "$L" skill_src sonnet)" = "$ALT"

# skill_dir_missing_exit2: a BLIND_SKILL_DIR without SKILL.md stops before any run folder or agent call
unset_fake; L="$(newlog)"; BLIND_SKILL_DIR="$T/no-such-skill" run_agent sonnet "$L"
check skill_dir_missing_exit2 test "$RC" = 2 -a ! -e "$L/calls" -a ! -e "$L/sonnet.meta"

# sources_exact_allowlist: the run folder's sources/ holds exactly the allowlisted files (same bytes) and SOURCES.tsv
unset_fake; L="$(newlog)"; run_agent sonnet "$L"; d="$(meta "$L" dir sonnet)"
want="$(printf '%s\n' $ALLOWED SOURCES.tsv | LC_ALL=C sort)"; got="$(ls -A "$d/sources" 2>/dev/null | LC_ALL=C sort)"
check sources_exact_allowlist test "$got" = "$want"
same=1; for f in $ALLOWED; do cmp -s "$R/sources/$f" "$d/sources/$f" || same=0; done
check sources_same_bytes test "$same" = 1
# sources_tsv_exact: SOURCES.tsv = header + one line (file, url, retrieved) per allowlisted file; the extra manifest row is absent
want="$(printf 'file\turl\tretrieved\n'; for f in $ALLOWED; do printf '%s\thttps://example.org/%s\t2026-12-09\n' "$f" "$f"; done)"
check sources_tsv_exact test "$(cat "$d/sources/SOURCES.tsv" 2>/dev/null)" = "$want"
# sources_missing_exit2: an allowlisted file missing from sources/ stops before any agent call
mv "$R/sources/schemaorg_GeoShape.html" "$T/held"; unset_fake; L="$(newlog)"; run_agent sonnet "$L"
check sources_missing_exit2 test "$RC" = 2 -a ! -e "$L/calls"
mv "$T/held" "$R/sources/schemaorg_GeoShape.html"

# skill_copy_without_pycache: the run gets exactly the hashed skill (FROZEN.tsv leaves __pycache__ out), no bytecode
SK="$R/.claude/skills/sssom-crosswalk-mapping"; mkdir -p "$SK/__pycache__" "$SK/scripts/__pycache__"
echo pyc > "$SK/__pycache__/a.pyc"; echo pyc > "$SK/scripts/__pycache__/x.cpython-312.pyc"
unset_fake; L="$(newlog)"; run_agent sonnet "$L"; d="$(meta "$L" dir sonnet)"
check skill_copy_without_pycache test "$RC" = 0 -a -f "$d/.claude/skills/sssom-crosswalk-mapping/scripts/x.py" \
  -a -z "$(find "$d/.claude/skills/sssom-crosswalk-mapping" -name __pycache__ 2>/dev/null)"
rm -rf "$SK/__pycache__" "$SK/scripts/__pycache__"

# target_override: BLIND_TARGET swaps ENA_ERC000053.xml for another pinned checklist in sources/ and SOURCES.tsv; recorded in .meta
echo "data ENA_ERC000011.xml" > "$R/sources/ENA_ERC000011.xml"
printf 'ENA_ERC000011.xml\thttps://example.org/ENA_ERC000011.xml\t2026-12-10\tx\tL\tN\n' >> "$R/sources/manifest.tsv"
unset_fake; L="$(newlog)"; BLIND_TARGET=ENA_ERC000011.xml run_agent sonnet "$L"; d="$(meta "$L" dir sonnet)"
want="$(printf '%s\n' ${ALLOWED/ENA_ERC000053.xml/ENA_ERC000011.xml} SOURCES.tsv | LC_ALL=C sort)"; got="$(ls -A "$d/sources" 2>/dev/null | LC_ALL=C sort)"
check target_override test "$RC" = 0 -a "$got" = "$want" -a "$(meta "$L" target sonnet)" = ENA_ERC000011.xml
check target_override_sources_tsv test -n "$(grep -x 'ENA_ERC000011.xml.*' "$d/sources/SOURCES.tsv")" -a -z "$(grep ERC000053 "$d/sources/SOURCES.tsv")"
# target_default: without BLIND_TARGET the target is ENA_ERC000053.xml, recorded in .meta
unset_fake; L="$(newlog)"; run_agent sonnet "$L"
check target_default test "$(meta "$L" target sonnet)" = ENA_ERC000053.xml
# target_missing_exit2 / target_bad_name_exit2: stop before any run folder or agent call
unset_fake; L="$(newlog)"; BLIND_TARGET=ENA_ERC009999.xml run_agent sonnet "$L"
check target_missing_exit2 test "$RC" = 2 -a ! -e "$L/calls" -a ! -e "$L/sonnet.meta"
unset_fake; L="$(newlog)"; BLIND_TARGET=../manifest.tsv run_agent sonnet "$L"
check target_bad_name_exit2 test "$RC" = 2 -a ! -e "$L/calls"
# brief_override: BLIND_BRIEF replaces BRIEF.md in the run folder; its sha256 is recorded in .meta
echo "other brief" > "$T/brief2.md"
unset_fake; L="$(newlog)"; BLIND_BRIEF="$T/brief2.md" run_agent sonnet "$L"; d="$(meta "$L" dir sonnet)"
check brief_override test "$(cat "$d/BRIEF.md" 2>/dev/null)" = "other brief" \
  -a "$(meta "$L" brief_sha256 sonnet)" = "$(sha256sum "$T/brief2.md" | cut -d' ' -f1)"
unset_fake; L="$(newlog)"; BLIND_BRIEF="$T/no-brief.md" run_agent sonnet "$L"
check brief_missing_exit2 test "$RC" = 2 -a ! -e "$L/calls"

[ ! -f "$T/REAL_AGENT_CALLED" ] || { bad no_real_agent "$(cat "$T/REAL_AGENT_CALLED")"; }
echo "passed $pass, failed $fail"
[ "$fail" = 0 ]
