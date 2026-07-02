from dataclasses import dataclass
import os


@dataclass(slots=True)
class Settings:
    """
    Global application settings.
    """

    ollama_host: str = os.getenv(
        "OLLAMA_HOST",
        "http://localhost:11434",
    )

    model: str = os.getenv(
        "MENTOR_MODEL",
        "qwen3:4b",
    )

    timeout: int = int(
        os.getenv(
            "MENTOR_TIMEOUT",
            "120",
        )
    )


settings = Settings()