import requests

from mentor.config import settings


class HealthChecker:
    """Checks whether local AI services are available."""

    @staticmethod
    def check_ollama() -> bool:
        try:
            response = requests.get(
                f"{settings.ollama_host}/api/version",
                timeout=5,
            )
            return response.status_code == 200
        except requests.RequestException:
            return False