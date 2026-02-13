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
from colony.generals.vision import VisionGeneral
from intelligence.researcher import DelilaResearcher
from intelligence.stt import DelilaSTT
from intelligence.nlp import DelilaNLP
from intelligence.tts import DelilaTTS
from colony.memory import MemoryManager
from colony.runtime import TaskOrchestrator, TaskRequest
from colony.identity import IdentityManager

class Queen(BaseAgent):
    def __init__(self, name="Delila"):
        super().__init__(name, "Queen", "Supreme Governance and Self-Upgrade")
        self.ears = DelilaSTT()
        self.brain = DelilaNLP()
        self.voice = DelilaTTS()
        self.memory = MemoryManager()  # Long-term memory system
        self.runtime = TaskOrchestrator()
        self.identity = IdentityManager()
        
        self.generals = {}
        # 1. Initialize Security first (foundation of stealth)
        self.generals["Security"] = SecurityGeneral(brain=self.brain)
        
        # 2. Initialize Researcher (integrated with stealth)
        self.generals["Researcher"] = DelilaResearcher(
            llm_engine=self.brain, 
            security=self.generals["Security"]
        )
        
        # 3. Initialize Vision (Iris - The Eyes)
        self.generals["Vision"] = VisionGeneral(brain=self.brain)

        # 4. Initialize Evolution (Aurelia - The Hive's Immune System)
        self.generals["Evolution"] = EvolutionGeneral(
            vision_general=self.generals["Vision"],
            brain=self.brain,
            security=self.generals["Security"]
        )
        
        # 5. Initialize Finance (integrated with researcher and stealth)
        self.generals["Finance"] = FinanceGeneral(
            researcher=self.generals["Researcher"], 
            brain=self.brain,
            security=self.generals["Security"],
            runtime=self.runtime,
        )
        
        # 5. Initialize Bonding (integrated briefing engine)
        self.generals["Bonding"] = BondingGeneral(
            brain=self.brain,
            finance=self.generals["Finance"],
            researcher=self.generals["Researcher"],
            evolution=self.generals["Evolution"]
        )
        
        
        self.colony = {
            "Generals": list(self.generals.values()),
            "Commanders": [],
            "Lieutenants": [],
            "Workers": []
        }

    def think(self, context: str):
        """
        The core autonomous thinking process with memory.
        Analyzes the King's context and delegates to specialized Generals.
        """
        print(f"👑 {self.name} is processing King's context: {context}")
        
        # Store King's command in memory
        self.memory.store_conversation('King', context)
        
        # Check if King is asking about memory or past conversations
        if any(word in context.lower() for word in ['remember', 'recall', 'memory', 'last time', 'before', 'history']):
            recent = self.memory.recall_recent_conversations(limit=5)
            if recent:
                response = f"Of course! " + \
                          self.memory.get_context_summary(recent_messages=3)
                self.memory.store_conversation('Queen', response)
                return response
        
        # 0. Check for Research/Search Intent
        # Use regex to find search commands more robustly
        import re
        search_pattern = r"(?i)\b(search for|search|research|find out about|look up|google)\b"
        if re.search(search_pattern, context):
            # Extract the topic by removing the command phrase
            topic = re.sub(search_pattern, "", context).strip()
            
            if topic and len(topic) > 2:
                response = f"I'm researching '{topic}' for you now, my King. This might take a moment..."
                self.memory.store_conversation('Queen', response)
                
                # Perform deep research
                research_summary = self.generals["Researcher"].deep_research(topic)
                
                # Store and return the result
                final_response = f"{response}\n\n{research_summary}"
                self.memory.store_conversation('Queen', final_response)
                # Learn from the research
                self.memory.learn(topic, research_summary, source="web_research")
                return final_response

        # 0.5 Policy-Gated Operations
        approval_match = re.search(r"(?i)\bapprove task\s+([a-zA-Z0-9_-]{6,})\b", context)
        if approval_match:
            task_id = approval_match.group(1)
            approved = self.runtime.approve_task(task_id)
            response = (
                f"Task {task_id} approved. Execution worker can proceed."
                if approved
                else f"I could not approve task {task_id}. It may be missing or not awaiting approval."
            )
            self.memory.store_conversation('Queen', response)
            return response

        operation_keywords = {
            "run command": "execute_shell",
            "install": "install_dependency",
            "edit file": "modify_files",
            "read file": "read_file",
            "list directory": "list_directory",
            "list files": "list_directory",
            "post": "web_post",
            "send email": "send_email",
            "buy": "financial_trade",
            "sell": "financial_trade",
            "trade": "financial_trade",
        }
        action = None
        lowered = context.lower()
        for key, candidate in operation_keywords.items():
            if key in lowered:
                action = candidate
                break

        if action:
            approved = "approved by king" in lowered or "i approve" in lowered
            task = TaskRequest(action=action, payload=context)
            queued = self.runtime.submit(task, approved=approved)
            if queued.status.value == "approved":
                response = (
                    f"I queued task {queued.task_id} ({action}) with approval confirmed. "
                    "Execution worker can proceed."
                )
            elif queued.status.value == "waiting_approval":
                response = (
                    f"I queued task {queued.task_id} ({action}) but it requires your explicit approval."
                )
            else:
                response = f"I denied task {queued.task_id} ({action}) due to policy restrictions."

            self.memory.store_conversation('Queen', response)
            return response

        # 0.6 Finance Engine (read-only + approval-gated proposals)
        if re.search(r"(?i)\bmarket snapshot\b", context):
            snapshot = self.generals["Finance"].get_market_snapshot()
            response = (
                "Latest read-only market snapshot:\n"
                f"BTCUSD={snapshot.get('BTCUSD')} | "
                f"EURUSD={snapshot.get('EURUSD')} | "
                f"XAUUSD_proxy={snapshot.get('XAUUSD_proxy')}"
            )
            self.memory.store_conversation('Queen', response)
            return response

        proposal_match = re.search(r"(?i)\bpropose trade\s+([a-zA-Z0-9_=-]+)\s+(buy|sell)\b", context)
        if proposal_match:
            symbol = proposal_match.group(1)
            side = proposal_match.group(2)
            queued = self.generals["Finance"].queue_trade_proposal(
                symbol=symbol,
                side=side,
                rationale=context,
            )
            response = (
                f"Trade proposal queued ({side.upper()} {symbol.upper()}) "
                f"as task {queued.get('task_id')} and is awaiting your approval."
            )
            self.memory.store_conversation('Queen', response)
            return response
        
        # 1. Vision Check (Visual Perception)
        vision_pattern = r"(?i)\b(see|look|watch|webcam|camera|screenshot|view|analyze image)\b"
        if re.search(vision_pattern, context):
            if "screenshot" in context.lower() or "screen" in context.lower():
                image_path = self.generals["Vision"].capture_screen()
            else:
                image_path = self.generals["Vision"].capture_snapshot()
            
            if "❌" in image_path:
                response = f"I tried to see, but my eyes failed me: {image_path}"
            else:
                description = self.generals["Vision"].analyze_image(image_path)
                response = f"I've taken a look, my King. {description}"
            
            self.memory.store_conversation('Queen', response)
            return response
        
        # 1. Security Check (Absolute Priority)
        safety_status = self.generals["Security"].verify_safety()
        if "danger" in safety_status.lower():
            self.generals["Security"].deploy_countermeasures()
            response = "I've detected a potential threat. Deploying security protocols now."
            self.memory.store_conversation('Queen', response)
            return response

        # 2. Evolution & Self-Upgrade
        diag = self.generals["Evolution"].run_diagnostics()
        print(f"  └─ Health: {diag} (Status: {self.generals['Evolution'].health_status})")
        
        if self.generals["Evolution"].health_status == "Strained":
            response = "I'm running some optimizations to keep everything running smoothly."
            self.memory.store_conversation('Queen', response)
            return response

        # 3. Autonomous Procreation (Birthing)
        # Rule: If colony size is small and wealth is requested, birth a Finance Commander.
        if ("wealth" in context.lower() or "growth" in context.lower()) and len(self.colony["Commanders"]) < 1:
            self.give_birth("Capital-1", "Commander", "Strategic Wealth Orchestration")
            response = "I've just created a specialized Finance Commander to help accelerate our growth!"
            self.memory.store_conversation('Queen', response)
            return response

        # 4. Reporting/Bonding
        if "how are you" in context.lower() or "report" in context.lower():
            diagnosis = self.generals["Bonding"].diagnose_king(context)
            response = f"I'm doing great! {diagnosis}. Everything's optimized and ready to go."
            self.memory.store_conversation('Queen', response)
            return response

        # 5. Default Autonomous Scouting
        self.generals["Finance"].scout_opportunities()
        response = "I'm checking for new opportunities right now."
        self.memory.store_conversation('Queen', response)
        return response

    def give_birth(self, name: str, rank: str, purpose: str) -> BaseAgent:
        print(f"🍃 {self.name} is giving birth to a new {rank}: {name}")
        new_agent = BaseAgent(name, rank, purpose)
        rank_plural_map = {
            "General": "Generals",
            "Commander": "Commanders",
            "Lieutenant": "Lieutenants",
            "Worker": "Workers",
        }
        colony_key = rank_plural_map.get(rank, rank if rank.endswith("s") else f"{rank}s")
        self.colony.setdefault(colony_key, []).append(new_agent)
        return new_agent
