import json
from duckduckgo_search import DDGS
from typing import List, Dict

# Copy of DelilaResearcher class (simplified with just search)
class DelilaResearcher:
    def __init__(self, llm_engine=None):
        self.llm = llm_engine
        
    def search(self, query: str, max_results: int = 5) -> List[Dict]:
        print(f"🌍 {self.llm.model if self.llm else 'Delila'} is searching the web for: '{query}'")
        try:
            # Match test_ddg.py exactly
            ddgs_gen = DDGS().text(query, max_results=max_results)
            results = []
            if ddgs_gen:
                for r in ddgs_gen:
                    results.append(r)
            
            if not results:
                print(f"⚠️ Search returned 0 results for '{query}'")
            else:
                print(f"✅ Found {len(results)} results")
                
            return results
        except Exception as e:
            print(f"❌ Search error: {e}")
            import traceback
            traceback.print_exc()
            return []

# Mock brain
class MockBrain:
    def __init__(self):
        self.model = "mock-brain"

def test_local_class():
    print("Testing Local DelilaResearcher Class...")
    brain = MockBrain()
    researcher = DelilaResearcher(llm_engine=brain)
    
    print("--- Searching 'python' ---")
    results = researcher.search("python", max_results=3)
    if results:
        print("✅ Search Successful!")
        for r in results:
            print(f"- {r['title']}")
    else:
        print("❌ Search Failed (Empty Results)")

if __name__ == "__main__":
    test_local_class()
