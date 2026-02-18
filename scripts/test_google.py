from googlesearch import search

def test_google():
    print("Testing Google Search...")
    try:
        results = list(search("python programming", num_results=3, advanced=True))
        if results:
            print("✅ Google Search Successful!")
            for r in results:
                print(f"- {r.title}: {r.url}")
        else:
            print("❌ Google Search Returned Empty")
    except Exception as e:
        print(f"❌ Google Search Error: {e}")

if __name__ == "__main__":
    test_google()
