"""Pydantic models for the candidate fingerprint.

Mirrors shared/schemas/candidate.json. Any change here must update the JSON schema too.
"""

from datetime import date
from typing import Literal

from pydantic import BaseModel


class Location(BaseModel):
    city: str | None = None
    country: str | None = None


class Contact(BaseModel):
    email: str | None = None
    github: str | None = None
    personal_site: str | None = None


class Identity(BaseModel):
    handle: str
    name: str | None = None
    location: Location = Location()
    years_experience: int = 0
    open_to_work: bool = False
    remote_ok: bool = False
    contact: Contact = Contact()


class CareerEntry(BaseModel):
    role: str
    company: str
    stage: str | None = None  # e.g., "yc_w22", "series_a", "public"
    size: int | None = None
    start: str  # ISO date or YYYY-MM
    end: str | None = None  # None = current


class EducationEntry(BaseModel):
    degree: str
    institution: str
    start: int | None = None
    end: int | None = None


class Repo(BaseModel):
    name: str
    stars: int
    language: str | None = None
    contributors: int = 1
    is_pinned: bool = False
    last_commit_days_ago: int | None = None
    description: str | None = None


class Skill(BaseModel):
    name: str
    years: float = 0.0
    evidence: str = ""


class WritingEntry(BaseModel):
    type: Literal["blog", "talk", "pr", "issue", "hn_post"]
    title: str
    url: str | None = None
    date: str | None = None
    engagement: int | None = None


class CodeSignal(BaseModel):
    total_commits_12mo: int = 0
    commit_growth_yoy: float = 1.0
    last_commit_days_ago: int | None = None
    monthly_commits: list[int] = []
    languages: dict[str, float] = {}
    total_stars_received: int = 0
    star_growth_yoy: float = 1.0


class CurrentRole(BaseModel):
    role: str | None = None
    company: str | None = None
    company_stage: str | None = None
    company_size_estimate: int | None = None
    since: str | None = None


class Fingerprint(BaseModel):
    """The canonical candidate representation. See docs/data-schema.md."""

    candidate_id: str
    identity: Identity
    current_role: CurrentRole = CurrentRole()
    career: list[CareerEntry] = []
    education: list[EducationEntry] = []
    code_signal: CodeSignal = CodeSignal()
    repos: list[Repo] = []
    skills: list[Skill] = []
    writing: list[WritingEntry] = []
    source: Literal["github", "hn", "github+hn"]
