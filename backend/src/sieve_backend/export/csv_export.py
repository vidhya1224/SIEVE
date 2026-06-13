"""Generate CSV exports of session shortlists.

Spec ref: technical-spec.pdf Section 13.
"""

from typing import Literal


def export_session_csv(
    session_id: str,
    mode: Literal["shortlist", "shortlist_plus_maybe"] = "shortlist",
) -> bytes:
    """Generate a CSV file as bytes. See spec Section 13 for column list."""
    # TODO: implement
    raise NotImplementedError
