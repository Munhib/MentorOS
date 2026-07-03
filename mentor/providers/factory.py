from mentor.config import settings
from mentor.providers.ollama import OllamaProvider
from mentor.providers.base import AIProvider


def get_provider() -> AIProvider:
    """
    Return the configured AI provider.
    """

    if settings.provider.lower() == "ollama":
        return OllamaProvider()

    raise ValueError(
        f"Unsupported provider: {settings.provider}"
    )