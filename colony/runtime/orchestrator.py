import sqlite3
import os
from pathlib import Path
from typing import List

from .policy import ActionPolicy
from .task_models import TaskRequest, TaskStatus


class TaskOrchestrator:
    """
    Durable task queue skeleton.
    Persists task lifecycle for traceability and future worker execution.
    """

    def __init__(self, db_path: str = None):
        if db_path is None:
            db_path = self._default_db_path()
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.policy = ActionPolicy()
        self._init_db()

    def _default_db_path(self) -> Path:
        """
        Prefer DELILA_HOME if provided; otherwise use ~/.delila.
        If those are not writable, fall back to workspace-local .delila.
        """
        env_home = os.environ.get("DELILA_HOME")
        if env_home:
            env_home = Path(env_home).expanduser()
            return env_home / "runtime" / "tasks.db"

        home_path = Path.home() / ".delila" / "runtime" / "tasks.db"
        try:
            home_path.parent.mkdir(parents=True, exist_ok=True)
            return home_path
        except Exception:
            local_path = Path.cwd() / ".delila" / "runtime" / "tasks.db"
            local_path.parent.mkdir(parents=True, exist_ok=True)
            return local_path

    def _init_db(self):
        conn = sqlite3.connect(str(self.db_path))
        cur = conn.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                task_id TEXT PRIMARY KEY,
                action TEXT NOT NULL,
                payload TEXT NOT NULL,
                status TEXT NOT NULL,
                requested_by TEXT NOT NULL,
                risk_level TEXT,
                reason TEXT,
                result TEXT,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )
        # Lightweight migration for older schema.
        for column, definition in [
            ("result", "TEXT"),
            ("updated_at", "TEXT"),
        ]:
            try:
                cur.execute(f"ALTER TABLE tasks ADD COLUMN {column} {definition}")
            except sqlite3.OperationalError:
                pass
        conn.commit()
        conn.close()

    def submit(self, task: TaskRequest, approved: bool = False) -> TaskRequest:
        decision = self.policy.evaluate(task.action, approved=approved)

        if decision.allowed:
            task.status = TaskStatus.APPROVED
        elif decision.needs_approval:
            task.status = TaskStatus.WAITING_APPROVAL
        else:
            task.status = TaskStatus.DENIED

        self._persist(task, decision.risk_level, decision.reason, result="")
        task.metadata["risk_level"] = decision.risk_level
        task.metadata["policy_reason"] = decision.reason
        return task

    def list_recent(self, limit: int = 20) -> List[dict]:
        conn = sqlite3.connect(str(self.db_path))
        cur = conn.cursor()
        cur.execute(
            """
            SELECT task_id, action, payload, status, requested_by, risk_level, reason, result, created_at, updated_at
            FROM tasks
            ORDER BY created_at DESC
            LIMIT ?
            """,
            (limit,),
        )
        rows = cur.fetchall()
        conn.close()
        return [
            {
                "task_id": row[0],
                "action": row[1],
                "payload": row[2],
                "status": row[3],
                "requested_by": row[4],
                "risk_level": row[5],
                "reason": row[6],
                "result": row[7],
                "created_at": row[8],
                "updated_at": row[9],
            }
            for row in rows
        ]

    def approve_task(self, task_id: str) -> bool:
        conn = sqlite3.connect(str(self.db_path))
        cur = conn.cursor()
        cur.execute(
            """
            UPDATE tasks
            SET status = ?, reason = ?, updated_at = datetime('now')
            WHERE task_id = ? AND status = ?
            """,
            (
                TaskStatus.APPROVED.value,
                "Action approved by King.",
                task_id,
                TaskStatus.WAITING_APPROVAL.value,
            ),
        )
        changed = cur.rowcount > 0
        conn.commit()
        conn.close()
        return changed

    def get_next_approved_task(self):
        conn = sqlite3.connect(str(self.db_path))
        cur = conn.cursor()
        cur.execute(
            """
            SELECT task_id, action, payload, status, requested_by, risk_level, reason, result, created_at, updated_at
            FROM tasks
            WHERE status = ?
            ORDER BY created_at ASC
            LIMIT 1
            """,
            (TaskStatus.APPROVED.value,),
        )
        row = cur.fetchone()
        conn.close()
        if not row:
            return None
        return {
            "task_id": row[0],
            "action": row[1],
            "payload": row[2],
            "status": row[3],
            "requested_by": row[4],
            "risk_level": row[5],
            "reason": row[6],
            "result": row[7],
            "created_at": row[8],
            "updated_at": row[9],
        }

    def update_task_status(self, task_id: str, status: TaskStatus, result: str):
        conn = sqlite3.connect(str(self.db_path))
        cur = conn.cursor()
        cur.execute(
            """
            UPDATE tasks
            SET status = ?, result = ?, updated_at = datetime('now')
            WHERE task_id = ?
            """,
            (status.value, result, task_id),
        )
        conn.commit()
        conn.close()

    def _persist(self, task: TaskRequest, risk_level: str, reason: str, result: str):
        conn = sqlite3.connect(str(self.db_path))
        cur = conn.cursor()
        cur.execute(
            """
            INSERT OR REPLACE INTO tasks(task_id, action, payload, status, requested_by, risk_level, reason, result, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))
            """,
            (
                task.task_id,
                task.action,
                task.payload,
                task.status.value,
                task.requested_by,
                risk_level,
                reason,
                result,
                task.created_at,
            ),
        )
        conn.commit()
        conn.close()
