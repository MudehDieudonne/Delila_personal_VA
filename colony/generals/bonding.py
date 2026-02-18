from colony.queen import BaseAgent

class BondingGeneral(BaseAgent):
    def __init__(self, name="Hestia"):
        super().__init__(name, "General", "User Bonding, Diagnostics, and Daily Reporting")
        self.diagnostic_history = []
        self.daily_lessons = []

    def diagnose_king(self, input_context):
        print(f"🩺 {self.name} is performing a wellness/status diagnosis for the King...")
        # Placeholder for sentiment/status analysis
        diagnosis = "The King appears focused. Recommendation: Ensure optimal workspace lighting."
        self.diagnostic_history.append(diagnosis)
        return diagnosis

    def learn_for_the_day(self, discovery):
        print(f"📚 {self.name} is recording a new lesson: {discovery}")
        self.daily_lessons.append(discovery)

    def generate_daily_summary(self):
        if not self.daily_lessons:
            return "No new lessons recorded today, my King."
        
        summary = "📜 Daily Knowledge Summary for the King:\n"
        for i, lesson in enumerate(self.daily_lessons, 1):
            summary += f"  {i}. {lesson}\n"
        return summary

    def chat_with_king(self, message):
        # Loyal, Queen-serving subordinate persona
        return f"Greetings, my King. Delila has tasked me with your well-being. Regarding '{message}', I am at your service."
