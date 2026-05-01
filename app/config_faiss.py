# Configuration for FAISS, Ollama Embeddings, and Reranking
# Update these values to match your environment

# --- Ollama Embedding settings ---
OLLAMA_MODEL = "nomic-embed-text"
OLLAMA_BASE_URL = "http://localhost:11434"  # default Ollama URL

# --- Embedding API settings (OpenAI-compatible) ---
EMBEDDING_API_KEY = "your-embedding-api-key"

# --- Reranking settings ---
RERANK_MODEL = "bge-reranker-v2-m3"
RERANK_API_KEY = "your-rerank-api-key"
RERANK_URL = "http://localhost:8000/v1/rerank"
