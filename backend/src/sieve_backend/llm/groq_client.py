"""Primary LLM client: Groq + Llama 3.1 70B.

Spec ref: technical-spec.pdf Section 4.1.
"""

from sieve_backend.settings import settings


class GroqClient:
    """Async wrapper around Groq's chat completions API."""

    def __init__(self) -> None:
        # TODO: initialize groq.AsyncGroq with settings.groq_api_key
        pass

    async def complete(self, prompt: str, system: str | None = None, **kwargs) -> str:
        """Synchronous completion. Returns the assistant's text."""
        # TODO: implement
        raise NotImplementedError

    async def complete_json(self, prompt: str, system: str | None = None) -> dict:
        """Completion that expects valid JSON in the response."""
        # TODO: implement with json_mode if available
        raise NotImplementedError
