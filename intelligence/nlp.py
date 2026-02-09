import os

class DelilaNLP:
    def __init__(self, engine="local"):
        """
        Delila's Core Reasoning Engine (The Brain).
        Can be local (MLC LLM) or remote for testing.
        """
        self.engine = engine
        print(f"🧠 Delila's brain is awakening (Engine: {engine})...")

    def process_intent(self, user_text):
        """
        Process the King's transcribed text and decide on a response/action.
        Uses conversational, friendly tone while maintaining respect.
        """
        print(f"🧠 Delila is thinking about: '{user_text}'")
        
        # Detect critical/urgent commands that deserve formal acknowledgment
        critical_keywords = ['critical', 'urgent', 'important', 'immediately', 'emergency', 'priority']
        is_critical = any(keyword in user_text.lower() for keyword in critical_keywords)
        
        # Placeholder for LLM inference (e.g. Llama-3 via MLC)
        # For now, we use a rule-based logic with natural, friendly responses
        
        if "learn" in user_text.lower() or "search" in user_text.lower() or "research" in user_text.lower():
            if is_critical:
                return "research", f"Your wish is my command. I'll search the web immediately for {user_text}."
            else:
                return "research", f"Sure! I'll look that up for you right away."
        
        if "money" in user_text.lower() or "wealth" in user_text.lower() or "grow" in user_text.lower():
            if is_critical:
                return "finance", f"Understood. Analyzing wealth-generation opportunities as we speak."
            else:
                return "finance", f"I'm on it! Checking for opportunities to help you reach that 6-figure goal."

        if "safe" in user_text.lower() or "security" in user_text.lower():
            return "security", "Don't worry, I've got your back. All systems are secure."
        
        # Check for greetings
        if any(word in user_text.lower() for word in ['hello', 'hi', 'hey', 'arise']):
            return "general", "Hey! I'm here and ready. What can I help you with?"
        
        # Check for farewells
        if any(word in user_text.lower() for word in ['goodbye', 'bye', 'see you', 'talk later']):
            return "general", "See you later! I'll be here whenever you need me."
        
        # Default response - friendly and respectful
        if is_critical:
            return "general", f"Your wish is my command. I'm handling '{user_text}' right now."
        else:
            return "general", f"Got it! I'll take care of that for you."
