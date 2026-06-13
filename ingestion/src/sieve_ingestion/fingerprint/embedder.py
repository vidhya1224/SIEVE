"""Generate bge-small-en-v1.5 embeddings for candidate fingerprints.

Spec ref: technical-spec.pdf Section 6.5.
"""

from sieve_ingestion.fingerprint.schema import Fingerprint


class Embedder:
    """Generates 384-dim embeddings using bge-small-en-v1.5."""

    MODEL_NAME = "BAAI/bge-small-en-v1.5"

    def __init__(self) -> None:
        # TODO: load SentenceTransformer model lazily
        self._model = None

    def embedding_text(self, fp: Fingerprint) -> str:
        """Generate the canonical 150-200 word summary that gets embedded."""
        # TODO: implement format from spec Section 6.5
        raise NotImplementedError

    def embed(self, fp: Fingerprint) -> list[float]:
        """Return the 384-dim embedding vector."""
        # TODO: implement
        raise NotImplementedError

    def embed_batch(self, fps: list[Fingerprint]) -> list[list[float]]:
        """Batch embed for throughput. Recommended for full ingestion."""
        # TODO: implement
        raise NotImplementedError
