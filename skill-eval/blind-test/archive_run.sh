#!/usr/bin/env bash
# Copy the outputs of one blind run into the repository. Usage (from the repository root):
#   bash skill-eval/blind-test/archive_run.sh <agent> <logdir> <dest>
#   e.g. bash skill-eval/blind-test/archive_run.sh codex ~/.cache/gbh-bench/iter3 skill-eval/blind-test/runs/iteration-3/codex
# The run folder is read from <logdir>/<agent>.meta (written by run_blind.sh). Copied, flat into <dest>: NOTES.md,
# the built *.sssom.tsv, curation*.tsv and coverage_report*.md (not the frozen snapshots in versions/, not the skill
# copy), and for Codex (codex, codex-astra) its final message, plus RUN.meta (status= and inputs_sha256= from the meta). Exit 4: no outputs. The run folder is data: nothing in it is executed.
set -euo pipefail
agent="$1"; logdir="$2"; dest="$3"
src="$(sed -n 's/^dir=//p' "$logdir/$agent.meta")"; src="${src%/}"
[ -d "$src" ] || { echo "run folder not found: $src" >&2; exit 2; }
[ -d "$dest" ] && [ -n "$(ls -A "$dest")" ] && { echo "destination not empty: $dest" >&2; exit 3; }
files=()                       # collect and check first, so a failure leaves no half-filled destination
while IFS= read -r -d '' f; do
  for g in "${files[@]+"${files[@]}"}"; do
    [ "$(basename "$g")" = "$(basename "$f")" ] && { echo "two outputs named $(basename "$f"); copy them by hand" >&2; exit 3; }
  done
  files+=("$f")
done < <(find "$src" \( -path "$src/.claude" -o -path "$src/.agents" -o -name versions \) -prune -o -type f \
           \( -name NOTES.md -o -name '*.sssom.tsv' -o -name 'curation*.tsv' -o -name 'coverage_report*.md' \) -print0)
[ "${#files[@]}" -gt 0 ] || { echo "$agent: 0 files found in $src; nothing archived (the run produced no outputs)" >&2; exit 4; }
mkdir -p "$dest"
n=0
for f in "${files[@]+"${files[@]}"}"; do cp "$f" "$dest/"; n=$((n + 1)); done
case $agent in codex|codex-astra) if [ -f "$logdir/$agent-final.md" ]; then cp "$logdir/$agent-final.md" "$dest/final-message.md"; n=$((n + 1)); fi ;; esac
sed -n -e '/^status=/p' -e '/^inputs_sha256=/p' "$logdir/$agent.meta" > "$dest/RUN.meta"
echo "$agent: $n files from $src to $dest"
