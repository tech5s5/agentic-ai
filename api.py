from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from orchestrator import Orchestrator
import asyncio

app = FastAPI()
orch = Orchestrator()


@app.get("/run")
async def run_task(task: str):

    async def event_stream():
        queue = asyncio.Queue()

        # callback used by orchestrator to push messages
        def callback(msg: str):
            queue.put_nowait(msg)

        # start agent execution in background
        asyncio.create_task(orch.execute(task, callback))

        # stream messages until END signal
        while True:
            msg = await queue.get()

            if msg == "<<END>>":
                break

            yield msg + "\n"

    return StreamingResponse(event_stream(), media_type="text/plain")
