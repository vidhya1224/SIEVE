"""Write candidate structured data to SQLite.

Spec ref: technical-spec.pdf Section 5.2 (SQLite tables).
"""

from sieve_ingestion.fingerprint.schema import Fingerprint


class SQLiteWriter:
    """Writes candidate fingerprints to SQLite tables."""

    def __init__(self, db_path: str = "./data/sieve.db") -> None:
        # TODO: initialize sqlite_utils.Database
        pass

    def ensure_schema(self) -> None:
        """Create tables if missing."""
        # TODO: candidates, candidate_repos, candidate_skills, candidate_career,
        #       candidate_writings, candidate_education
        raise NotImplementedError

    def write(self, fp: Fingerprint) -> None:
        """Write one candidate fingerprint to all its tables."""
        # TODO: implement
        raise NotImplementedError
