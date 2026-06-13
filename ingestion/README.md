# Ingestion

Builds the candidate index by scraping GitHub and HN, constructing per-candidate fingerprints, embedding them, and writing to Qdrant + SQLite.

**Owner:** Data engineer
**Critical path:** Yes (Week 1)
**Target:** ~2,000 candidate fingerprints indexed by end of Week 1

## What's where

```
src/sieve_ingestion/
├── cli.py                  # entry point: `python -m sieve_ingestion.cli ...`
├── github/
│   ├── client.py           # GitHub REST API wrapper with auth + rate limits
│   └── walker.py           # contributor-walk strategy from seed repos
├── hn/
│   └── algolia_client.py   # HN Who-wants-to-be-hired thread scraper
├── fingerprint/
│   ├── schema.py           # Pydantic models matching shared/schemas/candidate.json
│   ├── builder.py          # turns raw GitHub + HN data into a fingerprint
│   └── embedder.py         # bge-small-en-v1.5 embeddings
└── stores/
    ├── qdrant_writer.py    # vector writes
    └── sqlite_writer.py    # structured writes
```

## Running

```bash
# Smoke test with 100 GitHub profiles
python -m sieve_ingestion.cli github --limit 100

# Full ingestion (~2 hours)
python -m sieve_ingestion.cli all

# HN only
python -m sieve_ingestion.cli hn --months 12
```

## Architecture

See the technical spec Section 6. Key points:

- **Walker strategy:** seed from contributors of popular AI/SDE repos (LangChain, vLLM, dspy, FastAPI, etc.) — gets the right population without searching blindly
- **Rate limits:** 5,000 req/hr authenticated. Use a personal access token. Async client with semaphore concurrency 8.
- **Cache everything:** save raw API responses to `data/github_raw/` so re-runs don't re-fetch.
- **Filter early:** drop candidates with < 5 public repos or > 18 months dormant.

## Schema responsibility

This component **writes** to:

- Qdrant collection `candidates` (vector + small payload)
- SQLite tables `candidates`, `candidate_repos`, `candidate_skills`, `candidate_career`, `candidate_writings`, `candidate_education`

The full schema is in [`shared/schemas/candidate.json`](../shared/schemas/candidate.json) and [`docs/data-schema.md`](../docs/data-schema.md). Any change to the fingerprint shape requires three-way review with backend and frontend.
