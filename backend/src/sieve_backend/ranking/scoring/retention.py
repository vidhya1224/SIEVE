"""Axis 6: Retention risk.

JD-independent. Inverse of risk: higher = more likely to stay.
Spec ref: technical-spec.pdf Section 8.6.
"""


def retention_risk_score(candidate: dict) -> float:
    """Return a score in [0.0, 1.0]. Higher = lower flight risk."""
    # TODO: implement per spec formula
    # Inputs: average tenure, job-hopping pattern
    raise NotImplementedError
