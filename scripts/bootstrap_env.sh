#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

if [[ ! -d "venv" ]]; then
  echo "[bootstrap] Creating virtual environment..."
  python3 -m venv venv
fi

echo "[bootstrap] Activating virtual environment..."
source venv/bin/activate

echo "[bootstrap] Upgrading pip tooling..."
python -m pip install --upgrade pip wheel setuptools

echo "[bootstrap] Installing Python dependencies..."
python -m pip install -r requirements.txt

if [[ "${DELILA_INSTALL_HEAVY:-0}" == "1" ]]; then
  echo "[bootstrap] Installing heavy AI dependencies (Whisper/Torch)..."
  python -m pip install -r requirements-heavy.txt
else
  echo "[bootstrap] Skipping heavy AI dependencies. Set DELILA_INSTALL_HEAVY=1 to install."
fi

if [[ -d "ui" ]]; then
  echo "[bootstrap] Installing UI dependencies..."
  if [[ -f "ui/package-lock.json" ]]; then
    (cd ui && npm ci)
  else
    (cd ui && npm install)
  fi
fi

echo "[bootstrap] Running diagnostics..."
python scripts/diagnose_system.py || true

echo "[bootstrap] Completed."
