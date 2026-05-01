import requests
import json
import numpy as np
from langchain_community.vectorstores import FAISS
from langchain_core.embeddings import Embeddings
from langchain_core.documents import Document
import config_faiss as config_faiss

# --- OpenAPI-compatible embedding + RAG pipeline ---

def get_embedding_openapi(text: str):
    """Get embedding via OpenAI-compatible API endpoint."""
    url = f"{config_faiss.OLLAMA_BASE_URL}/v1/embeddings"
    headers = {
        "Authorization": f"Bearer {config_faiss.EMBEDDING_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {"model": config_faiss.OLLAMA_MODEL, "input": text}

    resp = requests.post(url, json=payload, headers=headers, verify=False)
    if resp.status_code != 200:
        print(resp.status_code, resp.text)
        resp.raise_for_status()
    return resp.json()["data"][0]["embedding"]


class OpenAPIEmbeddings(Embeddings):
    """LangChain-compatible embeddings wrapper using OpenAI-compatible API."""

    def embed_documents(self, texts):
        return [get_embedding_openapi(t) for t in texts]

    def embed_query(self, text):
        return get_embedding_openapi(text)


if __name__ == "__main__":
    # Load contents
    with open("app/contents.json", "r", encoding="utf-8") as f:
        texts = json.load(f)

    docs = [
        Document(page_content=f"{row['title']}\n{row['content']}", metadata=row)
        for row in texts
    ]

    embedding_model = OpenAPIEmbeddings()

    # Build FAISS index
    vs = FAISS.from_documents(docs, embedding_model)

    # Query
    query = "新加坡分行吃饭"
    results = vs.similarity_search(query, k=3)

    for i, doc in enumerate(results):
        print(f"Rank{i+1}: {doc.page_content}\n")
