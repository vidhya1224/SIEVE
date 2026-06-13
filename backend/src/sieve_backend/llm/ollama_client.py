"""Fallback LLM client: Ollama + Qwen 2.5 7B.

Used when Groq is unavailable or for offline development.
"""


class OllamaClient:
    """Async wrapper around the local Ollama HTTP API."""

    def __init__(self) -> None:
        # TODO: initialize httpx.AsyncClient pointing at settings.ollama_base_url
        pass

    async def complete(self, prompt: str, system: str | None = None) -> str:
        """Synchronous completion. Returns the assistant's text."""
        # TODO: POST to /api/generate
        raise NotImplementedError
