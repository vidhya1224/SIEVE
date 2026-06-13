"""Axis 2: Role level.

Measures whether the candidate is at the seniority the JD is hiring for.
Spec ref: technical-spec.pdf Section 8.2.
"""


def role_level_score(candidate: dict, jd: dict) -> float:
    """Return a score in [0.0, 1.0]."""
    # TODO: implement
    # Inputs: years_experience, highest title held, tenure at senior+ roles
    # Penalty for over-experience (15y veteran for a mid role)
    raise NotImplementedError
