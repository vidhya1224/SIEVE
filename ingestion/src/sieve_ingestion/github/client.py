"""GitHub REST API client with auth + rate limit handling.

Spec ref: technical-spec.pdf Section 6.2.
"""

import os
from typing import Any

import httpx


class GitHubClient:
    """Thin async wrapper around the GitHub REST API v3.

    Handles authentication, rate-limit detection, and basic retries.
    Does NOT implement caching — that lives at the caller layer.
    """

    BASE_URL = "https://api.github.com"

    def __init__(self, token: str | None = None) -> None:
        self.token = token or os.environ["GITHUB_TOKEN"]
        # TODO: configure httpx.AsyncClient with timeout, headers, retries

    async def get_user(self, username: str) -> dict[str, Any]:
        """GET /users/{username}"""
        # TODO: implement
        raise NotImplementedError

    async def get_user_repos(self, username: str, sort: str = "stars") -> list[dict[str, Any]]:
        """GET /users/{username}/repos?sort=stars"""
        # TODO: implement
        raise NotImplementedError

    async def get_repo_contributors(self, owner: str, repo: str) -> list[dict[str, Any]]:
        """GET /repos/{owner}/{repo}/contributors"""
        # TODO: implement
        raise NotImplementedError

    async def get_user_events(self, username: str) -> list[dict[str, Any]]:
        """GET /users/{username}/events/public — used for commit trajectory."""
        # TODO: implement
        raise NotImplementedError
