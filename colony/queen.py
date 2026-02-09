import os
import uuid
from typing import List, Optional

class BaseAgent:
    def __init__(self, name: str, rank: str, purpose: str):
        self.id = str(uuid.uuid4())[:8]
        self.name = name
        self.rank = rank
        self.purpose = purpose
        self.knowledge_base = []
        
    def learn(self, data: str):
        print(f"[{self.rank}] {self.name} is learning: {data[:50]}...")
        self.knowledge_base.append(data)
        
    def execute_task(self, task: str):
        print(f"[{self.rank}] {self.name} executing task: {task}")
        # Implementation for task execution goes here
        return f"Task '{task}' completed by {self.name}"

from colony.generals.evolution import EvolutionGeneral
from colony.generals.finance import FinanceGeneral
from colony.generals.security import SecurityGeneral
from colony.generals.bonding import BondingGeneral

class Queen(BaseAgent):
    def __init__(self, name="Delila"):
        super().__init__(name, "Queen", "Supreme Governance and Self-Upgrade")
        self.generals = {
            "Evolution": EvolutionGeneral(),
            "Finance": FinanceGeneral(),
            "Security": SecurityGeneral(),
            "Bonding": BondingGeneral()
        }
        self.colony = {
            "Generals": list(self.generals.values()),
            "Commanders": [],
            "Lieutenants": [],
            "Workers": []
        }

    def think(self, context: str):
        """
        The core autonomous thinking process.
        Analyzes the King's context and delegates to specialized Generals.
        """
        print(f"👑 {self.name} is processing King's context: {context}")
        
        # 1. Security Check (Always First)
        safety_report = self.generals["Security"].verify_safety()
        print(f"  └─ Security: {safety_report}")
        
        # 2. Evolution Check (Self-Upgrade)
        diag = self.generals["Evolution"].run_diagnostics()
        if diag["CPU_Load"] == "High":
            return "Prioritizing self-optimization over new tasks."

        # 3. Analyze for Wealth
        if "wealth" in context.lower() or "money" in context.lower():
            opportunities = self.generals["Finance"].scout_opportunities()
            return f"Found {len(opportunities)} wealth leads. Monitoring for execution."

        return "Queen is satisfied with current colony state."

    def give_birth(self, name: str, rank: str, purpose: str) -> BaseAgent:
        # (Rest of the procreation logic stays the same)
        print(f"🍃 {self.name} is giving birth to a new {rank}: {name}")
        new_agent = BaseAgent(name, rank, purpose)
        self.colony.setdefault(rank, []).append(new_agent)
        return new_agent
