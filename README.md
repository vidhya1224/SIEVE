# Sieve

> An AI-powered recruiter that intelligently ranks candidates for AI Engineer and SDE roles at YC seed-stage startups.

Sieve reads job descriptions deeply, mines behavioral signals from GitHub and HN, scores candidates along six axes, and presents a Tinder-style swipe deck that learns the recruiter's taste as they swipe.

---

## What makes Sieve different

Most candidate-ranking tools filter on resume keywords and credentials. Sieve looks past resumes:

- **Behavioral signals** — commit cadence, OSS contributions, conference talks, public writing, project trajectory. The signal that actually predicts whether someone can ship.
- **Six honest axes** — not a single fit number. Tech depth, role level, trajectory, shipping signal, stage fit, retention risk. Each axis has explicit evidence; weaknesses are surfaced, not hidden.
- **Memory that compounds** — every swipe teaches the system. Per-session preferences refine the current deck; per-recruiter preferences accumulate across sessions into a taste profile.
- **A swipe deck that learns** — recruiters review 30 cards in 8 minutes via a press-and-hold gesture. Tap for full validation profile. The card is the entire interactive surface.

For the full design rationale, see [`docs/technical-spec.pdf`](docs/technical-spec.pdf).

---

## Quick start

Prerequisites: Python 3.11+, Node 20+, Docker, Make.

```bash
git clone https://github.com/vidhya1224/SIEVE.git
cd sieve
cp .env.example .env   # fill in GROQ_API_KEY and GITHUB_TOKEN
make setup             # install Python + Node dependencies
make dev               # bring up Qdrant, backend, and frontend
```

After `make dev`:

- Backend: <http://localhost:8000> (docs at `/docs`)
- Frontend: <http://localhost:5173>
- Qdrant: <http://localhost:6333/dashboard>

If onboarding takes more than 15 minutes, something is wrong — flag it on the team channel.

---

## Project layout

```
sieve/
├── docs/         Living docs. Start with technical-spec.pdf and api-contract.md.
├── ingestion/    Candidate data pipeline. Scrapes GitHub + HN, builds fingerprints.
├── backend/      FastAPI ranking pipeline, memory layer, export, dossier generation.
├── frontend/     React swipe deck, deep dive, session summary. Mocks live here too.
├── shared/       JSON schemas shared across components. The contract layer.
└── demo/         Curated JDs, eval set, demo slides and recordings.
```

Each top-level directory has its own `README.md` explaining what lives there and how to work in it.

---

## Architecture

```
                       OFFLINE / PERIODIC (every few days)

   GitHub API ─┐
   HN Algolia ─┼─► ingestion ─► fingerprints ─► embed ─► Qdrant + SQLite
   Personal   ─┘                                          (candidate index)
   sites


                       ONLINE / PER JD SESSION

   Recruiter ──► Frontend ──HTTP──► Backend
                                       │
                                       ▼
                         ┌─────────────────────────────┐
                         │  Ranking Pipeline           │
                         │                             │
                         │  1. JD decompose ────► Groq Llama 70B
                         │  2. Bi-encoder ──────► Qdrant (top 200)
                         │  3. Cross-encoder ───► bge-reranker (top 50)
                         │  4. Score 6 axes ────► Python (deterministic)
                         │  5. LLM rerank ──────► Groq Llama 70B (top 30)
                         │  6. Pre-generate ────► Groq Llama 70B (cards)
                         │                             │
                         └─────────────┬───────────────┘
                                       ▼
                            SQLite session table
                            (cards ready for swipe deck;
                             frontend reads from here)

                       MEMORY LAYER

   On every swipe ─► update Layer A (per-session signals)
   On "Refresh"   ─► re-rank using accumulated Layer A
   On session end ─► aggregate Layer A → Layer B (per-recruiter taste)
```

Key design choices:

- **Pre-generation, not real-time.** All LLM work happens upfront when a JD is uploaded (~40 seconds). After that, the swipe runtime is a pure DB read — sub-50ms per card.
- **Six-stage ranking, not one.** Bi-encoder for recall, cross-encoder for precision, deterministic scoring for explainability, LLM reranker for holistic judgment. Each stage exists for a reason.
- **Memory is scoped tightly.** Layer A queries fire only on swipe and refresh. Layer B is one short string injected into the LLM prompt. No per-candidate memory lookups during ranking.
- **The frontend leads with mocks.** During Weeks 1-2, the frontend develops against MSW handlers in `frontend/src/mocks/`. This decouples teams; backend can be late without blocking frontend work.

Full architecture detail in [`docs/technical-spec.pdf`](docs/technical-spec.pdf) Section 3.

---

## Tech stack

| Layer | Choice | Why |
|-------|--------|-----|
| **Embeddings** | `bge-small-en-v1.5` | 384-dim, ~130MB, runs on CPU, top of MTEB at its size class |
| **Cross-encoder** | `bge-reranker-base` | Best free reranker; CPU-runnable for top-50 |
| **LLM (cloud)** | Groq + Llama 3.1 70B | Best free tier, sub-2s inference, generous rate limit |
| **LLM (fallback)** | Ollama + Qwen 2.5 7B | Runs locally; covers Groq outages and offline dev |
| **Vector DB** | Qdrant | Open-source, self-hosted, fast, metadata filters |
| **Relational DB** | SQLite | Zero-config, embedded, sufficient for POC scale |
| **Backend** | FastAPI | Async-first, fast, good DX, Pydantic native |
| **Frontend** | React 18 + Vite | Familiar, fast HMR, type-safe |
| **State** | Zustand | Lightweight; no Redux boilerplate |
| **Animation** | Framer Motion | Best-in-class drag/gesture handling |
| **Styling** | Tailwind CSS | Fast iteration, design-system friendly |
| **API mocking** | MSW (Mock Service Worker) | Frontend develops independent of backend |
| **GitHub** | REST API v3 (5K req/hr) | Cleanest path for OSS contributor mining |
| **HN** | Algolia Search API | Free, fast, covers all monthly threads |
| **Deployment (POC)** | Local + Docker Compose | Simplest for demo; Render free tier as optional cloud target |

**Everything is open-source or free-tier. No paid dependencies anywhere in the critical path.**

---

## How the team works

### Branch model

Trunk-based development with short-lived feature branches.

- Branch naming: `<owner-domain>/<feature>` — e.g. `backend/jd-parser`, `frontend/swipe-deck`
- Merge to `main` daily; pull `main` into your branch daily
- PRs require one reviewer (`.github/CODEOWNERS` handles auto-routing)
- CI is path-filtered: a frontend PR doesn't wait for backend tests
- `main` is protected: PR + 1 approval + passing CI required

### Domain ownership

| Domain | Who | What |
|--------|-----|------|
| `ingestion/` | Data engineer | Scrape GitHub + HN, build candidate fingerprints, populate Qdrant + SQLite |
| `backend/` | Backend lead | Ranking pipeline, memory layer, API, export, dossier generation |
| `frontend/` | Frontend lead | All four screens, hold-overlay interaction, mock layer |
| `demo/` | Demo owner | Curated JDs, ground-truth eval set, slides, backup recording |
| `shared/` | Three-way (backend + frontend + data) | JSON schemas; changes are coordinated conversations |
| `docs/` | Backend lead (api-contract.md is co-owned with frontend) | Living docs |

### Critical sync points

| When | What to lock |
|------|--------------|
| End of Day 2 | API contract in `docs/api-contract.md` |
| End of Week 1 | Mock data review: validate `shared/schemas/candidate.json` against real data |
| Mid Week 2 | First end-to-end thin slice: one JD → one card on frontend |
| End of Week 2 | Frontend switches from MSW mocks to real backend |
| End of Week 3 | Feature freeze — anything not working gets cut |

---

## Where to learn more

- [`docs/technical-spec.pdf`](docs/technical-spec.pdf) — full design document (60 pages, all 19 sections)
- [`docs/api-contract.md`](docs/api-contract.md) — endpoint definitions (single source of truth for backend/frontend contract)
- [`docs/data-schema.md`](docs/data-schema.md) — candidate fingerprint shape
- [`docs/decisions/`](docs/decisions/) — Architecture Decision Records (ADRs) for non-obvious choices

Each domain has its own README with domain-specific guidance:

- [`ingestion/README.md`](ingestion/README.md)
- [`backend/README.md`](backend/README.md)
- [`frontend/README.md`](frontend/README.md)
- [`shared/README.md`](shared/README.md)
- [`demo/README.md`](demo/README.md)

---

## Commands cheat sheet

```bash
make setup        # install Python + Node deps for all components
make dev          # start Qdrant + backend + frontend
make backend      # start backend only (port 8000)
make frontend     # start frontend only (port 5173)
make qdrant       # start Qdrant only (port 6333)
make test         # run all tests
make ingest       # run candidate ingestion pipeline
make clean        # remove generated files and caches
```

---

## License & status

- **Status:** POC (pre-build alignment draft)
- **Deadline:** June 30, 2026
- **License:** Internal hackathon project (not for redistribution)

For questions, ping the team channel.
