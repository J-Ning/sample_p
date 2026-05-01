# Sample_P - Python Web Application

A Python project demonstrating:
- **FastAPI** async web framework with SQLAlchemy
- **Flask** blueprint-based routing
- **RAG** (Retrieval-Augmented Generation) with LangChain + FAISS + Ollama
- **FAISS** vector similarity search
- **Async PostgreSQL** database access

## Tech Stack
- Python 3.12, FastAPI, Flask
- SQLAlchemy (async), PostgreSQL
- LangChain, FAISS, Ollama embeddings

## Running
```bash
# FastAPI
uvicorn app.main_fastapi:app --reload

# Flask
python app/main_flask.py
```
