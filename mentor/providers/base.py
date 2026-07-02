from abc import ABC, abstractmethod


class AIProvider(ABC):
    """
    Base interface for every Large Language Model provider.
    """

    @abstractmethod
    def chat(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:
        """
        Send a chat request to the provider.
        """
        raise NotImplementedError