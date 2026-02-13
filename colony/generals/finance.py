from colony.queen import BaseAgent
from colony.generals.finance_utils import MarketDataFetcher, StrategyBacktester
from colony.generals.finance_engine import FinanceEngine

class FinanceGeneral(BaseAgent):
    """
    Moneta - The Finance General
    Responsible for wealth generation strategies and income opportunity scouting.
    Target: Guide the King from $0 to 6+ figures.
    """
    
    
    def __init__(self, name="Moneta", researcher=None, brain=None, security=None, runtime=None):
        super().__init__(name, "General", "Steady Wealth Generation (0 to 6+ Figures)")
        self.current_wealth = 0.0
        self.active_opportunities = []
        self.researcher = researcher
        self.brain = brain
        self.security = security
        self.runtime = runtime
        self.engine = FinanceEngine(security=self.security, runtime=self.runtime)
        self.ledger = {
            "potential_leads": [],
            "active_ventures": [],
            "completed_ventures": []
        }
        
        # Sentinel Configuration
        self.sentinel_active = False
        self.monitored_assets = {
            "bitcoin": {"type": "crypto", "threshold": 0.02, "last_price": 0.0},
            "EUR": {"type": "forex", "target": "USD", "threshold": 0.005, "last_price": 0.0},
            "Gold": {"type": "commodity", "symbol": "GC=F", "threshold": 0.01, "last_price": 0.0}
        }
        
        # Income generation strategies with detailed methods
        self.strategies = {
            "freelance": {
                "name": "Freelance & Gig Economy",
                "description": "Using AI to accelerate freelance work",
                "methods": [
                    "AI-assisted web development (Fiverr, Upwork)",
                    "Content writing with AI enhancement",
                    "AI-powered logo and graphic design",
                    "Video editing with AI tools",
                    "Virtual assistant services",
                    "AI prompt engineering services"
                ],
                "potential": "$500 - $10,000/month"
            },
            "digital_products": {
                "name": "Digital Products",
                "description": "Create once, sell forever",
                "methods": [
                    "E-books and guides (using AI for drafting)",
                    "Online courses (Udemy, Skillshare)",
                    "Notion/Figma templates",
                    "Stock photos/videos/music",
                    "Software tools and SaaS",
                    "Mobile apps and games"
                ],
                "potential": "$100 - $50,000/month (passive)"
            },
            "content_creation": {
                "name": "Content Creation",
                "description": "Build audience, monetize attention",
                "methods": [
                    "YouTube channel (ad revenue + sponsorships)",
                    "TikTok/Instagram (brand deals)",
                    "Newsletter (Substack, paid subscriptions)",
                    "Podcast (sponsorships)",
                    "Blog (affiliate + ads)"
                ],
                "potential": "$0 - $100,000+/month"
            },
            "trading": {
                "name": "Trading & Investing",
                "description": "Make money work for you",
                "methods": [
                    "Cryptocurrency (spot trading, DCA)",
                    "Stock market (dividends, growth)",
                    "Forex trading",
                    "Options trading",
                    "Real estate (REITs for low capital)"
                ],
                "potential": "Variable (high risk/high reward)"
            },
            "arbitrage": {
                "name": "Arbitrage & Reselling",
                "description": "Buy low, sell high",
                "methods": [
                    "Online retail arbitrage (Amazon, eBay)",
                    "Sneaker/collectible reselling",
                    "Domain flipping",
                    "NFT/digital asset flipping",
                    "Cross-platform price arbitrage"
                ],
                "potential": "$500 - $5,000/month"
            },
            "services": {
                "name": "Service Business",
                "description": "Exchange expertise for income",
                "methods": [
                    "Consulting in your field",
                    "Coaching/mentoring",
                    "Agency model (hire others, scale)",
                    "Done-for-you services",
                    "White-label services"
                ],
                "potential": "$2,000 - $50,000+/month"
            },
            "automation": {
                "name": "AI Automation Services",
                "description": "Help businesses automate with AI",
                "methods": [
                    "Build chatbots for businesses",
                    "AI workflow automation",
                    "Data analysis and reporting",
                    "Content generation pipelines",
                    "Custom AI solutions"
                ],
                "potential": "$1,000 - $20,000/project"
            }
        }

    def get_market_snapshot(self):
        return self.engine.ingest_market_snapshot()

    def simulate_trade_idea(self, asset_name, current_price, strategy_logic=None):
        return self.engine.simulate_strategy(asset_name, current_price, strategy_logic)

    def queue_trade_proposal(self, symbol, side, rationale):
        return self.engine.propose_trade(symbol, side, rationale)

    def scout_opportunities(self):
        """Scout for wealth-generation opportunities across all strategies."""
        print(f"💰 {self.name} is scouting for wealth-generation opportunities, my King...")
        
        leads = []
        for key, strategy in self.strategies.items():
            # print(f"  🔍 Analyzing {strategy['name']}: {strategy['description']}")
            leads.append({
                "category": key,
                "name": strategy["name"],
                "methods": strategy["methods"][:2],  # Top 2 methods
                "potential": strategy["potential"]
            })
        
        self.opportunities = leads
        return leads

    def scan_markets(self):
        """
        Sentinel Method: Scan monitored assets for price changes and high-probability setups.
        Called by the Queen's main loop or a background runner.
        """
        alerts = []
        print(f"💰 {self.name} Sentinel is scanning markets...")
        
        # 1. Check Bitcoin
        btc_price = MarketDataFetcher.get_crypto_price("bitcoin", security=self.security)
        if btc_price:
            alerts.extend(self._check_asset_alert("bitcoin", btc_price))

        # 2. Check Forex (EUR/USD)
        eur_usd = MarketDataFetcher.get_forex_rate("EUR", "USD", security=self.security)
        if eur_usd:
            alerts.extend(self._check_asset_alert("EUR", eur_usd))

        # 3. Check Gold
        gold_price = MarketDataFetcher.get_gold_price(security=self.security)
        if gold_price:
            alerts.extend(self._check_asset_alert("Gold", gold_price))

        return alerts

    def _check_asset_alert(self, asset_name, current_price):
        """Internal logic to check triggers and run backtests."""
        alerts = []
        config = self.monitored_assets[asset_name]
        last_price = config["last_price"]
        
        # Update price
        self.monitored_assets[asset_name]["last_price"] = current_price
        
        if last_price == 0:
            return []  # First run initialization

        # Calculate change
        change_pct = (current_price - last_price) / last_price
        
        # Condition 1: Price Movement > Threshold
        if abs(change_pct) >= config["threshold"]:
            direction = "surged" if change_pct > 0 else "dropped"
            alerts.append(f"{asset_name} has {direction} by {change_pct*100:.2f}%. Current: {current_price}")
            
        # Condition 2: High Probability Setup (King's Decree: >90% Win Rate)
        # We simulate a strategy check here
        win_rate, verdict = StrategyBacktester.run_simulation(asset_name, current_price)
        
        if win_rate > 0.90:
            alerts.append(f"🚨 PRIME SETUP detected on {asset_name}. Strategy Backtest indicates {win_rate*100:.1f}% Win Rate! Verdict: {verdict}")
            
        return alerts

    def study_strategy(self, topic: str):
        """
        Recursive Learning: Study a strategy from the web, synthesize rules, and backtest.
        """
        if not self.researcher or not self.brain:
            return "I need my Research eyes and Strategic brain connected to study, my King."
            
        print(f"💰 {self.name} is studying the strategy: {topic}")
        
        # 1. Research phase
        research_notes = self.researcher.deep_research(f"Trading strategy details for {topic}: entry rules, exit rules, and indicators used.")
        
        # 2. Synthesis phase (LLM)
        prompt = f"""You are Moneta's Strategy Composer. 
        Analyze these research notes: "{research_notes}"
        
        Convert this into a valid Python-evaluable JSON strategy.
        Available Context Variables: price, sma_20, rsi_14
        
        Return ONLY a JSON block like this:
        {{
          "name": "Strategy Name",
          "entry": "price < sma_20 * 0.99",
          "exit": "price > sma_20 * 1.01",
          "indicators": ["sma_20"]
        }}
        """
        
        try:
            import json
            response = self.brain._get_ollama_response(prompt)
            # Find the first { and last } to extract JSON
            start = response.find('{')
            end = response.rfind('}') + 1
            strategy_json = json.loads(response[start:end])
            
            # 3. Backtest phase
            win_rate, report = StrategyBacktester.run_simulation(topic, 50000, strategy_json) # Asset price is arbitrary for mock history
            
            # 4. Final Verdict
            verdict = "VIABLE" if win_rate > 0.85 else "REJECTED"
            summary = f"""
📚 Strategy Study: {strategy_json['name']}
═══════════════════════════════════════
Status: {verdict}
Calculated Win Rate: {win_rate*100:.1f}%
Details: {report}

Moneta's Thought: {'I will add this to my active sentinel watch.' if verdict == 'VIABLE' else 'I do not recommend this strategy at this time.'}
═══════════════════════════════════════
"""
            return summary
            
        except Exception as e:
            return f"King, I studied {topic} but had trouble composing the mathematical rules: {e}"

    def analyze_market(self, topic: str):
        """
        Use the Researcher to analyze a specific market sector.
        """
        if not self.researcher:
            return "I don't have access to the Researcher yet, my King."
            
        print(f"💰 {self.name} is analyzing the market for: {topic}")
        research_report = self.researcher.deep_research(f"current market trends and profitability for {topic}")
        
        # Store in ledger
        self.ledger["potential_leads"].append({
            "topic": topic,
            "report_summary": research_report[:200] + "..."
        })
        
        return research_report

    def evaluate_gig(self, gig_description: str):
        """
        Use the Brain (LLM) to evaluate a specific gig or opportunity.
        """
        if not self.brain:
             return "My strategic brain is not connected, my King."
             
        prompt = f"""You are Moneta, the Finance General.
        Evaluate this income opportunity for the King: "{gig_description}"
        
        Assess:
        1. Profit Potential (Low/Med/High)
        2. Difficulty (Easy/Med/Hard)
        3. Time Requirement (Quick/Long)
        
        Verdict: Should the King pursue this? (Yes/No/Maybe)
        """
        
        evaluation = self.brain._get_ollama_response(prompt)
        return evaluation

    def get_strategy_details(self, strategy_key):
        """Get detailed information about a specific income strategy."""
        if strategy_key in self.strategies:
            return self.strategies[strategy_key]
        return None

    def list_all_strategies(self):
        """List all available income generation strategies."""
        return list(self.strategies.keys())

    def get_beginner_recommendation(self):
        """Recommend strategies for beginners with low/no capital."""
        beginner_friendly = ["freelance", "content_creation", "digital_products"]
        return {key: self.strategies[key] for key in beginner_friendly}

    def get_high_income_recommendation(self):
        """Recommend strategies with highest income potential, prioritizing Trading and Freelancing."""
        high_income = ["trading", "freelance", "content_creation"]
        return {key: self.strategies[key] for key in high_income}

    def prepare_execution_plan(self, strategy_key):
        """Prepare a tactical execution plan using the Brain."""
        if strategy_key in self.strategies:
            strategy = self.strategies[strategy_key]
            
            # If Brain is available, generate a custom plan
            if self.brain:
                prompt = f"""Create a step-by-step execution plan for the King to start making money with: {strategy['name']}.
                Focus on {strategy['methods'][0]} and {strategy['methods'][1]}.
                Keep it actionable and concise.
                """
                custom_plan = self.brain._get_ollama_response(prompt)
                return custom_plan
                
            # Fallback to static plan
            return {
                "strategy": strategy["name"],
                "steps": [
                    f"1. Research {strategy['name']} market demand",
                    f"2. Choose a method: {strategy['methods'][0]}",
                    "3. Set up necessary accounts/tools",
                    "4. Create initial offering/content",
                    "5. Launch and iterate based on feedback",
                    "6. Scale what works, drop what doesn't"
                ],
                "expected_timeline": "1-3 months to first income",
                "potential": strategy["potential"]
            }
        return "Strategy not found, my King."

    def report_to_king(self):
        """Generate a wealth report for the King."""
        summary = f"""
💰 Wealth Report for My King:
═══════════════════════════════════════
Current Balance: ${self.current_wealth:,.2f}
Active Strategies: {len(self.strategies)}
Unexplored Leads: {len(self.ledger['potential_leads'])}

Sentinel Status: {'Active' if self.sentinel_active else 'Standby'}
Monitored Assets: {', '.join(self.monitored_assets.keys())}

📊 Top Recommendations (King's Decree):
1. **Crypto & Forex Trading** - High priority, market analysis ready
2. **Freelance AI Work** - Immediate cashflow
3. Content Creation - Long term audience building

Ready to analyze the charts or evaluate any token for you!
═══════════════════════════════════════
"""
        return summary
