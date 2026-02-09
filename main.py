import os
import time
from wake_word import DelilaWakeWord
from colony.queen import Queen
from dotenv import load_dotenv

load_dotenv()

def main():
    print("🚀 Initializing Delil-VA: The Queen's Colony...")
    
    access_key = os.getenv("PICOVOICE_ACCESS_KEY") or os.getenv("PORCUPINE_ACCESS_KEY")
    if not access_key:
        print("❌ Error: PICOVOICE_ACCESS_KEY or PORCUPINE_ACCESS_KEY must be set in .env")
        return

    # 1. Wake Word Layer
    try:
        delila_ww = DelilaWakeWord(access_key)
        queen = Queen()
        
        while True:
            # Periodic Bonding/Diagnostic (Simulated)
            print(f"📡 {queen.name} is checking in...")
            diag = queen.generals["Bonding"].diagnose_king("Monitoring King's focus.")
            print(f"🩺 Diagnostic: {diag}")

            if delila_ww.listen():
                # 2. Sensing Layer (STT)
                print(f"👂 {queen.name} is listening for your command...")
                # Simulate the King's request (In production, Whisper would transcribe audio)
                user_text = "Delila, research how to reach 6 figures starting from 0$ and report back."
                
                # 3. Reasoning Layer (NLP)
                intent, response_text = queen.brain.process_intent(user_text)
                
                # 4. Action Layer
                if intent == "research":
                    self_learning = queen.generals["Researcher"].research(user_text)
                    response_text += f"\n{self_learning}"
                
                decision = queen.think(user_text)
                print(f"🧠 Queen's Decision: {decision}")
                
                # 5. Output Layer (TTS)
                queen.voice.speak(response_text)
                
                # 6. Procreation Layer
                if "birthed" in decision.lower() or "finance" in decision.lower():
                     queen.give_birth("Capital-X", "Commander", "Aggressive Wealth Growth")
                
    except Exception as e:
        print(f"💥 Fatal error: {e}")
    finally:
        if 'delila' in locals():
            delila.cleanup()

if __name__ == "__main__":
    main()
