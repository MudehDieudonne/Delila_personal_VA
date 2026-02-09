# import requests
import json
from duckduckgo_search import DDGS
# from bs4 import BeautifulSoup
from typing import List, Dict

class DelilaResearcher:
    """
    Delila's Eyes on the World (Web Research Module)
    - Searches the web autonomously via DuckDuckGo
    - Extracts meaningful content from pages
    - Synthesizes answers using the LLM Brain
    """
    
    def __init__(self, llm_engine=None, security=None):
        # self.ddgs = DDGS()  <-- Removed to avoid double init
        self.llm = llm_engine # Connection to Delila's brain for synthesis
        self.security = security # Astraea (Security General)
        
    def search(self, query: str, max_results: int = 5) -> List[Dict]:
        """
        Perform a web search using direct CURL + BeautifulSoup to bypass environment issues.
        """
        # Audit query for loyalty if security is available
        if self.security:
            query = self.security.loyalty_filter(query)
            
        model_name = self.llm.model if self.llm else 'Delila'
        print(f"🌍 {model_name} is searching (via Curl) for: '{query}'")
        
        try:
            return self._curl_search(query, max_results)
        except Exception as e:
            print(f"❌ Curl search failed: {e}")
            # Fallback to Google if Curl failed
            return self._google_fallback(query, max_results)

    def _curl_search(self, query: str, max_results: int) -> List[Dict]:
        import subprocess
        import urllib.parse
        from bs4 import BeautifulSoup
        
        # Construct URL
        # Using html.duckduckgo.com for lighter, easier to parse HTML
        encoded_query = urllib.parse.quote(query)
        url = f"https://html.duckduckgo.com/html?q={encoded_query}"
        
        # User Agent is critical for DDG. Use Astraea's rotating identities if available.
        identity = self.security.get_stealth_identity() if self.security else {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36"}
        user_agent = identity["User-Agent"]
        
        cmd = ["curl", "-s", "-A", user_agent, url]
        
        # Execute raw curl command
        # This bypasses python's http stack and any proxy/env vars attached to it
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        
        if result.returncode != 0:
            raise Exception(f"Curl command failed: {result.stderr}")
            
        html_content = result.stdout
        soup = BeautifulSoup(html_content, 'html.parser')
        
        results = []
        # Parse standard DDG HTML structure
        # Results are usually in div.result or div.web-result
        for result_div in soup.find_all('div', class_='result', limit=max_results):
            try:
                title_tag = result_div.find('a', class_='result__a')
                snippet_tag = result_div.find('a', class_='result__snippet')
                
                if title_tag:
                    title = title_tag.get_text(strip=True)
                    href = title_tag['href']
                    body = snippet_tag.get_text(strip=True) if snippet_tag else ""
                    
                    results.append({
                        "title": title,
                        "href": href,
                        "body": body
                     })
            except Exception:
                continue
                
        if results:
            print(f"✅ Found {len(results)} results via Curl (Stealth: Active)")
        else:
            print(f"⚠️ Curl search returned 0 results (Parsing might need adjustment)")
            
        return results

    def _google_fallback(self, query, max_results):
        print(f"⚠️ Switching to Google Search fallback for: '{query}'")
        # Google search is less stealthy with standard libs, but better than nothing
        results = []
        try:
            from googlesearch import search
            google_urls = list(search(query, num_results=max_results, advanced=True))
            for res in google_urls:
                results.append({
                    "title": res.title,
                    "href": res.url,
                    "body": res.description
                })
        except Exception as e:
                print(f"❌ Google Search error: {e}")
        return results

    def deep_research(self, topic: str) -> str:
        """
        Perform a comprehensive research task:
        1. Search for the topic
        2. Extract content from top results
        3. Synthesize a summary using the LLM
        """
        # Audit topic for loyalty if security is available
        if self.security:
             topic = self.security.loyalty_filter(topic)

        print(f"🕵️‍♀️ Initiating Deep Research on: {topic}")
        
        # Local imports to avoid conflict with DDGS
        import requests
        from bs4 import BeautifulSoup
        
        # 1. Search
        search_results = self.search(topic, max_results=3)
        if not search_results:
            return "I couldn't find any information on that topic, my King."
        
        # 2. Scrape & Aggregate Content
        aggregated_content = ""
        for result in search_results:
            try:
                print(f"  📖 Reading: {result['title']}")
                # Use rotating UA for scraping too
                identity = self.security.get_stealth_identity() if self.security else {"User-Agent": "Mozilla/5.0"}
                headers = identity
                
                response = requests.get(result['href'], headers=headers, timeout=5)
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Extract logic: paragraphs and headings
                text = ' '.join([p.get_text() for p in soup.find_all('p')])
                
                # Limit content per page to avoid context overflow
                aggregated_content += f"\n--- Source: {result['title']} ({result['href']}) ---\n"
                aggregated_content += text[:1000] + "...\n"
                
            except Exception as e:
                print(f"  ⚠️ Failed to read {result['href']}: {e}")
                continue
        
        if not aggregated_content:
            # Fallback to search snippets if scraping fails
            print("  ⚠️ Scraping failed, falling back to snippets.")
            aggregated_content = "\n".join([f"- {r['title']}: {r['body']}" for r in search_results])

        # 3. Synthesize with LLM
        return self._synthesize_report(topic, aggregated_content)

    def _synthesize_report(self, topic: str, content: str) -> str:
        """Use the LLM to summarize the research findings."""
        if not self.llm:
            return f"I found some information but my brain isn't connected to summarize it:\n{content[:500]}..."
            
        prompt = f"""You are Delila, an intelligent AI assistant.
        The King has asked you to research: "{topic}".
        
        Here is the raw information gathered from the web:
        {content}
        
        Please provide a concise, comprehensive summary of these findings.
        Focus on the most important facts.
        Format it nicely with bullet points if possible.
        Start by saying "Here is what I found about {topic}, my King:"
        """
        
        # Call the LLM (assuming DelilaNLP structure)
        # We need to access the LLM's raw generation capability specifically
        summary = self.llm._get_ollama_response(prompt) # Re-using the prompt method internally
        return summary
