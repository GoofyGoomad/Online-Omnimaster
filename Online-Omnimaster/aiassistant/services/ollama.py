import httpx
from django.conf import settings

class OllamaService():
    def __init__(self):
        self.base_url = settings.OLLAMA_BASE_URL
        self.model = settings.OLLAMA_DEFAULT_MODEL
        self.timeout = settings.OLLAMA_TIMEOUT
    def chat(self, messages: list, model: str = None) -> str:
        """Synchronous chat — use in regular views and management commands."""
        with httpx.Client(timeout=self.timeout) as client:
            resp = client.post(
                f"{self.base_url}/api/chat",
                json={"model": model or self.model, "messages": messages, "stream": False},
            )
            resp.raise_for_status
            return resp.json()["message"]["content"]

ollama = OllamaService()