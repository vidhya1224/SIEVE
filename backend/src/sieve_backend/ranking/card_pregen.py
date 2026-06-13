"""Stage 6: Pre-generate per-card content (parallel LLM calls).

Spec ref: technical-spec.pdf Section 7.6.

For each of the top 30 candidates, generate:
  - "Why this fits" one-liner
  - Skill chip coloring (which skills match JD must/nice-have)
  - "Covers must-haves" summary
"""


async def pregenerate_cards(jd_parsed: dict, candidates: list[dict]) -> list[dict]:
    """Run 3 parallel LLM calls per candidate. Returns card dicts ready for SQLite."""
    # TODO: use asyncio.gather, respect Groq rate limits
    raise NotImplementedError
