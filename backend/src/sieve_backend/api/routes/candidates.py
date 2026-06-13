"""Candidate profile and dossier endpoints."""

from fastapi import APIRouter

router = APIRouter(prefix="/api/candidates", tags=["candidates"])


@router.get("/{candidate_id}/profile")
async def get_profile(candidate_id: str) -> dict:
    """Full candidate profile for the deep dive screen."""
    raise NotImplementedError


@router.get("/{candidate_id}/dossier")
async def get_dossier(candidate_id: str) -> dict:
    """Auto-generated shareable dossier (HTML). Generated lazily on first request."""
    raise NotImplementedError
