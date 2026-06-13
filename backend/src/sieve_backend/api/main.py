"""FastAPI application entry point.

Run with: uvicorn sieve_backend.api.main:app --reload --port 8000
"""

import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from sieve_backend.settings import settings
from sieve_backend.api.routes import candidates, jd, sessions

logging.basicConfig(level=settings.log_level)
logger = logging.getLogger(__name__)


app = FastAPI(
    title="Sieve API",
    description="Backend for the Sieve AI recruiter",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in settings.cors_origins.split(",")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(jd.router)
app.include_router(sessions.router)
app.include_router(candidates.router)


@app.get("/api/health", tags=["health"])
def health() -> dict[str, str]:
    """Liveness probe."""
    return {"status": "ok", "service": "sieve-backend"}


@app.on_event("startup")
def on_startup() -> None:
    logger.info("Sieve backend starting up...")
    # TODO: warm up the embedding model, validate Qdrant connection, etc.


@app.on_event("shutdown")
def on_shutdown() -> None:
    logger.info("Sieve backend shutting down.")
