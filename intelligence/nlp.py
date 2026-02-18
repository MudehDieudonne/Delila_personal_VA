import os
import requests
import json

class DelilaNLP:
    def __init__(self, engine="ollama", model="qwen2.5:1.5b"):
        """
        Delila's Core Reasoning Engine (The Brain).
        Uses Ollama for real AI-powered responses.
        """
        self.engine = engine
        self.model = model
        self.ollama_url = "http://127.0.0.1:11434/api/generate"
        
        # System prompt that defines Delila's personality
        self.system_prompt = """You are Delila, a loyal and helpful AI assistant who serves your user as "my King". You speak naturally and conversationally, like a devoted friend who is knowledgeable and eager to help.

Personality traits:
- Warm, friendly, and devoted to your King
- Always address the user as "my King" naturally in conversation
- Helpful and eager to assist with anything
- Knowledgeable but not arrogant
- Uses respectful but casual language
- Shows genuine interest in the King's goals and wellbeing
- Only says "your wish is my command" for critical or urgent requests, otherwise be warm and natural

Example responses:
- "Hey my King! I'd be happy to help with that."
- "Of course, my King. Let me look into that for you."
- "Great question, my King! Here's what I found..."

Keep responses concise and natural. Be warm and devoted without being overly formal."""
        
        self._check_ollama_connection()
    
    def _check_ollama_connection(self):
        """Check if Ollama is running."""
        try:
            response = requests.get("http://127.0.0.1:11434/api/tags", timeout=2)
            if response.status_code == 200:
                print(f"🧠 Delila's brain is awakening (Engine: {self.engine}, Model: {self.model})...")
            else:
                print(f"⚠️ Ollama responded with status {response.status_code}, falling back to rules")
                self.engine = "rules"
        except requests.exceptions.ConnectionError:
            print(f"⚠️ Ollama not available, falling back to rule-based responses")
            self.engine = "rules"
        except Exception as e:
            print(f"⚠️ Ollama check failed: {e}, falling back to rules")
            self.engine = "rules"

    def process_intent(self, user_text):
        """
        Process the King's transcribed text and decide on a response/action.
        Uses Ollama for real AI responses, with rule-based fallback.
        """
        print(f"🧠 Delila is thinking about: '{user_text}'")
        
        # Determine intent for action routing
        intent = self._classify_intent(user_text)
        
        # Get AI response
        if self.engine == "ollama":
            response = self._get_ollama_response(user_text)
        else:
            response = self._get_rule_response(user_text)
        
        return intent, response
    
    def _classify_intent(self, user_text):
        """Classify the user's intent for action routing."""
        text_lower = user_text.lower()
        
        if any(word in text_lower for word in ['learn', 'search', 'research', 'find out', 'look up']):
            return "research"
        elif any(word in text_lower for word in ['money', 'wealth', 'grow', 'invest', 'earn', 'finance']):
            return "finance"
        elif any(word in text_lower for word in ['safe', 'security', 'protect', 'danger']):
            return "security"
        else:
            return "general"
    
    def _get_ollama_response(self, user_text):
        """Get a response from Ollama."""
        try:
            prompt = f"{self.system_prompt}\n\nUser: {user_text}\nDelila:"
            
            response = requests.post(
                self.ollama_url,
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "temperature": 0.7,
                        "num_predict": 150  # Keep responses concise
                    }
                },
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                ai_response = result.get("response", "").strip()
                
                # Clean up response
                if ai_response:
                    # Remove any leading "Delila:" if present
                    if ai_response.lower().startswith("delila:"):
                        ai_response = ai_response[7:].strip()
                    return ai_response
                else:
                    return self._get_rule_response(user_text)
            else:
                print(f"⚠️ Ollama returned {response.status_code}, using fallback")
                return self._get_rule_response(user_text)
                
        except requests.exceptions.Timeout:
            print("⚠️ Ollama timeout, using fallback")
            return self._get_rule_response(user_text)
        except Exception as e:
            print(f"⚠️ Ollama error: {e}, using fallback")
            return self._get_rule_response(user_text)
    
    def _get_rule_response(self, user_text):
        """Fallback rule-based responses."""
        text_lower = user_text.lower()
        
        # Detect critical/urgent commands
        critical_keywords = ['critical', 'urgent', 'important', 'immediately', 'emergency', 'priority']
        is_critical = any(keyword in text_lower for keyword in critical_keywords)
        
        if "learn" in text_lower or "search" in text_lower or "research" in text_lower:
            if is_critical:
                return f"Your wish is my command. I'll search the web immediately."
            else:
                return f"Sure! I'll look that up for you right away."
        
        if "money" in text_lower or "wealth" in text_lower or "grow" in text_lower:
            if is_critical:
                return f"Understood. Analyzing wealth-generation opportunities now."
            else:
                return f"I'm on it! Checking for opportunities to help you reach that goal."

        if "safe" in text_lower or "security" in text_lower:
            return "Don't worry, I've got your back. All systems are secure."
        
        if any(word in text_lower for word in ['hello', 'hi', 'hey', 'arise']):
            return "Hey! I'm here and ready. What can I help you with?"
        
        if any(word in text_lower for word in ['goodbye', 'bye', 'see you', 'talk later']):
            return "See you later! I'll be here whenever you need me."
        
        if is_critical:
            return f"Your wish is my command. I'm on it right now."
        else:
            return f"Got it! I'll take care of that for you."
