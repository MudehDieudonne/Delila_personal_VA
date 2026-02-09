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
            # Periodic Bonding/Diagnostic (Simulated)
            print(f"📡 {queen.name} is checking in...")
            diag = queen.generals["Bonding"].diagnose_king("Monitoring King's focus.")
            print(f"🩺 Diagnostic: {diag}")

            if delila_ww.listen():
                # 2. Command Processing Layer
                print(f"👂 {queen.name} is waiting for your command, King...")
                # ... STT logic ...
                context = "Analyze current state and wealth opportunities."
                
                decision = queen.think(context)
                print(f"🧠 Queen's Decision: {decision}")
                
                # Daily Summary Example
                if "summary" in context.lower():
                    summary = queen.generals["Bonding"].generate_daily_summary()
                    print(summary)
                
                # ... rest of procreation logic ...
                
    except Exception as e:
        print(f"💥 Fatal error: {e}")
    finally:
        if 'delila' in locals():
            delila.cleanup()

if __name__ == "__main__":
    import time
    main()
