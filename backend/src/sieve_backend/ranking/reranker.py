"""Stage 3: Cross-encoder rerank of top 200 -> top 50.

Spec ref: technical-spec.pdf Section 7.3.
"""


async def rerank_to_top_50(jd_search_text: str, candidates: list[dict]) -> list[dict]:
    """Score each (jd, candidate) pair with bge-reranker-base, keep top 50."""
    # TODO: implement
    raise NotImplementedError
