import requests

from mentor.config import settings
from mentor.providers.base import AIProvider


class OllamaProvider(AIProvider):
    """
    Ollama implementation of AIProvider.
    """

    def __init__(self) -> None:
        self.url = f"{settings.ollama_host}/api/chat"

    def chat(
        self,
        messages: list[dict[str, str]],
    ) -> str:

        payload = {
            "model": settings.model,
            "messages": messages,
            "stream": False,
        }
        
        print("Sending payload:")
        print(payload)

        response = requests.post(
            self.url,
            json=payload,
            timeout=settings.timeout,
        )

        response.raise_for_status()

        data = response.json()

        return data["message"]["content"]