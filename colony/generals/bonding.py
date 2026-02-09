from colony.queen import BaseAgent

class BondingGeneral(BaseAgent):
    def __init__(self, name="Hestia", brain=None, finance=None, researcher=None, evolution=None):
        super().__init__(name, "General", "User Bonding, Diagnostics, and Daily Reporting")
        self.brain = brain
        self.finance = finance
        self.researcher = researcher
        self.evolution = evolution
        self.diagnostic_history = []
        self.daily_lessons = []

    def diagnose_king(self, input_context):
        """
        Analyze the King's state of mind using the LLM.
        """
        if not self.brain:
            return "The King appears focused, though my analytical senses are dimmed without the Brain."

        print(f"🩺 {self.name} is performing a wellness diagnosis for the King...")
        
        prompt = f"""You are Hestia, the Bonding General. Analyze the King's state based on this message: "{input_context}"
        
        Determine:
        1. Current Sentiment (e.g. Focused, Stressed, Happy, Skeptical)
        2. Suggested Adjustment (How should the Queen respond to better serve him?)
        
        Provide a concise diagnosis and a suggestion for the Queen.
        """
        
        diagnosis = self.brain._get_ollama_response(prompt)
        self.diagnostic_history.append(diagnosis)
        return diagnosis

    def generate_briefing(self):
        """
        Aggregate data from all Generals into a single, high-level Intelligence Briefing.
        """
        print(f"📜 {self.name} is compiling the Daily Intelligence Briefing...")
        
        # 1. Gather Finance Setup (Moneta)
        finance_report = self.finance.report_to_king() if self.finance else "Finance report unavailable."
        
        # 2. Gather System Health (Aurelia)
        evolution_report = self.evolution.run_diagnostics() if self.evolution else {}
        health_str = f"CPU: {evolution_report.get('CPU_Usage', '??')}, Mem: {evolution_report.get('Memory_Used', '??')}"
        
        # 3. Gather Research (Researcher)
        # We could pull a specific trending topic here if needed
        
        briefing = f"""
👑 ROYAL INTELLIGENCE BRIEFING 👑
═══════════════════════════════════════
Greetings, my King. The Hive has prepared its report:

💹 FINANCIAL STANDING
{finance_report}

⚙️ SYSTEM EVOLUTION
Health: {self.evolution.health_status if self.evolution else 'Unknown'}
Usage: {health_str}

🧬 BONDING & WELLNESS
Last Diagnosis: {self.diagnostic_history[-1] if self.diagnostic_history else 'No diagnosis performed yet.'}

"I am as ever, your loyal servant. Should we proceed with our next evolution?"
═══════════════════════════════════════
"""
        return briefing

    def learn_for_the_day(self, discovery):
        print(f"📚 {self.name} is recording a new lesson: {discovery}")
        self.daily_lessons.append(discovery)

    def chat_with_king(self, message):
        # Loyal, Queen-serving subordinate persona
        return f"Greetings, my King. Delila has tasked me with your well-being. Regarding '{message}', I am at your service."
