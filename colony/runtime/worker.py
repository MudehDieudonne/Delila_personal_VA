import subprocess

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
    ]

    def __init__(self, orchestrator: TaskOrchestrator):
        self.orchestrator = orchestrator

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
