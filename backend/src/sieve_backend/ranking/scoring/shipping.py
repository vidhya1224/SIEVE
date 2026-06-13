"""Axis 4: Shipping signal.

JD-independent. Measures whether this person ships things people use.
Spec ref: technical-spec.pdf Section 8.4.
"""


def shipping_score(candidate: dict) -> float:
    """Return a score in [0.0, 1.0]."""
    # TODO: implement
    # Inputs: repos with >50 stars, repos with >200 stars, public deployments
    # Logistic curve over star counts and project counts; saturates past 3 strong projects
    raise NotImplementedError
