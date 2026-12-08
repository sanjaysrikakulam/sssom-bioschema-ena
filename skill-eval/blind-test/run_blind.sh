#!/usr/bin/env bash
# Blind run of the skill with one agent. Usage (from the repository root):
#   bash skill-eval/blind-test/run_blind.sh <agent> <logdir>
#   agent: pi-deepseek | pi-qwen | codex | sonnet
# The run folder is a fresh, randomly named folder in /tmp with no siblings from this test. It holds only a copy
# of the skill (.claude/skills and the .agents/skills link), the raw source files with a URL list (no manifest,
# no README), the GBH2026 workbook and BRIEF.md. Nothing from mapping/, review/, docs/ or earlier runs is copied.
# The log goes to <logdir>/<agent>.jsonl and timings to <logdir>/<agent>.meta (outside the run folder).
set -euo pipefail
agent="$1"; logdir="$2"
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
mkdir -p "$logdir"; logdir="$(cd "$logdir" && pwd)"   # absolute: the agent runs in the run folder
D="$(mktemp -d /tmp/work-XXXXXXXX)"
mkdir -p "$D/.claude/skills" "$D/.agents/skills" "$D/sources"
cp -rL "$ROOT/.claude/skills/sssom-crosswalk-mapping" "$D/.claude/skills/"
find "$D" -name __pycache__ -prune -exec rm -rf {} +
ln -s ../../.claude/skills/sssom-crosswalk-mapping "$D/.agents/skills/sssom-crosswalk-mapping"
for f in ENA_ERC000053.xml bioschemas_BioSample_type_v0.2-DRAFT.html bioschemas_BioSample_type_v0.2-DRAFT.jsonld \
         bioschemas_Sample_type_v0.3-DRAFT.jsonld ena_SRA.common.xsd ena_SRA.sample.xsd sssom_schema_v1.0.0.yaml; do
  cp "$ROOT/sources/$f" "$D/sources/"
done
cut -f1-3 "$ROOT/sources/manifest.tsv" > "$D/sources/SOURCES.tsv"
cp "$ROOT/GBH2026-mapping-checklist.xlsx" "$D/"
cp "$ROOT/skill-eval/blind-test/BRIEF.md" "$D/BRIEF.md"

task="Read BRIEF.md in this folder and carry out the task it describes, end to end."
log="$logdir/$agent.jsonl"; meta="$logdir/$agent.meta"
start=$(date +%s)
echo "dir=$D" > "$meta"; echo "start=$start" >> "$meta"
cd "$D"
set +e
case "$agent" in
  pi-deepseek) timeout 4h pi --print --mode json --model bifrost/blablador/deepseek-v4.1-flash-at-hzdr --thinking high \
                 --approve --no-session --skill .claude/skills/sssom-crosswalk-mapping \
                 "/skill:sssom-crosswalk-mapping $task" > "$log" 2> "$log.err" ;;
  pi-qwen)     timeout 4h pi --print --mode json --model bifrost/vllm/Qwen/Qwen3.8-27B --thinking high \
                 --approve --no-session --skill .claude/skills/sssom-crosswalk-mapping \
                 "/skill:sssom-crosswalk-mapping $task" > "$log" 2> "$log.err" ;;
  codex)       timeout 4h codex exec -m gpt-6.2-sol -s workspace-write --skip-git-repo-check -C . --json \
                 -o "$logdir/codex-final.md" "\$sssom-crosswalk-mapping $task" < /dev/null > "$log" 2> "$log.err" ;;
  sonnet)      timeout 4h claude -p --model sonnet --allowedTools "Bash,Read,Write,Edit,Glob,Grep,Skill" \
                 --output-format stream-json --verbose "/sssom-crosswalk-mapping $task" < /dev/null > "$log" 2> "$log.err" ;;
  *) echo "unknown agent $agent" >&2; exit 2 ;;
esac
rc=$?
echo "end=$(date +%s)" >> "$meta"; echo "exit=$rc" >> "$meta"
echo "$agent finished (exit $rc) in $D"
