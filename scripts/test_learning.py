from colony.queen import Queen

def test_strategy_learning():
    print("👑 Initializing Queen for Recursive Learning Test...")
    queen = Queen()
    
    finance = queen.generals["Finance"]
    print(f"💰 Testing General: {finance.name}")
    
    # Task: Study the RSI strategy
    strategy_topic = "RSI Overbought and Oversold trading strategy"
    print(f"\n--- Test: Study Strategy ({strategy_topic}) ---")
    
    try:
        report = finance.study_strategy(strategy_topic)
        print(f"\nFINANCE REPORT:\n{report}")
    except Exception as e:
        print(f"❌ Learning failed: {e}")
        
    print("\n✅ Strategy Learning Test Complete")

if __name__ == "__main__":
    test_strategy_learning()
