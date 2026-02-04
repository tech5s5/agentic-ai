import asyncio
from agents.retriever import RetrieverAgent
from agents.analyzer import AnalyzerAgent
from agents.writer import WriterAgent

retriever = RetrieverAgent()
analyzer = AnalyzerAgent()
writer = WriterAgent()


class Orchestrator:

    async def safe_run(self, agent, input_data):
        for _ in range(3):
            try:
                return await agent.run(input_data)
            except Exception:
                await asyncio.sleep(1)
        return "Agent failed after retries."

    async def execute(self, user_task, stream_callback):

        stream_callback("Step 1: Retrieving data...")
        data = await self.safe_run(retriever, user_task)

        stream_callback("Step 2: Analyzing data...")
        analysis = await self.safe_run(analyzer, data)

        stream_callback("Step 3: Writing content...")
        post = await self.safe_run(writer, analysis)

        stream_callback("\n✅ Task Completed!\n")
        stream_callback(post)

        # 🔴 IMPORTANT: end signal for streaming
        stream_callback("<<END>>")
