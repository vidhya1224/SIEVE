"""Build a candidate Fingerprint from raw GitHub + HN data.

Spec ref: technical-spec.pdf Section 6.4.
"""

from sieve_ingestion.fingerprint.schema import Fingerprint


class FingerprintBuilder:
    """Turns raw scraped data into a canonical Fingerprint."""

    def from_github(self, profile: dict, repos: list[dict], events: list[dict]) -> Fingerprint:
        """Build a fingerprint from GitHub data alone."""
        # TODO: implement
        raise NotImplementedError

    def from_hn(self, comment: dict, parsed: dict) -> Fingerprint:
        """Build a fingerprint from an HN Who-wants-to-be-hired comment."""
        # TODO: implement
        raise NotImplementedError

    def merge(self, github_fp: Fingerprint, hn_fp: Fingerprint) -> Fingerprint:
        """Reconcile and merge GitHub + HN fingerprints for the same person."""
        # TODO: implement matching heuristic (email, linked github URL, etc.)
        raise NotImplementedError
