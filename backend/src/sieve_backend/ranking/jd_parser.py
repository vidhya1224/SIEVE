"""Stage 1: LLM decomposition of a JD into structured constraints.

Spec ref: technical-spec.pdf Section 7.1.
"""


async def decompose_jd(jd_text: str) -> dict:
    """Send JD to Groq Llama 70B, return structured ParsedJD."""
    # TODO: implement using sieve_backend.llm.groq_client + prompts/jd_decompose.txt
    raise NotImplementedError
