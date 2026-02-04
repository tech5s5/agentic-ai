from .llm import groq_call
import os
from dotenv import load_dotenv


class RetrieverAgent:
    async def run(self, task):
        prompt = f"Search and retrieve detailed information for: {task}"
        return await groq_call(prompt)