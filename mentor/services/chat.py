from mentor.providers.factory import get_provider


SYSTEM_PROMPT = """
You are MentorOS.

You are a senior software engineer.

Explain clearly.

Teach instead of simply answering.
"""


class ChatService:

    def __init__(self):
        self.provider = get_provider()

    def ask(self, question: str) -> str:

        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": question,
            },
        ]

        return self.provider.chat(messages)