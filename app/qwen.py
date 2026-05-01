import requests
import json
import config_faiss as config_faiss

# --- Qwen model chat via Ollama-compatible API ---

def qwen_chat(prompt: str, model: str = "qwen2:7b") -> str:
    """
    Send a chat prompt to Qwen model via Ollama API.
    """
    url = f"{config_faiss.OLLAMA_BASE_URL}/api/chat"
    payload = {
        "model": model,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "stream": False
    }

    resp = requests.post(url, json=payload, verify=False, timeout=60)
    if resp.status_code != 200:
        print(resp.status_code, resp.text)
        resp.raise_for_status()

    data = resp.json()
    return data["message"]["content"]


def qwen_generate(prompt: str, model: str = "qwen2:7b") -> str:
    """
    Send a generate prompt to Qwen model via Ollama API.
    """
    url = f"{config_faiss.OLLAMA_BASE_URL}/api/generate"
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }

    resp = requests.post(url, json=payload, verify=False, timeout=60)
    if resp.status_code != 200:
        print(resp.status_code, resp.text)
        resp.raise_for_status()

    data = resp.json()
    return data["response"]


if __name__ == "__main__":
    # Test Qwen chat
    response = qwen_chat("你好，请用中文介绍一下你自己")
    print("Qwen response:")
    print(response)
