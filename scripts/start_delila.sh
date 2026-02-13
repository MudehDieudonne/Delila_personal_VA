#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

if [[ ! -d "venv" ]]; then
  echo "[start] Missing venv. Run scripts/bootstrap_env.sh first."
  exit 1
fi

source venv/bin/activate

echo "[start] Running preflight diagnostics..."
python scripts/diagnose_system.py

echo "[start] Launching Delila..."
python main.py
