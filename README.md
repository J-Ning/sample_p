# Python FastAPI + RAG Pipeline

A Python backend combining **FastAPI**, **Flask**, **SQLAlchemy (async)**, and a **RAG (Retrieval-Augmented Generation)** pipeline using **FAISS**, **LangChain**, and **Ollama** embeddings — all connected to the same PostgreSQL database as the Spring Boot companion project.

---

## What This Project Covers

### Web Frameworks — FastAPI & Flask Side by Side
- **FastAPI** (`/hi`, `/sort`, `/dbbyname1`, `/dbbyname2`) — async endpoints with dependency injection, type hints, and automatic OpenAPI docs
- **Flask** (`/flask/hi`) — lightweight Blueprint-based routing for comparison

### Async Database Access
- **SQLAlchemy async engine** with `asyncpg` driver
- Two query styles demonstrated:
  - **ORM** — `session.get(Person, name)` returns a mapped object directly
  - **Raw SQL** — `session.execute(text(...))` with manual row extraction via `.mappings().first()`

### RAG Pipeline (Retrieval-Augmented Generation)
- **Embedding generation** via Ollama (local LLM) or OpenAI-compatible API
- **FAISS vector store** — similarity search over pre-embedded documents
- **Reranking** — a second-pass API call (e.g., `bge-reranker-v2-m3`) to re-score retrieved documents by relevance
- **Full pipeline**: embed query → FAISS top-K retrieval → rerank → final top-K results

### Vector Search Fundamentals
- **Bare FAISS** (`faissTest.py`) — building an index from scratch, adding vectors, querying nearest neighbors with L2 distance
- **Pre-computed embeddings** — loading `.npy` vectors and JSON documents, pairing them into a FAISS index

### LLM Integration
- **Qwen model** chat and generation via Ollama API

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Web Framework | FastAPI + Flask |
| Async DB | SQLAlchemy 2.0 + asyncpg |
| Database | PostgreSQL |
| Vector Store | FAISS (via LangChain) |
| Embeddings | Ollama (`nomic-embed-text`) |
| Reranking | BGE Reranker v2 (API) |
| LLM | Qwen 2 (via Ollama) |
| Orchestration | LangChain |

---

## Project Structure

```
app/
├── main_fastapi.py               # FastAPI entry point
├── main_flask.py                  # Flask entry point
├── database.py                    # Async SQLAlchemy engine + session
├── config_faiss.py                # Configuration (model names, API keys, URLs)
├── contents.json                  # Sample documents (Chinese banking forum posts)
├── embeddings.npy                 # Pre-computed embedding vectors
├── bizstkey.csv                   # Business key reference data
├── fti.json                       # FAISS index metadata
├── fti2.json                      # FAISS index metadata (with reranking)
├── qwen.py                        # Qwen LLM chat/generate via Ollama
├── npy_open.py                    # Utility to inspect .npy files
├── raglangchain_ollama.py         # Full RAG: Ollama embeddings → FAISS → rerank
├── raglangchain_openapi.py        # RAG via OpenAI-compatible embedding API
├── raglangchain_files.py          # RAG from pre-saved local files
├── models/
│   └── sqlMapping_fastapi.py      # SQLAlchemy ORM model (Person)
├── routers/
│   ├── fastapicontroller.py       # FastAPI routes (hi, sort, db queries)
│   └── flaskController.py         # Flask Blueprint route
├── services/
│   ├── swap.py                    # hiService + sortService (selection sort)
│   └── faissTest.py               # Standalone FAISS vector search demo
├── schemas/                       # (Pydantic schemas — extensible)
└── tests/                         # (Test directory — extensible)

requirements.txt
```

---

## API Endpoints

### FastAPI (default: `http://localhost:8000`)
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/hi?name=World` | Hello greeting |
| GET | `/sort?list=5,4,3,6,0` | Sort a list |
| GET | `/dbbyname1?name=Alice` | Query person by name (ORM) |
| GET | `/dbbyname2?name=Alice` | Query person by name (raw SQL) |

### Flask (default: `http://localhost:5000`)
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/flask/hi?name=Flask` | Hello greeting |

---

## RAG Pipeline Flow

```
User Query
    │
    ▼
┌──────────────────┐
│  Embed query      │  (Ollama / OpenAI-compatible API)
│  → float vector   │
└────────┬─────────┘
         ▼
┌──────────────────┐
│  FAISS search     │  Retrieve top-20 candidates by L2 distance
│  (similarity)     │
└────────┬─────────┘
         ▼
┌──────────────────┐
│  Rerank API       │  Re-score candidates with BGE Reranker
│  → top-5 results  │
└────────┬─────────┘
         ▼
   Final ranked documents
```

---

## Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure
Edit `app/config_faiss.py` with your environment:
```python
OLLAMA_BASE_URL = "http://localhost:11434"    # Your Ollama server
EMBEDDING_API_KEY = "your-key"               # If using OpenAI-compatible API
RERANK_API_KEY = "your-key"                  # Reranking service key
RERANK_URL = "http://your-rerank-server/v1/rerank"
```

Update `app/database.py` with your PostgreSQL connection string.

### 3. Run

**FastAPI:**
```bash
uvicorn app.main_fastapi:app --reload
```

**Flask:**
```bash
python app/main_flask.py
```

**RAG pipeline (standalone):**
```bash
cd app
python raglangchain_ollama.py
```

---

## Sample RAG Output

```
Query: "今天在新加坡分行吃"

Rank1: 今天在新加坡分行吃到超好吃的海南鸡饭！
真的太香了，推荐大家去试试附近的 Maxwell Food Centre。

Rank2: 新加坡分行的咖啡机坏了，有人知道怎么报修吗？
我试了客服电话但没人接。

Rank3: 马来西亚客户很喜欢我们的 digital onboarding 流程！
流程简洁，客户反馈非常好。
```
