from colony.queen import Queen
import time
import sys

def run_sentinel():
    print("👑 Initializing Queen Delila (Lite Mode) for Sentinel Duty...")
    # Initialize Queen but maybe mute her initial greeting to stay stealthy?
    # For now, standard init is fine.
    queen = Queen()
    
    finance = queen.generals["Finance"]
    finance.sentinel_active = True
    print(f"💰 {finance.name} Sentinel is ONLINE and watching the markets.")
    print(f"   Monitored Assets: BTC, EUR/USD, Gold")
    
    # Sentinel Loop
    try:
        while True:
            print("\n🔍 Scanning markets...")
            alerts = finance.scan_markets()
            
            if alerts:
                print("🚨 ALERTS DETECTED!")
                for alert in alerts:
                    print(f"   -> {alert}")
                    
                    # Verbal Alert through Queen
                    # "King, I have a market alert: <alert>"
                    queen.speak(f"King, I have a market alert: {alert}")
            else:
                print("   No significant movements.")
            
            # Sleep for 5 minutes (300s)
            # For testing purposes, we might want a shorter interval, but 5m is reasonable for a "Sentinel"
            # user asked for "good trading hours", so maybe we check that too?
            # Implemented in backtester logic implicitly via strategy checks
            print("   Sleeping for 5 minutes...")
            time.sleep(300)
            
    except KeyboardInterrupt:
        print("\n🛑 Sentinel stopping...")
        finance.sentinel_active = False
        sys.exit(0)

if __name__ == "__main__":
    run_sentinel()
