
from .llm import groq_call

class WriterAgent:
    async def run(self, analysis):
        prompt = f"Write a professional LinkedIn post based on:\n{analysis}"
        return await groq_call(prompt)

