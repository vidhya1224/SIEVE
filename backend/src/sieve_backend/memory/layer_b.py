"""Layer B: per-recruiter long-term preferences aggregated across sessions.

Spec ref: technical-spec.pdf Section 9.2.
"""


def aggregate_session_to_recruiter(session_id: str, recruiter_id: str) -> None:
    """Aggregate Layer A signals from this session into Layer B."""
    # TODO: implement
    raise NotImplementedError


def get_preferences_for_archetype(recruiter_id: str, archetype: str) -> dict[str, float]:
    """Return signal -> lift weight for this recruiter+archetype. Empty on cold start."""
    # TODO: implement
    raise NotImplementedError


def render_for_llm_prompt(preferences: dict[str, float]) -> str:
    """Render preferences as a short string for injection into the LLM reranker prompt."""
    # TODO: format like "prefers X (+0.6, n=18)\navoids Y (-0.3, n=15)"
    raise NotImplementedError
