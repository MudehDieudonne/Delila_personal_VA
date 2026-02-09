import os
from wake_word import DelilaWakeWord
from colony.queen import Queen
from dotenv import load_dotenv

load_dotenv()

def main():
    print("🚀 Initializing Delil-VA: The Queen's Colony...")
    
    access_key = os.getenv("PICOVOICE_ACCESS_KEY")
    if not access_key:
        print("❌ Error: PICOVOICE_ACCESS_KEY must be set in .env")
        return

    # 1. Wake Word Layer
    try:
        delila_ww = DelilaWakeWord(access_key)
        queen = Queen()
        
        while True:
            if delila_ww.listen():
                # 2. Command Processing Layer
                print(f"👂 {queen.name} is waiting for your command, King...")
                # In a real scenario, we'd record audio and STT here.
                # For now, we simulate a context for her thinking.
                context = "The King has arisen me. Analyze current state and wealth opportunities."
                
                decision = queen.think(context)
                print(f"🧠 Queen's Decision: {decision}")
                
                # Placeholder for colony action
                if "expand" in decision.lower():
                    queen.give_birth("FinScout-1", "General", "Steady Wealth Generation (0 to 6 figures)")
                
                time.sleep(2)
                
    except Exception as e:
        print(f"💥 Fatal error: {e}")
    finally:
        if 'delila' in locals():
            delila.cleanup()

if __name__ == "__main__":
    import time
    main()
