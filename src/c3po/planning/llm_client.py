def ask_ollama(prompt: str) -> str:
    resp = requests.post(f"{settings.ollama_host}/api/generate",
                        json={"model": settings.ollama_model, "prompt": prompt, "stream": False, "format": "json"})
    return resp.json()["response"]