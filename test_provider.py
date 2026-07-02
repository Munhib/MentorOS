from mentor.providers.ollama import OllamaProvider

provider = OllamaProvider()

messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant. Keep answers under 20 words.",
    },
    {
        "role": "user",
        "content": "What is Python?",
    },
]

print(provider.chat(messages))