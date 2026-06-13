# API Contract

> Single source of truth for backend-frontend communication. Both implement this.

**Status:** STUB. Lock by end of Day 2.

## Conventions

- Base URL: `/api`
- All responses are JSON
- Error responses include `error_code` (machine-readable) and `human_message` (display-ready)
- All session IDs are server-generated UUIDs prefixed with `ses_`
- All candidate IDs are formatted as `<source>_<handle>` (e.g. `gh_sk_builds`)

## Endpoints

### `POST /api/jd`

Parse a JD, run the ranking pipeline, and create a session.

**Request:**
```json
{
  "jd_text": "string (required)",
  "recruiter_id": "string (required)"
}
```

**Response (200) — after 30-45 seconds:**
```json
{
  "session_id": "ses_xxx",
  "jd_parsed": { /* see shared/schemas/jd_parsed.json */ },
  "pool_size": 1847,
  "deck_size": 30,
  "memory_insight": "string | null"
}
```

### `GET /api/sessions/{session_id}`

Fetch session metadata.

### `GET /api/sessions/{session_id}/deck?offset=0&limit=10`

Fetch the next batch of cards.

**Response:**
```json
{
  "cards": [ /* array of Card; see shared/schemas/card.json */ ],
  "remaining": 17
}
```

### `POST /api/sessions/{session_id}/swipe`

Record a swipe decision.

**Request:**
```json
{
  "candidate_id": "gh_sk_builds",
  "decision": "shortlist | maybe | pass",
  "note": "string | null"
}
```

**Response (200):**
```json
{
  "swipe_id": 47,
  "preferences_updated": ["has_founding_eng_history", "oss_maintainer"]
}
```

### `POST /api/sessions/{session_id}/rerank`

Trigger memory-aware re-ranking using accumulated swipes.

### `POST /api/sessions/{session_id}/finish`

Aggregate Layer A → Layer B and finalize the session.

### `GET /api/sessions/{session_id}/export?mode=shortlist|shortlist_plus_maybe`

Download the session as CSV. See technical spec Section 13 for column list.

### `GET /api/candidates/{candidate_id}/profile`

Fetch a candidate's full profile for the deep dive screen.

### `GET /api/candidates/{candidate_id}/dossier`

Fetch (or generate on first request) the shareable dossier HTML.

### `GET /api/health`

Health check. Returns `{"status": "ok"}`.

## TODOs before Day 2

- [ ] Confirm error envelope format with frontend
- [ ] Decide on pagination shape (offset+limit vs cursor)
- [ ] Decide on session expiry (does it expire? after how long?)
- [ ] Add auth contract (POC has none, but document the gap)
- [ ] Generate TypeScript types from this contract (`api-types.ts`)
