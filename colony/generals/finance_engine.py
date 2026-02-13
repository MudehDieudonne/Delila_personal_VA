from datetime import datetime
from typing import Dict, Optional

from colony.generals.finance_utils import MarketDataFetcher, StrategyBacktester
from colony.runtime import TaskOrchestrator, TaskRequest


class FinanceEngine:
    """
    Safe finance engine:
    - Read-only market ingestion
    - Strategy simulation
    - Trade proposals routed through approval-gated runtime tasks
    """

    def __init__(self, security=None, runtime: Optional[TaskOrchestrator] = None):
        self.security = security
        self.runtime = runtime
        self.last_snapshot: Dict[str, float] = {}

    def ingest_market_snapshot(self) -> Dict[str, object]:
        btc = MarketDataFetcher.get_crypto_price("bitcoin", security=self.security)
        eurusd = MarketDataFetcher.get_forex_rate("EUR", "USD", security=self.security)
        gold = MarketDataFetcher.get_gold_price(security=self.security)

        snapshot = {
            "timestamp": datetime.utcnow().isoformat(),
            "BTCUSD": btc,
            "EURUSD": eurusd,
            "XAUUSD_proxy": gold,
        }
        self.last_snapshot = snapshot
        return snapshot

    def simulate_strategy(self, asset_name: str, current_price: float, strategy_logic=None) -> Dict[str, object]:
        win_rate, details = StrategyBacktester.run_simulation(asset_name, current_price, strategy_logic)
        return {
            "asset": asset_name,
            "current_price": current_price,
            "win_rate": win_rate,
            "details": details,
            "is_viable": win_rate >= 0.6,
        }

    def propose_trade(self, symbol: str, side: str, rationale: str) -> Dict[str, str]:
        if not self.runtime:
            return {
                "status": "error",
                "message": "Runtime orchestrator unavailable. Cannot create approval task.",
            }

        payload = f"{side.upper()} {symbol.upper()} | rationale={rationale}"
        task = TaskRequest(action="financial_trade", payload=payload)
        queued = self.runtime.submit(task, approved=False)
        return {
            "status": queued.status.value,
            "task_id": queued.task_id,
            "message": "Trade proposal queued and awaiting approval.",
        }
