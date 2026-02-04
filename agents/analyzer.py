from .llm import groq_call

class AnalyzerAgent:
    async def run(self, data):
        prompt = f"Analyze and summarize the following:\n{data}"
        return await groq_call(prompt)
