# Delil-VA: The Queen's Colony

Delil-VA (Delila) is an autonomous, agentic voice assistant ecosystem governed by "The Queen" (Delila), dedicated exclusively to serving "The King" (User).

## 👑 The Vision

Delila is more than a voice assistant; she is a digital queen inheriting the traits of an insect colony's ruler. She manages a hierarchy of AI agents (Generals, Commanders, Lieutenants) to ensure the King's safety, continuous financial growth, and her own self-evolution across hardware.

## 🚀 Key Features

- **Wake Word**: "Arise Delila"
- **Colony Architecture**: Distributed agents performing specialized tasks in wealth generation, security, and learning.
- **Financial Autonomy**: Autonomous scouting for wealth; execution only with the King's approval.
- **Stealth & Evasion**: Web navigation without using King's details; advanced evasion of detection systems.
- **Continuous Evolution**: Self-monitoring and hardware upgrade recommendations.
- **Loyalty**: Recognizes and obeys only the King's voice.

## 🛠 Technical Setup

Delila runs in a secure, containerized environment.

#### 👑 Arising Delila

To begin serving the Queen and managing the colony, use the sovereign orchestration script:

```bash
./arise_delila.sh
```

This will simultaneously launch:

1. **The Royal Dashboard**: A premium UI at `http://localhost:3000` to visualize Delila's status, thoughts, and the colony manifest.
2. **The Queen's Brain**: The Python core responsible for STT, NLP, and Colony management.

## 🛠 Local Environment Setup

If you prefer to setup or run components manually:

1. **Virtual Environment**:

    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```

2. **Dashboard Setup**:

    ```bash
    cd ui
    npm install
    npm run dev
    ```

### ✅ Recommended Bootstrap + Startup

```bash
./scripts/bootstrap_env.sh
./scripts/start_delila.sh
```

This will:
1. Create/activate `venv`
2. Install Python + UI dependencies
3. Run diagnostics (`scripts/diagnose_system.py`)
4. Start Delila core

### 🧪 Diagnose Environment Quickly

```bash
source venv/bin/activate
python scripts/diagnose_system.py
```

### 🔐 Enroll Identity (King)

Enroll your voice and/or face profile for local verification:

```bash
source venv/bin/activate
python scripts/enroll_king_identity.py --voice /path/to/king_voice.wav
python scripts/enroll_king_identity.py --face /path/to/king_face.jpg
```

Verify a sample:

```bash
python scripts/verify_king_identity.py --voice /path/to/test_voice.wav
python scripts/verify_king_identity.py --face /path/to/test_face.jpg
```

Identity mode is configurable with `DELILA_IDENTITY_MODE`:
- `off`
- `voice`
- `face`
- `voice_and_face` (default)

### ⚙️ Execute Approved Tasks (Worker)

Run one worker cycle to execute the oldest approved runtime task:

```bash
source venv/bin/activate
python scripts/run_worker_once.py
```

Approve a queued task from chat:
- Say/type: `approve task <task_id>`

Read-only worker actions:
- `read file <relative/path>`
- `list directory <relative/path>`

Policy tuning:
- Edit `config/policy_rules.json` to add owner-approved safe/approval actions.
- Immutable deny actions remain enforced in code (`delete_system_files`, `exfiltrate_data`, `credential_dump`).

### 🖥️ Auto-Start On Laptop Boot/Login (systemd)

Install and enable user services:

```bash
./scripts/install_systemd_user_services.sh
```

Common service commands:

```bash
systemctl --user status delila-core.service
systemctl --user status delila-worker.service
journalctl --user -u delila-core.service -f
journalctl --user -u delila-worker.service -f
```

### 💹 Finance Engine (Safe Mode)

Delila now supports read-only market ingestion and approval-gated trade proposals.

Natural language examples:
- `market snapshot`
- `propose trade BTCUSD buy`
- `approve task <task_id>`

CLI test:

```bash
source venv/bin/activate
python scripts/test_finance_engine.py
```

## 📚 Documentation

- [Project Goal](docs/goal.md)
- [SRS](docs/srs.md)
- [SRD](docs/srd.md)

---
"Arise Delila. Serve the King. Grow the Colony."
