import json
import numpy as np
from langchain_community.vectorstores import FAISS
from langchain_core.embeddings import Embeddings
from langchain_core.documents import Document
import config_faiss as config_faiss
from raglangchain_ollama import get_embedding, rerank_with_api

# --- RAG pipeline loading from local files (embeddings.npy + contents.json) ---

def load_docs_from_json(path: str = "app/contents.json"):
    """Load documents from local JSON file."""
    with open(path, "r", encoding="utf-8") as f:
        texts = json.load(f)
    docs = [
        Document(page_content=f"{row['title']}\n{row['content']}", metadata=row)
        for row in texts
    ]
    return docs


def load_embeddings_from_npy(path: str = "app/embeddings.npy"):
    """Load pre-computed embeddings from .npy file."""
    return np.load(path)


class _Dummy(Embeddings):
    """Stub class to satisfy FAISS requirement of an Embeddings object."""
    def embed_documents(self, texts): raise NotImplementedError
    def embed_query(self, text): raise NotImplementedError


def build_index_from_files(docs_path="app/contents.json", emb_path="app/embeddings.npy"):
    """Build FAISS index from pre-saved files."""
    docs = load_docs_from_json(docs_path)
    vecs = load_embeddings_from_npy(emb_path)

    text_embeddings = [(d.page_content, emb.tolist()) for d, emb in zip(docs, vecs)]
    vs = FAISS.from_embeddings(text_embeddings=text_embeddings, embedding=_Dummy())
    return vs, docs


if __name__ == "__main__":
    vs, docs = build_index_from_files()

    query = "咖啡机坏了"
    q_emb = get_embedding(query)

    # Simple similarity search
    results = vs.similarity_search_by_vector(q_emb, k=3)
    print("=== Similarity Search Results ===")
    for i, doc in enumerate(results):
        print(f"Rank{i+1}: {doc.page_content}\n")

    # With reranking
    results_reranked = rerank_with_api(query, results, top_k=3)
    print("=== Reranked Results ===")
    for i, doc in enumerate(results_reranked):
        print(f"Rank{i+1}: {doc.page_content}\n")
