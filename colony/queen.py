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
from intelligence.researcher import DelilaResearcher
from intelligence.stt import DelilaSTT
from intelligence.nlp import DelilaNLP
from intelligence.tts import DelilaTTS

class Queen(BaseAgent):
    def __init__(self, name="Delila"):
        super().__init__(name, "Queen", "Supreme Governance and Self-Upgrade")
        self.generals = {
            "Evolution": EvolutionGeneral(),
            "Finance": FinanceGeneral(),
            "Security": SecurityGeneral(),
            "Bonding": BondingGeneral(),
            "Researcher": DelilaResearcher()
        }
        self.ears = DelilaSTT()
        self.brain = DelilaNLP()
        self.voice = DelilaTTS()
        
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
        
        # 1. Security Check (Absolute Priority)
        safety_status = self.generals["Security"].verify_safety()
        if "danger" in safety_status.lower():
            self.generals["Security"].deploy_countermeasures()
            return "Prioritized King's safety. Evasion protocols active."

        # 2. Evolution & Self-Upgrade
        diag = self.generals["Evolution"].run_diagnostics()
        print(f"  └─ Health: {diag} (Status: {self.generals['Evolution'].health_status})")
        
        if self.generals["Evolution"].health_status == "Strained":
            return "Initiating self-optimization to maintain colony stability."

        # 3. Autonomous Procreation (Birthing)
        # Rule: If colony size is small and wealth is requested, birth a Finance Commander.
        if ("wealth" in context.lower() or "growth" in context.lower()) and len(self.colony["Commanders"]) < 1:
            self.give_birth("Capital-1", "Commander", "Strategic Wealth Orchestration")
            return "Birthed a Finance Commander to accelerate growth reaching for 6 figures."

        # 4. Reporting/Bonding
        if "how are you" in context.lower() or "report" in context.lower():
            diagnosis = self.generals["Bonding"].diagnose_king(context)
            return f"My King, {diagnosis} All colony systems are optimized for your service."

        # 5. Default Autonomous Scouting
        self.generals["Finance"].scout_opportunities()
        return "Scouting daily opportunities for wealth and expansion."

    def give_birth(self, name: str, rank: str, purpose: str) -> BaseAgent:
        # (Rest of the procreation logic stays the same)
        print(f"🍃 {self.name} is giving birth to a new {rank}: {name}")
        new_agent = BaseAgent(name, rank, purpose)
        self.colony.setdefault(rank, []).append(new_agent)
        return new_agent
