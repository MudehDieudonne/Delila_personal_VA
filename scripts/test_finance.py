from colony.queen import Queen

def test_finance_general():
    print("👑 Initializing Queen to access Generals...")
    queen = Queen()
    
    finance = queen.generals["Finance"]
    print(f"💰 Testing General: {finance.name}")
    
    # Test 1: Market Analysis (Requires Web Research)
    print("\n--- Test 1: Market Analysis (Web Research) ---")
    topic = "Bitcoin price prediction 2025"
    print(f"Analyzing: {topic}")
    try:
        report = finance.analyze_market(topic)
        print(f"Report Summary: {report[:300]}...")
    except Exception as e:
        print(f"❌ Analysis failed: {e}")

    # Test 2: Gig Evaluation (Requires Brain/LLM)
    print("\n--- Test 2: Gig Evaluation (LLM) ---")
    gig = "Create a python script to scrape Amazon prices"
    print(f"Evaluating: {gig}")
    try:
        verdict = finance.evaluate_gig(gig)
        print(f"Verdict: {verdict}")
    except Exception as e:
        print(f"❌ Evaluation failed: {e}")
        
    print("\n✅ Finance General Test Complete")

if __name__ == "__main__":
    test_finance_general()
