"""Layer A: per-session preference signals accumulated as the recruiter swipes.

Spec ref: technical-spec.pdf Section 9.1.
"""


def update_on_swipe(session_id: str, candidate: dict, decision: str) -> list[str]:
    """Update Layer A counts for this session. Return the signals that fired."""
    # TODO: extract signals, write counts to session_preferences table
    raise NotImplementedError


def preference_lift(session_id: str, signal: str) -> float:
    """Return lift in [-1.0, 1.0] for a signal in this session. 0.0 if < 3 data points."""
    # TODO: implement
    raise NotImplementedError


def adjust_fit_score(candidate: dict, session_id: str) -> float:
    """Adjustment to add to candidate.fit_score. Capped at +/- 0.3."""
    # TODO: implement
    raise NotImplementedError
