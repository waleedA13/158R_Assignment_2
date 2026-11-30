#!/usr/bin/env bash
# Execute a notebook in place on a fresh kernel, then export it to HTML next to it (I-17).
# Usage (repo root, inside the 3.12 venv):  bash scripts/export.sh [notebook]
# Defaults: notebook workbook.ipynb, DATA_DIR data/raw (the full data). Stops at the first error,
# so a cell that fails leaves no HTML behind.
set -euo pipefail
cd "$(dirname "$0")/.."
NOTEBOOK="${1:-workbook.ipynb}"
export DATA_DIR="${DATA_DIR:-data/raw}"

jupyter nbconvert --to notebook --execute --inplace "$NOTEBOOK"
jupyter nbconvert --to html "$NOTEBOOK"
