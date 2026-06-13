# ADR 001 — Monorepo over multi-repo

**Status:** Accepted
**Date:** 2026-06-08

## Context

Five-person team, 22-day timeline, four distinct work streams (ingestion, backend, frontend, demo). We need a repo layout that keeps people unblocked but maintains contracts between components.

## Decision

Single monorepo with four top-level domains plus a `shared/` contract layer.

## Rationale

Multi-repo would create:

- Version drift between API client and backend; every cross-cutting change becomes a coordinated two-PR dance
- CI/CD complexity multiplied per repo
- Setup ritual that wastes hours per teammate
- Schema changes requiring version bumps across 3+ repos

Monorepo with disciplined folder boundaries plus CODEOWNERS gives us:

- Isolation (one folder per owner)
- Visibility (grep across the whole project)
- Atomic cross-cutting changes (one PR, one review cycle)
- Path-filtered CI (frontend PR doesn't wait for backend tests)

## Consequences

- We rely on CODEOWNERS for review routing — must be kept up to date
- Schema changes in `shared/` require three-way review, slowing those (correctly)
- Cannot publish components as independent packages without future restructuring
- Acceptable tradeoff for a 22-day POC
