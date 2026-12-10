#!/usr/bin/env bash
# Real-sandbox checks for sandbox.sh: each allow/deny decision is one probe run inside the sandbox.
# Usage (from the repository root): bash skill-eval/blind-test/test_sandbox.sh      Exit 0 = every probe passed.
set -uo pipefail
S="$(cd "$(dirname "$0")" && pwd)/sandbox.sh"
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
run=$(mktemp -d /tmp/sbxtest-XXXXXXXX); trap 'rm -rf -- "$run"' EXIT
fail=0
probe() {  # probe NAME CRED SHELL-COMMAND: the command must exit 0 inside the sandbox
  if bash "$S" --cred "$2" "$run" -- /bin/sh -c "$3" >/dev/null 2>&1; then echo "PASS $1"; else echo "FAIL $1"; fail=1; fi
}
expect_exit() {  # expect_exit NAME CODE ARGS...: sandbox.sh itself must exit with CODE
  local n=$1 want=$2; shift 2; bash "$S" "$@" >/dev/null 2>&1; local got=$?
  if [ "$got" = "$want" ]; then echo "PASS $n"; else echo "FAIL $n (exit $got, want $want)"; fail=1; fi
}
# deny: nothing of the repository, the home folder or earlier runs is visible
probe repo-hidden        pi "test ! -e '$REPO/AGENTS.md' && test ! -e '$REPO/mapping'"
probe projects-hidden    pi "test ! -e '$HOME/projects'"
probe bench-logs-hidden  pi "test ! -e '$HOME/.cache/gbh-bench'"
probe claude-cfg-hidden  claude "test ! -e '$HOME/.claude-work' && test ! -e '$HOME/.claude'"
probe codex-cfg-hidden   codex "test ! -e '$HOME/.codex'"
probe pi-cfg-hidden      pi "test ! -e '$HOME/.pi'"
probe old-runs-hidden    pi "! ls -d /tmp/work-* >/dev/null 2>&1"
probe home-only-tools    pi "test -z \"\$(ls -A '$HOME' | grep -v -x -e .local -e node_modules -e miniforge3)\""
probe env-cleared        pi "test -z \"\${HERDR_SOCKET_PATH:-}\" && test -z \"\${CLAUDE_CODE_ENTRYPOINT:-}\""
# only the scratch copy of the named agent's login is present
probe claude-login-copy  claude "test -r \"\$CLAUDE_CONFIG_DIR/.credentials.json\" && test \"\$(ls -A \"\$CLAUDE_CONFIG_DIR\")\" = .credentials.json"
probe codex-login-copy   codex "test -r \"\$CODEX_HOME/auth.json\" && test \"\$(ls -A \"\$CODEX_HOME\")\" = auth.json"
probe pi-no-claude-login pi "test -z \"\${CLAUDE_CONFIG_DIR:-}\" && ! ls /tmp/sbxcfg-*/claude >/dev/null 2>&1"
# allow: the run folder is writable and the write reaches the host; writes elsewhere do not
probe run-writable       pi "echo ok > '$run/probe.txt'"
if [ "$(cat "$run/probe.txt" 2>/dev/null)" = ok ]; then echo "PASS run-write-reaches-host"; else echo "FAIL run-write-reaches-host"; fail=1; fi
probe home-write-local   pi "touch '$HOME/sbx-probe'"
if [ ! -e "$HOME/sbx-probe" ]; then echo "PASS home-write-not-on-host"; else echo "FAIL home-write-not-on-host"; rm -f "$HOME/sbx-probe"; fail=1; fi
probe usr-readonly       pi "! touch /usr/sbx-probe 2>/dev/null"
# tools and network work
probe python3            pi "python3 -I -c pass"
probe claude-cli         claude "claude --version"
probe codex-cli          codex "codex --version"
probe pi-cli             pi "pi --version"
probe dns                pi "getent hosts api.openai.com"
# usage errors start nothing
expect_exit bad-cred     2 --cred other "$run" -- true
expect_exit run-not-tmp  2 --cred pi "$REPO" -- true
expect_exit no-separator 2 --cred pi "$run" true
exit $fail
