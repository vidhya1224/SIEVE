"""Request and response models for the API."""

from typing import Literal

from pydantic import BaseModel, Field


class JDUploadRequest(BaseModel):
    jd_text: str
    recruiter_id: str


class ParsedJD(BaseModel):
    """Mirror of shared/schemas/jd_parsed.json"""

    role: str
    seniority: str
    archetype: str
    domain: str
    must_have_skills: list[dict]
    nice_to_have_skills: list[dict]
    summary: str


class SessionCreatedResponse(BaseModel):
    session_id: str
    jd_parsed: ParsedJD
    pool_size: int
    deck_size: int
    memory_insight: str | None = None


class SwipeRequest(BaseModel):
    candidate_id: str
    decision: Literal["pass", "maybe", "shortlist"]
    note: str | None = None


class SwipeResponse(BaseModel):
    swipe_id: int
    preferences_updated: list[str] = Field(default_factory=list)
