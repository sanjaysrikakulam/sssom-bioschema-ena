#!/usr/bin/env bash
# Tests for judge_run.sh with a fake codex on PATH (never calls the real one).
#   bash skill-eval/blind-test/test_judge_run.sh      exit 0 = all pass
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
T="$(mktemp -d /tmp/test-judge-run-XXXXXXXX)"; trap 'rm -rf -- "$T"' EXIT
pass=0; fail=0
ok()  { pass=$((pass + 1)); echo "ok   $1"; }
bad() { fail=$((fail + 1)); echo "FAIL $1: $2"; }
mkdir -p "$T/bin" "$T/fx/records"
# Fake codex: records its working dir listing and prompt, then writes $FAKE_OUT to the -o file and exits $FAKE_RC.
cat > "$T/bin/codex" <<'FAKE'
#!/usr/bin/env bash
C=""; O=""; args=("$@")
for ((i=0; i<${#args[@]}; i++)); do case "${args[$i]}" in -C) C="${args[$((i+1))]}";; -o) O="${args[$((i+1))]}";; esac; done
(cd "$C" && find . -type f | sort) > "$FAKE_LOG.files"; printf '%s' "${args[${#args[@]}-1]}" > "$FAKE_LOG.prompt"
printf '%s' "$*" > "$FAKE_LOG.args"
[ -n "${FAKE_OUT:-}" ] && cp "$FAKE_OUT" "$O"
exit "${FAKE_RC:-0}"
FAKE
chmod +x "$T/bin/codex"; export PATH="$T/bin:$PATH" FAKE_LOG="$T/log"
printf 'record_id\tfield\tsource_path\texpected\tpattern\nR1\tf\tp\tv\tcomponent\n' > "$T/fx/expected.tsv"
echo '{"id": "R1"}' > "$T/fx/records/R1.json"
echo run > "$T/run.sssom.tsv"
H=$'record_id\tfield\trows_used\tsource_path\toutput\tpath_agrees\toutput_agrees\treason'
printf '```tsv\n%s\nR1\tf\tx:p\tp\tv\ty\ty\tok\n```\n' "$H" > "$T/good.md"
printf '%s\nR1\tf\tx:p\tp\tv\tmaybe\ty\tbad value\n' "$H" > "$T/badval.md"
J="$HERE/judge_run.sh"

FAKE_OUT="$T/good.md" bash "$J" "$T/run.sssom.tsv" "$T/out.tsv" "$T/fx" >/dev/null 2>&1; rc=$?
[ $rc = 0 ] && ok exit0_valid || bad exit0_valid "rc=$rc"
[ "$(cat "$T/out.tsv" 2>/dev/null)" = "$H"$'\n'$'R1\tf\tx:p\tp\tv\ty\ty\tok' ] && ok fence_stripped || bad fence_stripped "$(cat "$T/out.tsv" 2>/dev/null)"
[ "$(cat "$T/log.files")" = $'./fixtures/expected.tsv\n./fixtures/records/R1.json\n./run.sssom.tsv' ] && ok judge_sees_only_run_and_fixtures || bad judge_sees_only_run_and_fixtures "$(cat "$T/log.files")"
grep -q -- '-s read-only' "$T/log.args" && ok read_only || bad read_only "$(cat "$T/log.args")"
grep -q '{[A-Z_]*}' "$T/log.prompt" && bad placeholders_filled "$(grep -o '{[A-Z_]*}' "$T/log.prompt" | head -1)" || ok placeholders_filled
grep -q 'run.sssom.tsv' "$T/log.prompt" && ok prompt_names_run || bad prompt_names_run "no run.sssom.tsv in prompt"

FAKE_OUT="$T/badval.md" bash "$J" "$T/run.sssom.tsv" "$T/out2.tsv" "$T/fx" >/dev/null 2>&1; rc=$?
[ $rc = 3 ] && ok invalid_output_exit3 || bad invalid_output_exit3 "rc=$rc"
FAKE_OUT="$T/good.md" FAKE_RC=1 bash "$J" "$T/run.sssom.tsv" "$T/out3.tsv" "$T/fx" >/dev/null 2>&1; rc=$?
[ $rc = 4 ] && ok codex_failure_exit4 || bad codex_failure_exit4 "rc=$rc"
bash "$J" "$T/missing.tsv" "$T/out4.tsv" "$T/fx" >/dev/null 2>&1; rc=$?
[ $rc = 2 ] && ok missing_run_exit2 || bad missing_run_exit2 "rc=$rc"
[ -z "$(ls -d /tmp/judge-* 2>/dev/null | xargs -r -n1 sh -c 'test "$(stat -c %U "$0")" = "$(id -un)" && find "$0" -newer "'"$T/run.sssom.tsv"'" -maxdepth 0' 2>/dev/null)" ] && ok workdir_removed || bad workdir_removed "a /tmp/judge-* dir is left"
echo "passed $pass, failed $fail"; [ $fail = 0 ]
