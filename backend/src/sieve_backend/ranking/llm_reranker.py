"""Stage 5: LLM-based holistic rerank of top 50 -> top 30.

Spec ref: technical-spec.pdf Section 7.5.
"""


async def llm_rerank(
    jd_parsed: dict,
    candidates: list[dict],
    recruiter_preferences: dict | None = None,
) -> list[str]:
    """Returns ordered list of candidate IDs (top 30)."""
    # TODO: implement using groq + prompts/llm_rerank.txt
    raise NotImplementedError
