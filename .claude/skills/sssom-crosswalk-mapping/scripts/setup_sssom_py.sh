#!/usr/bin/env bash
# Install sssom-py (PyPI "sssom", the reference SSSOM toolkit from github.com/mapping-commons/sssom-py) into a
# local venv, pinned by assets/requirements-sssom-py.txt. Uses uv when it is installed, else python3 -m venv + pip.
# Usage: setup_sssom_py.sh [VENV_DIR]   (default .venv)      Then: VENV_DIR/bin/sssom validate FILE.sssom.tsv
set -euo pipefail
REQ="$(cd "$(dirname "${BASH_SOURCE[0]}")/../assets" && pwd)/requirements-sssom-py.txt"
V="${1:-.venv}"
if command -v uv >/dev/null; then
  [ -x "$V/bin/python" ] || uv venv "$V"
  uv pip install --python "$V/bin/python" -r "$REQ"
else
  [ -x "$V/bin/pip" ] || python3 -m venv "$V"   # fails without ensurepip: install uv or python3-venv
  "$V/bin/pip" install --disable-pip-version-check --prefer-binary -r "$REQ"
fi
"$V/bin/sssom" --version
