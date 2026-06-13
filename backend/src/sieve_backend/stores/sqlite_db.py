"""SQLite database access for sessions, cards, swipes, and memory."""


class SQLiteDB:
    """Wrapper around sqlite_utils.Database with the schema from spec Section 5.2."""

    def __init__(self) -> None:
        # TODO: initialize, ensure schema
        pass

    def ensure_schema(self) -> None:
        """Create all tables if missing."""
        # TODO: candidates, sessions, session_cards, swipes,
        #       session_preferences, recruiter_preferences, etc.
        raise NotImplementedError
