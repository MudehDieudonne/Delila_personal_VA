from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Dict
import uuid


class TaskStatus(str, Enum):
    QUEUED = "queued"
    WAITING_APPROVAL = "waiting_approval"
    APPROVED = "approved"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    DENIED = "denied"


@dataclass
class TaskRequest:
    action: str
    payload: str
    requested_by: str = "King"
    task_id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    status: TaskStatus = TaskStatus.QUEUED
    metadata: Dict[str, str] = field(default_factory=dict)
