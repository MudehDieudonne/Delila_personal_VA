from intelligence.researcher import DelilaResearcher

# Mock brain used in initialization
class MockBrain:
    def __init__(self):
        self.model = "mock-brain"

def test_class():
    print("Testing DelilaResearcher Class...")
    brain = MockBrain()
    researcher = DelilaResearcher(llm_engine=brain)
    
    print("--- Searching 'latest news' ---")
    results = researcher.search("latest news", max_results=3)
    if results:
        print("✅ Search Successful!")
        for r in results:
            print(f"- {r['title']}")
    else:
        print("❌ Search Failed (Empty Results)")

if __name__ == "__main__":
    test_class()
