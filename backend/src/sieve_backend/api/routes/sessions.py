"""Session lifecycle endpoints: deck, swipe, rerank, finish, export."""

from fastapi import APIRouter, Query

from sieve_backend.api.schemas import SwipeRequest, SwipeResponse

router = APIRouter(prefix="/api/sessions", tags=["sessions"])


@router.get("/{session_id}")
async def get_session(session_id: str) -> dict:
    """Get session metadata."""
    raise NotImplementedError


@router.get("/{session_id}/deck")
async def get_deck(
    session_id: str,
    offset: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=30),
) -> dict:
    """Get next batch of cards from the pre-generated deck."""
    raise NotImplementedError


@router.post("/{session_id}/swipe", response_model=SwipeResponse)
async def swipe(session_id: str, request: SwipeRequest) -> SwipeResponse:
    """Record a swipe and update Layer A preferences."""
    raise NotImplementedError


@router.post("/{session_id}/rerank")
async def rerank(session_id: str) -> dict:
    """Re-rank the remaining deck using accumulated Layer A preferences."""
    raise NotImplementedError


@router.post("/{session_id}/finish")
async def finish(session_id: str) -> dict:
    """Finalize the session. Aggregates Layer A into Layer B."""
    raise NotImplementedError


@router.get("/{session_id}/export")
async def export_csv(
    session_id: str,
    mode: str = Query("shortlist", regex="^(shortlist|shortlist_plus_maybe)$"),
) -> dict:
    """Export the session as CSV. See spec Section 13 for column list."""
    raise NotImplementedError
