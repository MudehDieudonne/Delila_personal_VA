#!/usr/bin/env bash
set -euo pipefail

# Arise Delila - Sovereign Orchestration Script
# Launches the Royal Dashboard and the Queen's Colony Brain.

# Set colors for the King's eyes
GOLD='\033[0;33m'
NC='\033[0m' # No Color

echo -e "${GOLD}👑 Arise Delila: Initializing Sovereign Systems...${NC}"

if [[ ! -d "venv" ]]; then
  echo "❌ Python virtualenv not found. Run: ./scripts/bootstrap_env.sh"
  exit 1
fi

# 1. Start the Royal Dashboard (Vite)
echo -e "📡 Starting Royal Dashboard..."
(cd ui && npm run dev -- --port 3000) &
UI_PID=$!

# 2. Wait for the Dashboard to warm up
sleep 2

# 3. Start the Queen's Colony Brain (Python)
echo -e "🧠 Awakening the Queen's Brain..."
source venv/bin/activate
python scripts/diagnose_system.py || true
python main.py

# Cleanup on exit
trap "kill $UI_PID" EXIT
