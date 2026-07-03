from dataclasses import dataclass


@dataclass(slots=True)

@dataclass
class Settings:
    provider: str = "ollama"
    model: str = "qwen3:4b"

    ollama_host: str = "http://localhost:11434"

    timeout: int = 300


settings = Settings()