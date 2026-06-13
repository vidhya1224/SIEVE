"""Axis 3: Trajectory.

JD-independent. Measures whether the candidate is accelerating or plateauing.
Spec ref: technical-spec.pdf Section 8.3.
"""


def trajectory_score(candidate: dict) -> float:
    """Return a score in [0.0, 1.0]."""
    # TODO: implement per spec formula
    # Inputs: commit_growth_yoy, star_growth_yoy, last_commit_days_ago
    # Formula: 0.5 * growth + 0.3 * recency + 0.2 * star_growth
    # Dormant (last commit > 365d) returns 0.0
    raise NotImplementedError
