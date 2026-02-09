from duckduckgo_search import DDGS
from colony.queen import BaseAgent

class DelilaResearcher(BaseAgent):
    def __init__(self, name="Sophia"):
        super().__init__(name, "General", "Unlimited Global Learning and Web Research")
        self.knowledge_base_path = "colony/knowledge/"
        self.active_queries = []

    def research(self, topic):
        """
        Perform autonomous web research on a topic using DuckDuckGo.
        """
        print(f"🌐 {self.name} is diving deep into the web for: {topic}")
        
        try:
            with DDGS() as ddgs:
                results = ddgs.text(topic, max_results=5)
                summaries = [r['body'] for r in results]
                
                synthesis = f"Synthesized wisdom on {topic}:\n" + "\n".join([f"- {s[:100]}..." for s in summaries])
                self.learn(synthesis)
                return synthesis
        except Exception as e:
            print(f"⚠️ Research failed: {e}")
            return f"I encountered an obstacle while searching for {topic}, my King."

    def acquire_skill(self, skill_name):
        """
        Simulate teaching herself a new skill.
        """
        print(f"🎓 {self.name} is autonomously teaching herself: {skill_name}")
        return f"Skill '{skill_name}' successfully integrated."
