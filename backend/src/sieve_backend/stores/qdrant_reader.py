"""Read candidate vectors from Qdrant."""


class QdrantReader:
    """Async client for vector retrieval."""

    def __init__(self) -> None:
        # TODO: initialize from settings
        pass

    async def search(self, query_vector: list[float], top_k: int = 200) -> list[dict]:
        """Return top_k candidates by cosine similarity."""
        # TODO: implement, with metadata filter on min years_experience
        raise NotImplementedError
