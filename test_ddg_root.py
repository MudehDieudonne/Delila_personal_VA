from duckduckgo_search import DDGS

def test_search():
    print("Testing DuckDuckGo Search...")
    try:
        results = DDGS().text("latest AI news", max_results=3)
        for r in results:
            print(f"- {r['title']}: {r['href']}")
        print("✅ Search successful")
    except Exception as e:
        print(f"❌ Search failed: {e}")

if __name__ == "__main__":
    test_search()
