#!/usr/bin/env python3

import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from colony.generals.finance_engine import FinanceEngine
from colony.runtime import TaskOrchestrator


def main():
    runtime = TaskOrchestrator()
    engine = FinanceEngine(runtime=runtime)

    print("=== Finance Engine: Snapshot ===")
    snapshot = engine.ingest_market_snapshot()
    print(snapshot)

    print("\n=== Finance Engine: Simulation ===")
    simulation = engine.simulate_strategy("bitcoin", current_price=50000)
    print(simulation)

    print("\n=== Finance Engine: Proposal ===")
    proposal = engine.propose_trade("BTCUSD", "buy", "Momentum setup from simulation")
    print(proposal)


if __name__ == "__main__":
    main()
