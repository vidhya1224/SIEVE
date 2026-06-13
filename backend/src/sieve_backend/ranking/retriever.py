"""Stage 2: Bi-encoder retrieval from Qdrant.

Spec ref: technical-spec.pdf Section 7.2.
"""


async def retrieve_top_200(jd_parsed: dict) -> list[dict]:
    """Embed the JD search text, query Qdrant, return top 200 candidates."""
    # TODO: implement
    raise NotImplementedError
