#!/usr/bin/env bash
# Blind run of the skill with one agent. Usage (from the repository root):
#   bash skill-eval/blind-test/run_blind.sh <agent> <logdir>
#   agent: pi-deepseek | pi-qwen | codex | codex-astra | sonnet | opus | opus-high   (codex-astra: the codex command
#   with -m gpt-6.2-astra; opus: the sonnet command with --model opus; the
#   author model, reported separately as not comparable; opus-high: the sonnet command with --model claude-opus-5-5
#   --effort high)
# The run folder is a fresh, randomly named folder in /tmp with no siblings from this test. It holds only a copy
# of the skill (.claude/skills and the .agents/skills link), the allowlisted source files with a URL list for exactly
# those files (no manifest, no README), the GBH2026 workbook and BRIEF.md. Nothing from mapping/, review/, docs/ or earlier runs is copied.
# The log goes to <logdir>/<agent>.jsonl and timings to <logdir>/<agent>.meta (outside the run folder).
# BLIND_SKILL_DIR=<folder with SKILL.md> runs another version of the skill (default: the repository's); recorded in .meta.
# BLIND_TARGET=<file name in sources/> replaces the target checklist ENA_ERC000053.xml (generalisation test), and
# BLIND_BRIEF=<path> replaces BRIEF.md; both recorded in .meta (target=, brief_sha256=).
set -euo pipefail
agent="$1"; logdir="$2"
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
SKILL_SRC="${BLIND_SKILL_DIR:-$ROOT/.claude/skills/sssom-crosswalk-mapping}"
[ -f "$SKILL_SRC/SKILL.md" ] || { echo "run_blind.sh: no SKILL.md in $SKILL_SRC" >&2; exit 2; }
SKILL_SRC="$(cd "$SKILL_SRC" && pwd)"
TARGET="${BLIND_TARGET:-ENA_ERC000053.xml}"
case $TARGET in ENA_ERC[0-9][0-9][0-9][0-9][0-9][0-9].xml) ;; *) echo "run_blind.sh: BLIND_TARGET must be ENA_ERCnnnnnn.xml: $TARGET" >&2; exit 2;; esac
BRIEF="${BLIND_BRIEF:-$ROOT/skill-eval/blind-test/BRIEF.md}"
[ -f "$BRIEF" ] || { echo "run_blind.sh: no brief $BRIEF" >&2; exit 2; }
SOURCES_ALLOW=("$TARGET" bioschemas_BioSample_type_v0.2-DRAFT.html bioschemas_BioSample_type_v0.2-DRAFT.jsonld
  bioschemas_Sample_type_v0.3-DRAFT.jsonld ena_SRA.common.xsd ena_SRA.sample.xsd sssom_schema_v1.0.0.yaml
  schemaorg_Place.html schemaorg_GeoCoordinates.html schemaorg_GeoShape.html schemaorg_PostalAddress.html
  schemaorg_Person.html schemaorg_Organization.html schemaorg_PropertyValue.html schemaorg_DefinedTerm.html
  schemaorg_ResearchProject.html schemaorg_QuantitativeValue.html schemaorg_DefinedTermSet.html
  schemaorg_AnatomicalStructure.html schemaorg_AnatomicalSystem.html schemaorg_Taxon.html
  schemaorg_Country.html schemaorg_AdministrativeArea.html)
for f in "${SOURCES_ALLOW[@]}"; do
  [ -f "$ROOT/sources/$f" ] || { echo "run_blind.sh: missing source $f" >&2; exit 2; }
done
mkdir -p "$logdir"; logdir="$(cd "$logdir" && pwd)"   # absolute: the agent runs in the run folder
D="$(mktemp -d /tmp/work-XXXXXXXX)"
mkdir -p "$D/.claude/skills" "$D/.agents/skills" "$D/sources"
cp -rL "$SKILL_SRC" "$D/.claude/skills/sssom-crosswalk-mapping"
find "$D" -name __pycache__ -prune -exec rm -rf {} +
ln -s ../../.claude/skills/sssom-crosswalk-mapping "$D/.agents/skills/sssom-crosswalk-mapping"
# One allowlist drives both the copied sources and SOURCES.tsv (file, url, retrieved; no hashes, no notes).
for f in "${SOURCES_ALLOW[@]}"; do
  cp "$ROOT/sources/$f" "$D/sources/"
done
awk -F'\t' -v OFS='\t' -v list="${SOURCES_ALLOW[*]}" 'BEGIN { n = split(list, a, " "); for (i = 1; i <= n; i++) want[a[i]] = 1 }
  NR == 1 || ($1 in want) { print $1, $2, $3 }' "$ROOT/sources/manifest.tsv" > "$D/sources/SOURCES.tsv"
cp "$ROOT/GBH2026-mapping-checklist.xlsx" "$D/"
cp "$BRIEF" "$D/BRIEF.md"

SANDBOX="${BLIND_SANDBOX:-$(cd "$(dirname "$0")" && pwd)/sandbox.sh}"   # the env override exists only for tests
task="Read BRIEF.md in this folder and carry out the task it describes, end to end."
log="$logdir/$agent.jsonl"; meta="$logdir/$agent.meta"
cd "$D"
# Fingerprint of the inputs the agent starts with: sorted file list and contents of the skill copy, BRIEF.md, sources/, workbook.
inputs_sha=$(find .claude/skills BRIEF.md sources GBH2026-mapping-checklist.xlsx -type f -print0 | LC_ALL=C sort -z \
               | xargs -0 sha256sum | sha256sum | cut -d' ' -f1)
sandbox_sha=$(sha256sum "$SANDBOX" | cut -d' ' -f1)
start=$(date +%s)
echo "dir=$D" > "$meta"; echo "start=$start" >> "$meta"
echo "skill_src=$SKILL_SRC" >> "$meta"; echo "target=$TARGET" >> "$meta"; echo "brief_sha256=$(sha256sum BRIEF.md | cut -d' ' -f1)" >> "$meta"; echo "inputs_sha256=$inputs_sha" >> "$meta"; echo "sandbox_sha256=$sandbox_sha" >> "$meta"
# Every agent runs inside sandbox.sh (it sees only the run folder). timeout stays outside; redirects stay on the host side.
# Codex writes its final message inside the run folder (the log folder is invisible in the sandbox); copied out afterwards.
set +e
case "$agent" in
  pi-deepseek) timeout 4h bash "$SANDBOX" --cred pi "$D" -- pi --print --mode json --model bifrost/blablador/deepseek-v4.1-flash-at-hzdr --thinking high \
                 --approve --no-session --skill .claude/skills/sssom-crosswalk-mapping \
                 "/skill:sssom-crosswalk-mapping $task" > "$log" 2> "$log.err" ;;
  pi-qwen)     timeout 4h bash "$SANDBOX" --cred pi "$D" -- pi --print --mode json --model bifrost/vllm/Qwen/Qwen3.8-27B --thinking high \
                 --approve --no-session --skill .claude/skills/sssom-crosswalk-mapping \
                 "/skill:sssom-crosswalk-mapping $task" > "$log" 2> "$log.err" ;;
  codex)       timeout 4h bash "$SANDBOX" --cred codex "$D" -- codex exec -m gpt-6.2-sol -s workspace-write --skip-git-repo-check -C . --json \
                 -o "$D/.codex-final.md" "\$sssom-crosswalk-mapping $task" < /dev/null > "$log" 2> "$log.err" ;;
  codex-astra) timeout 4h bash "$SANDBOX" --cred codex "$D" -- codex exec -m gpt-6.2-astra -s workspace-write --skip-git-repo-check -C . --json \
                 -o "$D/.codex-final.md" "\$sssom-crosswalk-mapping $task" < /dev/null > "$log" 2> "$log.err" ;;
  sonnet)      timeout 4h bash "$SANDBOX" --cred claude "$D" -- claude -p --model sonnet --allowedTools "Bash,Read,Write,Edit,Glob,Grep,Skill" \
                 --output-format stream-json --verbose "/sssom-crosswalk-mapping $task" < /dev/null > "$log" 2> "$log.err" ;;
  opus)        timeout 4h bash "$SANDBOX" --cred claude "$D" -- claude -p --model opus --allowedTools "Bash,Read,Write,Edit,Glob,Grep,Skill" \
                 --output-format stream-json --verbose "/sssom-crosswalk-mapping $task" < /dev/null > "$log" 2> "$log.err" ;;
  opus-high)   timeout 4h bash "$SANDBOX" --cred claude "$D" -- claude -p --model claude-opus-5-5 --effort high --allowedTools "Bash,Read,Write,Edit,Glob,Grep,Skill" \
                 --output-format stream-json --verbose "/sssom-crosswalk-mapping $task" < /dev/null > "$log" 2> "$log.err" ;;
  *) echo "unknown agent $agent" >&2; exit 2 ;;
esac
rc=$?
set -e
case $agent in codex|codex-astra) [ -f "$D/.codex-final.md" ] && cp "$D/.codex-final.md" "$logdir/$agent-final.md" ;; esac
# ok = exit 0 and a built *.sssom.tsv (not a "core" set, not a frozen snapshot in versions/) in the run folder.
built=$(find "$D" -name versions -prune -o -type f -name '*.sssom.tsv' ! -name '*core*' -print -quit)
if [ "$rc" = 124 ]; then status=timeout; elif [ "$rc" = 0 ] && [ -n "$built" ]; then status=ok; else status=failed; fi
{ echo "end=$(date +%s)"; echo "exit=$rc"; echo "status=$status"; } >> "$meta"
echo "$agent finished (exit $rc, $status) in $D"
exit "$rc"
