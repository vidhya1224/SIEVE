"""Axis 1: Tech depth.

Measures how deeply the candidate knows the JD's required tech.
Spec ref: technical-spec.pdf Section 8.1.
"""


def tech_depth_score(candidate: dict, jd: dict) -> float:
    """Return a score in [0.0, 1.0]."""
    # TODO: implement per spec formula
    # Inputs: years per must-have skill, OSS contributions, public projects
    # Formula: per must-have, 0.6 * years_score + 0.4 * evidence_score, then mean
    raise NotImplementedError
