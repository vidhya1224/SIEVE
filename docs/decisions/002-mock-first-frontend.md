# ADR 002 — Frontend develops against mocks first

**Status:** Accepted
**Date:** 2026-06-08

## Context

Backend is the longest critical path (data ingestion → ranking → API). Frontend can't develop against a non-existent backend. Sequential dependency would lose us a week.

## Decision

Frontend implements MSW (Mock Service Worker) handlers in `frontend/src/mocks/` that match `docs/api-contract.md`. Frontend develops against mocks for Weeks 1-2 and switches to the real backend end of Week 2.

## Rationale

- Decouples frontend and backend in the critical Week 1-2 phase
- Forces the API contract to be locked early (Day 2)
- Surfaces contract mismatches at switchover (Week 2), not at integration (Week 4)
- MSW is industry-standard for this pattern and well-supported in Vite

## Consequences

- API contract must be locked by Day 2; cannot drift after that
- Switchover Week 2 reserves a full day for integration bugs
- Frontend tests can run against mocks indefinitely (no backend required in CI)
- Mock fixtures must be representative — sparse fixtures hide real bugs
