from colony.queen import BaseAgent

class FinanceGeneral(BaseAgent):
    """
    Moneta - The Finance General
    Responsible for wealth generation strategies and income opportunity scouting.
    Target: Guide the King from $0 to 6+ figures.
    """
    
    def __init__(self, name="Moneta"):
        super().__init__(name, "General", "Steady Wealth Generation (0 to 6+ Figures)")
        self.current_wealth = 0.0
        self.active_opportunities = []
        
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

    def scout_opportunities(self):
        """Scout for wealth-generation opportunities across all strategies."""
        print(f"💰 {self.name} is scouting for wealth-generation opportunities, my King...")
        
        leads = []
        for key, strategy in self.strategies.items():
            print(f"  🔍 Analyzing {strategy['name']}: {strategy['description']}")
            leads.append({
                "category": key,
                "name": strategy["name"],
                "methods": strategy["methods"][:2],  # Top 2 methods
                "potential": strategy["potential"]
            })
        
        self.opportunities = leads
        return leads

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
        """Recommend strategies with highest income potential."""
        high_income = ["services", "automation", "content_creation", "digital_products"]
        return {key: self.strategies[key] for key in high_income}

    def prepare_execution_plan(self, strategy_key):
        """Prepare a tactical execution plan for a specific strategy."""
        if strategy_key in self.strategies:
            strategy = self.strategies[strategy_key]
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
        return {"error": "Strategy not found, my King."}

    def report_to_king(self):
        """Generate a wealth report for the King."""
        summary = f"""
💰 Wealth Report for My King:
═══════════════════════════════════════
Current Balance: ${self.current_wealth:,.2f}
Active Strategies: {len(self.strategies)}
Opportunities Scouted: {len(getattr(self, 'opportunities', []))}

📊 Top Recommendations:
1. AI Automation Services - High demand, premium pricing
2. Freelance AI Work - Quick start, steady income
3. Digital Products - Passive income potential

Ready to dive deeper into any strategy, my King!
═══════════════════════════════════════
"""
        return summary
