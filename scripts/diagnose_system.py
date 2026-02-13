#!/usr/bin/env python3
"""
Delila local diagnostics utility.

Runs fast checks to identify missing dependencies, configuration gaps,
and service availability before launching main.py.
"""

import importlib
import os
import shutil
import socket
from pathlib import Path


def check_env():
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except Exception:
        env_path = Path.cwd() / ".env"
        if env_path.exists():
            for line in env_path.read_text().splitlines():
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                os.environ.setdefault(key.strip(), value.strip())
    access_key = os.getenv("PICOVOICE_ACCESS_KEY") or os.getenv("PORCUPINE_ACCESS_KEY")
    if access_key:
        return True, "Wake-word access key found"
    return False, "Missing PICOVOICE_ACCESS_KEY or PORCUPINE_ACCESS_KEY"


def check_ollama(host="127.0.0.1", port=11434, timeout=1.0):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.connect((host, port))
        return True, "Ollama reachable at 127.0.0.1:11434"
    except PermissionError:
        return False, "Socket checks are blocked in this environment (cannot verify Ollama reachability)"
    except OSError:
        return False, "Ollama not reachable (rule-based fallback will be used)"
    finally:
        try:
            sock.close()
        except Exception:
            pass


def check_import(module_name):
    try:
        importlib.import_module(module_name)
        return True, f"Python module '{module_name}' available"
    except Exception as exc:
        return False, f"Python module '{module_name}' missing/broken: {exc}"


def check_binary(binary):
    if shutil.which(binary):
        return True, f"Binary '{binary}' found"
    return False, f"Binary '{binary}' not found in PATH"


def check_filesystem():
    base = Path.home() / ".delila"
    try:
        (base / "memory").mkdir(parents=True, exist_ok=True)
        (base / "vision" / "snapshots").mkdir(parents=True, exist_ok=True)
        return True, f"Filesystem writable at {base}"
    except Exception as exc:
        return False, f"Cannot create/read required directories under {base}: {exc}"


def check_identity_profiles():
    identity_home = os.environ.get("DELILA_HOME")
    if identity_home:
        base = Path(identity_home).expanduser() / "identity"
    else:
        base = Path.home() / ".delila" / "identity"

    voice_profile = base / "voice_profile.json"
    face_profile = base / "face_profile.json"
    if voice_profile.exists() or face_profile.exists():
        return True, f"Identity profile found at {base}"
    return False, f"No identity profile enrolled at {base}"


def run():
    checks = [
        ("Env", check_env),
        ("Filesystem", check_filesystem),
        ("Identity", check_identity_profiles),
        ("Ollama", check_ollama),
        ("Import whisper", lambda: check_import("whisper")),
        ("Import requests", lambda: check_import("requests")),
        ("Import bs4", lambda: check_import("bs4")),
        ("Import flask_socketio", lambda: check_import("flask_socketio")),
        ("Import cv2", lambda: check_import("cv2")),
        ("Import pyautogui", lambda: check_import("pyautogui")),
        ("Binary curl", lambda: check_binary("curl")),
        ("Binary arecord", lambda: check_binary("arecord")),
        ("Binary aplay", lambda: check_binary("aplay")),
        ("Binary piper", lambda: check_binary("piper")),
    ]

    print("=== Delila Diagnostics ===")
    failures = []
    warnings = []

    for label, fn in checks:
        ok, message = fn()
        status = "OK" if ok else "WARN"
        print(f"[{status}] {label}: {message}")
        if not ok:
            if label in {"Env", "Filesystem"}:
                failures.append((label, message))
            else:
                warnings.append((label, message))

    print("\n=== Summary ===")
    print(f"Critical failures: {len(failures)}")
    print(f"Warnings: {len(warnings)}")

    if failures:
        print("System is not ready for full startup. Fix critical failures first.")
        return 1

    if warnings:
        print("System can start with degraded capabilities.")
    else:
        print("System is ready.")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
