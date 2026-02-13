#!/usr/bin/env python3

import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from colony.runtime import ControlledWorker, TaskOrchestrator


def main():
    orchestrator = TaskOrchestrator()
    worker = ControlledWorker(orchestrator)
    result = worker.run_once()
    print(result)


if __name__ == "__main__":
    main()
