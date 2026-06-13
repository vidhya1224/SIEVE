"""Archetype-specific axis weights.

Spec ref: technical-spec.pdf Section 8.7.
"""

# Weights sum to 1.0 per archetype.
archetype_weights: dict[str, dict[str, float]] = {
    "ai_eng_yc_seed": {
        "tech_depth": 0.20,
        "role_level": 0.10,
        "trajectory": 0.25,
        "shipping": 0.25,
        "stage_fit": 0.15,
        "retention_risk": 0.05,
    },
    "sde_yc_seed": {
        "tech_depth": 0.20,
        "role_level": 0.10,
        "trajectory": 0.20,
        "shipping": 0.20,
        "stage_fit": 0.20,
        "retention_risk": 0.10,
    },
    "generic_senior": {
        "tech_depth": 0.30,
        "role_level": 0.20,
        "trajectory": 0.10,
        "shipping": 0.15,
        "stage_fit": 0.10,
        "retention_risk": 0.15,
    },
}


def weighted_average(scores: dict[str, float], archetype: str) -> float:
    """Combine the six axis scores using archetype-specific weights."""
    weights = archetype_weights.get(archetype, archetype_weights["generic_senior"])
    return sum(scores.get(axis, 0.0) * w for axis, w in weights.items())
