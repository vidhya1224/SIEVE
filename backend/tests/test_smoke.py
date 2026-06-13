"""Smoke tests so CI has something to run."""

from fastapi.testclient import TestClient

from sieve_backend.api.main import app

client = TestClient(app)


def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_imports():
    import sieve_backend  # noqa: F401
    from sieve_backend.ranking import scoring  # noqa: F401
    from sieve_backend.memory import layer_a, layer_b, signals  # noqa: F401
