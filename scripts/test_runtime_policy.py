#!/usr/bin/env python3

import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from colony.runtime import ControlledWorker, TaskOrchestrator, TaskRequest


def main():
    runtime = TaskOrchestrator()
    samples = [
        ("research", "research python async best practices"),
        ("financial_trade", "buy BTC now"),
        ("financial_trade", "buy BTC now approved by king"),
        ("delete_system_files", "wipe root"),
    ]

    print("=== Runtime Policy Test ===")
    for action, payload in samples:
        approved = "approved by king" in payload.lower()
        task = runtime.submit(TaskRequest(action=action, payload=payload), approved=approved)
        print(
            f"{task.task_id} | action={action} | status={task.status.value} "
            f"| risk={task.metadata.get('risk_level')} | reason={task.metadata.get('policy_reason')}"
        )

    print("\n=== Recent Tasks ===")
    for task in runtime.list_recent(limit=5):
        print(task)

    print("\n=== Worker Execution ===")
    worker = ControlledWorker(runtime)
    print(worker.run_once())


if __name__ == "__main__":
    main()
