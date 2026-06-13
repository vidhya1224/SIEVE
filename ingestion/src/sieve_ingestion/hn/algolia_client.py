"""HN Algolia API client for Who-wants-to-be-hired threads.

Spec ref: technical-spec.pdf Section 6.3.
"""

import httpx


class HNAlgoliaClient:
    """Fetches monthly 'who wants to be hired' threads via the HN Algolia API."""

    BASE_URL = "https://hn.algolia.com/api/v1"

    async def find_monthly_threads(self, months: int = 12) -> list[dict]:
        """Return story IDs for the last N monthly 'who wants to be hired' threads."""
        # TODO: implement search_by_date
        raise NotImplementedError

    async def get_thread_comments(self, story_id: int) -> list[dict]:
        """Return all top-level comments in a thread."""
        # TODO: implement
        raise NotImplementedError
