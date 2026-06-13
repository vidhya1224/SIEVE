# Backend

FastAPI service that exposes the ranking pipeline, memory layer, exports, and dossier generation.

**Owner:** Backend lead (with Newbie #1 owning `ranking/scoring/`)
**Critical path:** Yes (Weeks 2-3)

## What's where

```
src/sieve_backend/
├── settings.py            # Pydantic settings (loads from .env)
├── api/
│   ├── main.py            # FastAPI app + middleware
│   ├── schemas.py         # request/response models
│   └── routes/            # one router per resource
├── ranking/               # the six-stage ranking pipeline
│   ├── jd_parser.py       # Stage 1: LLM JD decomposition
│   ├── retriever.py       # Stage 2: bi-encoder retrieval
│   ├── reranker.py        # Stage 3: cross-encoder rerank
│   ├── scoring/           # Stage 4: 6 deterministic axes (Newbie #1's home)
│   ├── llm_reranker.py    # Stage 5: holistic LLM rerank
│   └── card_pregen.py     # Stage 6: pre-generate card content
├── memory/
│   ├── signals.py         # the ~25 behavioral signals we extract
│   ├── layer_a.py         # per-session preferences
│   └── layer_b.py         # per-recruiter accumulated preferences
├── llm/
│   ├── groq_client.py     # primary LLM backend
│   ├── ollama_client.py   # local fallback
│   └── prompts/           # all LLM prompt templates
├── export/                # CSV generation
├── dossier/               # auto-generated candidate dossiers (HTML)
└── stores/                # Qdrant + SQLite readers
```

## Running

```bash
make backend                # uvicorn with --reload on port 8000
# or:
uvicorn sieve_backend.api.main:app --reload --port 8000
```

Browse to <http://localhost:8000/docs> for the Swagger UI.

## Architecture

See technical spec Sections 7 (pipeline), 8 (scoring axes), 9 (memory), 10 (API).

The critical insight: **all expensive work happens at JD-upload time.** Bi-encoder retrieval, cross-encoder rerank, multi-axis scoring, LLM rerank, and card pre-generation all run in the `POST /api/jd` request (~40 seconds). After that, the swipe deck is a pure SQLite read — sub-50ms per card.

## Where to start

| If you're working on... | Read first |
|--|--|
| The scoring axes | Spec Section 8, then `ranking/scoring/<axis>.py` |
| LLM prompts | Spec Section 7, then `llm/prompts/` |
| Memory | Spec Section 9, then `memory/signals.py` |
| API endpoints | `docs/api-contract.md`, then `api/routes/` |
| CSV export | Spec Section 13, then `export/csv_export.py` |

## Tests

```bash
make test
# or just the backend slice:
cd backend && pytest -q
```
