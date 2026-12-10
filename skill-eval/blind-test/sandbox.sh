#!/usr/bin/env bash
# sandbox.sh: run one agent command inside a bubblewrap (bwrap) sandbox that sees only the run folder.
# Usage: bash skill-eval/blind-test/sandbox.sh --cred claude|codex|pi RUN_DIR -- cmd args...
#
# Inside the sandbox:
#   - an empty root; /usr, the /bin /lib symlinks and a few /etc files (DNS, TLS certificates, users) read-only;
#   - an empty /tmp and an empty home folder (nothing of the real home: no repository, no agent configs,
#     no caches, no keys);
#   - the agent tools read-only (TOOLS below);
#   - RUN_DIR read-write (the only place the agent can work), and a scratch config folder read-write holding a
#     copy of the login files of the one agent named by --cred (nothing else of its config: no memories, history,
#     plugins, hooks or user instructions);
#   - the host network (the model APIs need it); all other namespaces are new (no host processes, no IPC).
# The environment is cleared; only PATH, HOME, TMPDIR, LANG, TERM and the agent's config variable are set.
# Exit: 2 on a usage error (nothing started), otherwise the command's exit code.
set -euo pipefail
die() { echo "sandbox.sh: $*" >&2; exit 2; }
command -v bwrap >/dev/null || die "bwrap is not installed"
[ "${1:-}" = --cred ] || die "usage: sandbox.sh --cred claude|codex|pi RUN_DIR -- cmd args..."
cred=${2:-}; run=${3:-}; [ "${4:-}" = -- ] || die "missing -- before the command"; shift 4
[ $# -gt 0 ] || die "no command"
case $cred in claude|codex|pi) ;; *) die "--cred must be claude, codex or pi";; esac
[ -d "$run" ] || die "RUN_DIR is not a directory: $run"
run=$(readlink -f -- "$run")
case $run in /tmp/?*) ;; *) die "RUN_DIR must be a folder under /tmp: $run";; esac

TOOLS=("$HOME/.local/bin" "$HOME/.local/share/claude/versions" "$HOME/node_modules" "$HOME/miniforge3/envs/delegate")

cfg=$(mktemp -d /tmp/sbxcfg-XXXXXXXX); chmod 700 "$cfg"
trap 'rm -rf -- "$cfg"' EXIT
envs=()
case $cred in
  claude) mkdir -m 700 "$cfg/claude"; cp -- "$HOME/.claude-work/.credentials.json" "$cfg/claude/"
          envs=(--setenv CLAUDE_CONFIG_DIR "$cfg/claude");;
  codex)  mkdir -m 700 "$cfg/codex"; cp -- "$HOME/.codex/auth.json" "$cfg/codex/"
          envs=(--setenv CODEX_HOME "$cfg/codex");;
  pi)     mkdir -p -m 700 "$cfg/pi/sessions"
          for f in auth.json models.json settings.json; do
            [ -f "$HOME/.pi/agent/$f" ] && cp -- "$HOME/.pi/agent/$f" "$cfg/pi/"
          done
          envs=(--setenv PI_CODING_AGENT_DIR "$cfg/pi");;
esac

args=(--unshare-all --share-net --die-with-parent --tmpfs / --dev /dev --proc /proc --ro-bind /usr /usr)
for p in /bin /sbin /lib /lib64; do
  if [ -L "$p" ]; then args+=(--symlink "$(readlink -- "$p")" "$p"); elif [ -d "$p" ]; then args+=(--ro-bind "$p" "$p"); fi
done
for f in resolv.conf hosts nsswitch.conf passwd group ssl ca-certificates ld.so.cache localtime alternatives; do
  [ -e "/etc/$f" ] && args+=(--ro-bind "/etc/$f" "/etc/$f")
done
args+=(--tmpfs /tmp --tmpfs "$HOME")
for t in "${TOOLS[@]}"; do [ -e "$t" ] && args+=(--ro-bind "$t" "$t"); done
args+=(--bind "$run" "$run" --bind "$cfg" "$cfg")
args+=(--clearenv --setenv PATH "$HOME/.local/bin:/usr/bin" --setenv HOME "$HOME" --setenv TMPDIR "$cfg")
[ -z "${LANG:-}" ] || args+=(--setenv LANG "$LANG")
[ -z "${TERM:-}" ] || args+=(--setenv TERM "$TERM")
args+=("${envs[@]}" --chdir "$run" -- "$@")
rc=0; bwrap "${args[@]}" || rc=$?
exit "$rc"
