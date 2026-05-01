import requests
# allow you to send HTTP request

# from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
#bare faiss you have to handle building the index yourselves, mapping the doc, etc(see faissTest.
from langchain_core.embeddings import Embeddings
from langchain_community.embeddings import OllamaEmbeddings
# to create sutoms Embedding clients (in this case _Dummy)
from langchain_core.documents import Document
import config_faiss as config_faiss

#----- for reranking
from operator import itemgetter
#---------------------------------rerank-------------------------------

def rerank_with_api(query: str, docs, top_k: int =5):

    passages = [d.page_content for d in docs]
    payload ={
        "model": config_faiss.RERANK_MODEL,
        "query": query,
        "documents": passages
    }

    headers = {
        "Authorization": f"Bearer {config_faiss.RERANK_API_KEY}",
        "Content-Type": "application/json"
    }

    url= f"{config_faiss.RERANK_URL}"
    resp = requests.post(url, json=payload, headers=headers, verify=False, timeout=30)
    if resp.status_code !=200: # for seeing the error
        print (resp.status_code, resp.text)
        resp.raise_for_status()
        # raise error instead of silent failing

    data= resp.json()
    scored = [(item["index"], float(item["relevance_score"])) for item in data["results"]]

    scored.sort(key=itemgetter(1), reverse=True)
    #0 = sort by index, original order, 1 = sort by score bc u want higest score
    ranked_docs = [docs[i] for i, _ in scored[:top_k]]
    return ranked_docs

def retrieve_then_rerank(vs,query_vec, query_text, faiss_k=20, final_k=5):
    rough = vs.similarity_search_by_vector(query_vec, k=faiss_k)
    return rerank_with_api(query_text, rough, top_k=final_k)

# ------- using Ollama Embedding-------------------------------
embedding_model = OllamaEmbeddings(
    model=config_faiss.OLLAMA_MODEL,
    base_url=config_faiss.OLLAMA_BASE_URL
)


# data = ["Henry loves chocolate"]

# vs = FAISS.from_texts(data, embedding_model)

# query = vs.similarity_search("What does Henry love?", k=1)

# print(query[0].page_content)


#-----------------------for openAPI style-----------------------
def get_embedding(text:str):
    url= f"{config_faiss.OLLAMA_BASE_URL}/v1/embeddings"
    headers={"Authorization":f"Bearer {config_faiss.EMBEDDING_API_KEY}"}
    #prepares HTTP authorization header so the request includes ur API
    payload={"model":config_faiss.OLLAMA_MODEL, "input":text}
    #mode u wanna use + input text

    #------------------embedding to new text (for when you add your own db, create a new db, NOT current)

    resp = requests.post(url, json=payload, headers=headers, verify=False)
    # sends the request to the internal embedding server with info + ignore SSL certificate

    if resp.status_code !=200:
        print (resp.status_code, resp.text)
        resp.raise_for_status()
        # raise error instead of silent failing
    return resp.json()["data"][0]["embedding"]
    # parse JSON and extract actual embedding vector(list of floats)

#-------------------load saved data-------------------
import json
import numpy as np

with open("app/contents.json", "r", encoding="utf-8") as f:
    texts= json.load(f)
docs_vecs = np.load("app/embeddings.npy")

# 1docs = ["Henry loves chocolate",
#          "Hi!",
#          "A loves boba"]

docs = [
    Document(page_content=f"{row['title']}\n{row['content']}", metadata=row)
    for row in texts
]

# 2embeddings= [get_embedding(d) for d in docs]
embeddings= [get_embedding(d.page_content) for d in docs]

# produce a list of vectors
# 3text_embeddings = list(zip(docs, embeddings))
text_embeddings = [(d.page_content, emb) for d, emb in zip(docs, embeddings)]
# pairs each doc(sentences in this case) to its vectors

class _Dummy(Embeddings):
    """
    stub class to satisfy FAISS req of an Embedding object
    """
    def embed_documents(self, text): raise NotImplementedError
    def embed_query(self, text): raise NotImplementedError


vs = FAISS.from_embeddings(text_embeddings=text_embeddings, embedding=_Dummy())
# create FAISS index from your (text, vector) pairs

query =  "今天在新加坡分行吃"
q_emb = get_embedding(query)
results = retrieve_then_rerank(vs, q_emb,query, faiss_k=20, final_k=5)

for i, doc in enumerate(results[:5]):
    print(f"Rank{i+1}: {doc.page_content}\n")

# url= f"{config.EMBEDDING_BASE_URL}/embeddings"
# headers={"Authorization":f"Bearer {config.EMBEDDING_API_KEY}"}
# payload={"model":config.EMBEDDING_MODEL, "input":"Henry loves chocolate"}

# resp = requests.post(url, json=payload, headers=headers, verify=False)

# print(resp.text)
