from abc import ABC, abstractmethod


class AIProvider(ABC):
    """
    Base interface for every AI provider.
    """

    @abstractmethod
    def chat(
        self,
        messages: list[dict[str, str]],
    ) -> str:
        """
        Send a chat request to an AI model.
        """
        raise NotImplementedError