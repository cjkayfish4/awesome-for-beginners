#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/.github/scripts"

cd "${ROOT}"

echo "==> Installing Python dependencies"
pip install -q -r .github/scripts/requirements.txt

echo "==> Validating data.json"
python3 .github/scripts/validate_data.py

echo "==> Running unit tests"
pytest .github/scripts

echo "==> Render dry-run"
python3 - <<'PY'
from pathlib import Path
from afb.io import load_data
from afb.render import render_readme

preview = Path("/tmp/README.preview.md")
render_readme(load_data(), preview)
print(f"Rendered preview to {preview} ({preview.stat().st_size} bytes)")
PY

echo "==> All checks passed"
