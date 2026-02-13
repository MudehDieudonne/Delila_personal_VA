#!/usr/bin/env python3

import os
import sys
import time

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from colony.runtime import ControlledWorker, TaskOrchestrator


def main():
    poll_seconds = int(os.environ.get("DELILA_WORKER_POLL_SECONDS", "10"))
    orchestrator = TaskOrchestrator()
    worker = ControlledWorker(orchestrator)

    print(f"[worker] Starting loop (poll={poll_seconds}s)")
    while True:
        try:
            result = worker.run_once()
            if result != "No approved tasks to execute.":
                print(f"[worker] {result}")
        except Exception as exc:
            print(f"[worker] error: {exc}")
        time.sleep(poll_seconds)


if __name__ == "__main__":
    main()
