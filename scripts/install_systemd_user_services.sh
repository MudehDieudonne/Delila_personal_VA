#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SYSTEMD_USER_DIR="${HOME}/.config/systemd/user"

mkdir -p "$SYSTEMD_USER_DIR"

echo "[systemd] Installing user services..."
cp "${ROOT_DIR}/deploy/systemd/delila-core.service" "${SYSTEMD_USER_DIR}/delila-core.service"
cp "${ROOT_DIR}/deploy/systemd/delila-worker.service" "${SYSTEMD_USER_DIR}/delila-worker.service"

echo "[systemd] Reloading daemon..."
systemctl --user daemon-reload

echo "[systemd] Enabling services..."
systemctl --user enable delila-core.service delila-worker.service

echo "[systemd] To auto-start services at boot without active login session, run:"
echo "  sudo loginctl enable-linger ${USER}"

echo "[systemd] Starting services now..."
systemctl --user restart delila-core.service delila-worker.service

echo "[systemd] Service status:"
systemctl --user --no-pager --full status delila-core.service || true
systemctl --user --no-pager --full status delila-worker.service || true
