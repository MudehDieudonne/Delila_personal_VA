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

class Queen(BaseAgent):
    def __init__(self, name="Delila"):
        super().__init__(name, "Queen", "Supreme Governance and Self-Upgrade")
        self.colony = {
            "Generals": [],
            "Commanders": [],
            "Lieutenants": [],
            "Workers": []
        }

    def think(self, context: str):
        """
        The core autonomous thinking process.
        Decides if a new agent is needed or a self-upgrade is required.
        """
        print(f"👑 {self.name} is thinking about: {context}")
        # Logic to analyze context and trigger procreation or action
        return "Decided to expand the colony."

    def give_birth(self, name: str, rank: str, purpose: str) -> BaseAgent:
        """
        The procreation mechanism. Creates a new agent in the colony.
        """
        print(f"🍃 {self.name} is giving birth to a new {rank}: {name}")
        new_agent = BaseAgent(name, rank, purpose)
        
        if rank in self.colony:
            self.colony[rank].append(new_agent)
        else:
            self.colony["Workers"].append(new_agent)
            
        return new_agent
