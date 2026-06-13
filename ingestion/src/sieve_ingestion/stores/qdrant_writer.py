"""Write candidate vectors and payloads to Qdrant.

Spec ref: technical-spec.pdf Section 5.2 (Qdrant collection schema).
"""

from sieve_ingestion.fingerprint.schema import Fingerprint


class QdrantWriter:
    """Writes candidate embeddings + payloads to Qdrant collection 'candidates'."""

    COLLECTION_NAME = "candidates"
    VECTOR_DIM = 384

    def __init__(self, url: str = "http://localhost:6333") -> None:
        # TODO: initialize qdrant_client.QdrantClient
        pass

    def ensure_collection(self) -> None:
        """Create collection if missing."""
        # TODO: implement
        raise NotImplementedError

    def upsert(self, fp: Fingerprint, vector: list[float]) -> None:
        """Upsert one candidate."""
        # TODO: implement
        raise NotImplementedError

    def upsert_batch(self, items: list[tuple[Fingerprint, list[float]]]) -> None:
        """Batched upsert for full ingestion."""
        # TODO: implement
        raise NotImplementedError
