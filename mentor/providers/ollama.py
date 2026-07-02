import requests

from mentor.config import settings
from mentor.providers.base import AIProvider


class OllamaProvider(AIProvider):

    def __init__(self):
        self.url = f"{settings.ollama_host}/api/chat"

    def chat(self, system_prompt: str, user_prompt: str) -> str:

        payload = {
            "model": settings.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "stream": False,
        }

        print("Sending request to:", self.url)
        print("Payload:", payload)

        response = requests.post(
            self.url,
            json=payload,
            timeout=300,
        )

        print("Status:", response.status_code)
        print("Headers:", response.headers)
        print("Raw response:")
        print(response.text)

        response.raise_for_status()

        return response.text
    