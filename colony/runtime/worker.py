import subprocess
from pathlib import Path

from .orchestrator import TaskOrchestrator
from .task_models import TaskStatus


class ControlledWorker:
    """
    Executes approved tasks with conservative controls.
    """

    SAFE_SHELL_PREFIXES = [
        ("ls",),
        ("pwd",),
        ("whoami",),
        ("date",),
        ("echo",),
        ("cat",),
        ("head",),
        ("tail",),
        ("wc",),
        ("rg",),
    ]

    def __init__(self, orchestrator: TaskOrchestrator):
        self.orchestrator = orchestrator
        self.workspace = Path.cwd().resolve()

    def run_once(self):
        task = self.orchestrator.get_next_approved_task()
        if not task:
            return "No approved tasks to execute."

        task_id = task["task_id"]
        self.orchestrator.update_task_status(task_id, TaskStatus.RUNNING, "Worker started.")

        try:
            result = self._execute(task["action"], task["payload"])
            self.orchestrator.update_task_status(task_id, TaskStatus.COMPLETED, result)
            return f"Task {task_id} completed."
        except Exception as exc:
            self.orchestrator.update_task_status(task_id, TaskStatus.FAILED, f"Execution failed: {exc}")
            return f"Task {task_id} failed: {exc}"

    def _execute(self, action: str, payload: str) -> str:
        action = action.lower().strip()
        if action in {"research", "summarize", "diagnose", "report", "analyze_market"}:
            return f"Logical task accepted: {action} | payload='{payload[:120]}'"

        if action == "execute_shell":
            return self._run_safe_shell(payload)

        if action == "read_file":
            return self._read_file(payload)

        if action == "list_directory":
            return self._list_directory(payload)

        if action in {"install_dependency", "modify_files", "web_post", "send_email", "financial_trade"}:
            return (
                f"Task type '{action}' is registered but not auto-executed by worker. "
                "Requires specialized executor and explicit confirmation."
            )

        return f"Unknown action '{action}' ignored by worker."

    def _run_safe_shell(self, payload: str) -> str:
        parts = payload.strip().split()
        if not parts:
            raise ValueError("Empty shell payload.")

        cmd = tuple(parts)
        allowed = any(cmd[: len(prefix)] == prefix for prefix in self.SAFE_SHELL_PREFIXES)
        if not allowed:
            raise ValueError("Shell command denied by worker allowlist.")

        proc = subprocess.run(parts, capture_output=True, text=True, timeout=15)
        if proc.returncode != 0:
            raise RuntimeError(proc.stderr.strip() or "Command failed.")
        return (proc.stdout or "Command executed with no output.").strip()[:2000]

    def _resolve_workspace_path(self, raw: str) -> Path:
        path = Path(raw.strip()).expanduser()
        if not path.is_absolute():
            path = self.workspace / path
        path = path.resolve()
        if self.workspace not in path.parents and path != self.workspace:
            raise ValueError("Path outside workspace is denied.")
        return path

    def _read_file(self, payload: str) -> str:
        target = self._resolve_workspace_path(payload)
        if not target.exists() or not target.is_file():
            raise ValueError("Target file not found.")
        content = target.read_text(errors="replace")
        return content[:2000]

    def _list_directory(self, payload: str) -> str:
        target = self._resolve_workspace_path(payload or ".")
        if not target.exists() or not target.is_dir():
            raise ValueError("Target directory not found.")
        entries = sorted(p.name for p in target.iterdir())
        return "\n".join(entries[:200])
