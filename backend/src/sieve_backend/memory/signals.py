"""The behavioral signals used by the memory layer.

Spec ref: technical-spec.pdf Section 9.1.

All signals are binary (the candidate either has the trait or doesn't).
Demographic signals are deliberately excluded.
"""

from typing import Callable

# Signal name -> extractor function (candidate dict -> bool)
SIGNALS: dict[str, Callable[[dict], bool]] = {
    # TODO: implement all ~25 signals from the spec
    # Examples:
    "has_founding_eng_history": lambda c: False,  # implement: check for "engineer #1-5" in career
    "dominant_python": lambda c: False,           # implement: Python >= 50% of languages
    "oss_maintainer": lambda c: False,            # implement: any repo > 200 stars
    "recent_conf_speaker": lambda c: False,       # implement: talk in last 12mo
    "phd": lambda c: False,                       # implement: career or education includes "PhD"
    "ex_faang": lambda c: False,                  # implement
    "prior_yc": lambda c: False,                  # implement
    "tenure_short": lambda c: False,              # implement: avg tenure < 18mo
    # ... more
}


def extract(candidate: dict) -> set[str]:
    """Return the set of signal names this candidate matches."""
    return {name for name, fn in SIGNALS.items() if fn(candidate)}
