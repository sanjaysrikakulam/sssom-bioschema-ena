#!/usr/bin/env bash
# Transfer judge for one blind run: Codex, read-only, in a temp folder that holds only the run's SSSOM file and the
# fixtures (never the reference). Usage (from anywhere):
#   bash skill-eval/blind-test/judge_run.sh RUN.sssom.tsv OUT.tsv [FIXTURES_DIR]   (default fixtures/erc000053)
# Exit: 0 ok (OUT valid for score_transfer.py) · 2 bad input · 3 judge output invalid (kept as OUT.raw) · 4 codex failed
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
[ $# -ge 2 ] || { echo "usage: judge_run.sh RUN.sssom.tsv OUT.tsv [FIXTURES_DIR]" >&2; exit 2; }
run="$1"; out="$2"; fx="${3:-$HERE/fixtures/erc000053}"
[ -f "$run" ] || { echo "judge_run.sh: no run file $run" >&2; exit 2; }
[ -f "$fx/expected.tsv" ] && [ -d "$fx/records" ] || { echo "judge_run.sh: no fixtures in $fx" >&2; exit 2; }
W="$(mktemp -d /tmp/judge-XXXXXXXX)"; trap 'rm -rf -- "$W"' EXIT
mkdir -p "$W/fixtures"; cp "$run" "$W/run.sssom.tsv"; cp -r "$fx/records" "$W/fixtures/"; cp "$fx/expected.tsv" "$W/fixtures/"
prompt="$(sed -e 's/{RUN_SSSOM}/run.sssom.tsv/g' -e 's/{FIXTURES}/fixtures/g' "$HERE/fixtures/judge_prompt.md")"
codex exec -s read-only --skip-git-repo-check -C "$W" -o "$W/final.md" "$prompt" < /dev/null > "$out.log" 2>&1 \
  || { echo "judge_run.sh: codex failed (log $out.log)" >&2; exit 4; }
[ -f "$W/final.md" ] || { echo "judge_run.sh: no final message (log $out.log)" >&2; exit 4; }
# Keep the TSV: drop code fences and anything before the header line.
awk 'BEGIN{h=0} /^```/{next} /^record_id\tfield\t/{h=1} h' "$W/final.md" > "$out"
if ! python3 -I "$HERE/score_transfer.py" --expected "$fx/expected.tsv" "$out" > /dev/null 2> "$out.err"; then
  cp "$W/final.md" "$out.raw"; echo "judge_run.sh: invalid judge output: $(head -1 "$out.err") (raw in $out.raw)" >&2; exit 3
fi
rm -f "$out.err"
