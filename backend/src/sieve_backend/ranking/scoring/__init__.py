"""Multi-axis deterministic scoring.

Spec ref: technical-spec.pdf Section 8.

One module per axis. All functions are pure: (candidate, jd) -> float in [0.0, 1.0].
"""

from sieve_backend.ranking.scoring.tech_depth import tech_depth_score
from sieve_backend.ranking.scoring.role_level import role_level_score
from sieve_backend.ranking.scoring.trajectory import trajectory_score
from sieve_backend.ranking.scoring.shipping import shipping_score
from sieve_backend.ranking.scoring.stage_fit import stage_fit_score
from sieve_backend.ranking.scoring.retention import retention_risk_score
from sieve_backend.ranking.scoring.weights import archetype_weights, weighted_average

__all__ = [
    "tech_depth_score",
    "role_level_score",
    "trajectory_score",
    "shipping_score",
    "stage_fit_score",
    "retention_risk_score",
    "archetype_weights",
    "weighted_average",
]
