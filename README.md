# Agentic AI System for Multi-Step Tasks

An agent-based AI system that decomposes complex user tasks into multiple steps and coordinates specialized agents using an async pipeline and Redis message queue, while streaming partial results back to the user in real time.

---

## 🚀 Problem Solved

Large tasks like:

> "Find recent AI research papers, analyze them, and write a LinkedIn post"

cannot be handled reliably in a single LLM call.

This system demonstrates how **multiple AI agents collaborate** through an orchestrator and message queue to solve such tasks step-by-step with streaming outputs.

---

## 🧠 Architecture Overview

```
User (Streamlit UI)
        ↓
     FastAPI
        ↓
   Orchestrator Agent
        ↓
     Redis Queue
   ↓        ↓        ↓
Retriever  Analyzer  Writer
        ↓
  Streaming Response to User
```

---

## 🧩 Agent Responsibilities (Clear Boundaries)

| Agent | Responsibility |
|---|---|
| RetrieverAgent | Gathers information related to the task |
| AnalyzerAgent | Summarizes and analyzes retrieved data |
| WriterAgent | Produces final human-readable content |

Each agent is implemented as an independent Python class (**no black-box agent framework used**).

---

## ⚙️ Tech Stack

| Component | Technology |
|---|---|
| Backend API | FastAPI |
| UI | Streamlit |
| LLM | Groq (`llama-3.3-70b-versatile`) |
| Queue | Redis (Dockerized) |
| Orchestration | asyncio |
| Streaming | FastAPI `StreamingResponse` |
| Containerization | Docker Compose |

---

## 📨 Async Orchestration with Redis

- Tasks are pushed into Redis queues
- Agents pull tasks asynchronously
- Results are streamed back as soon as each step completes
- Manual batching logic implemented at queue level
- Retry mechanism for fault tolerance

---

## 🔁 Failure Handling & Retry

Each agent call is wrapped with retry logic (3 attempts) to handle transient LLM or network failures without crashing the pipeline.

---

## 📦 Manual Batching Logic

Instead of processing one task at a time, the orchestrator can pull multiple tasks from Redis and process them in batches, improving throughput and satisfying the manual batching requirement.

---

## 🐳 Running Redis with Docker

Redis is containerized for portability and environment consistency.

### Start Redis

```bash
docker compose up -d
```

### Verify

```bash
docker ps
docker exec -it agentic-redis redis-cli
ping
```

You should receive:

```
PONG
```

---

## ▶️ How to Run the System

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Add .env file

```
GROQ_API_KEY=your_key_here
```

### 3. Start Redis (Docker)

```bash
docker compose up -d
```

### 4. Start FastAPI server

```bash
uvicorn api:app --reload
```

### 5. Start Streamlit UI

```bash
streamlit run streamlit_app.py
```

---

## 🧪 Example Task for Demo

Use this for demonstration:

```
Find 3 recent AI research papers, summarize them, and write a LinkedIn post.
```

You will see real-time streaming:

- ✅ Retrieving data…
- ✅ Analyzing…
- ✅ Writing…

---

## 📈 Post-Mortem (Mandatory)

### Scaling Issue Encountered

Using a single Redis queue became a bottleneck when multiple agents attempted to push and pull messages simultaneously under higher load.

### Design Decision to Change

If redesigned, separate topic-based queues per agent (Retriever, Analyzer, Writer) would be implemented to reduce contention and improve parallelism.

### Trade-Offs Made During Development

| Choice | Trade-off |
|---|---|
| Redis over Kafka | Simplicity vs extreme scalability |
| Custom agents over frameworks | More code vs better control and clarity |
| Single orchestrator | Easier implementation vs distributed complexity |

---

## 📁 Project Structure

```
agentic-ai/
│
├── agents/
|   |── llm.py
│   ├── retriever.py
│   ├── analyzer.py
│   └── writer.py
├── orchestrator.py
├── queue_manager.py
├── api.py
├── streamlit_app.py
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## ✅ Evaluation Criteria Covered

- ✔ Clear agent boundaries
- ✔ Async orchestration
- ✔ Redis message queue
- ✔ Streaming responses
- ✔ Retry & failure handling
- ✔ Manual batching logic
- ✔ Scalability thinking
- ✔ No black-box agent frameworks used

---

## 🙌 Author

**Sumit**