# Data Schema

The candidate fingerprint is the canonical data structure. Ingestion writes it; backend reads it; frontend renders it. Changes require three-way review.

See [`shared/schemas/candidate.json`](../shared/schemas/candidate.json) for the JSON schema definition.

## Top-level fields

| Field | Type | Notes |
|-------|------|-------|
| `candidate_id` | string | Format: `<source>_<handle>` |
| `identity` | object | Name, handle, location, experience, contact |
| `current_role` | object | Role, company, stage |
| `career` | array | Past positions, most recent first |
| `education` | array | Degrees with institution and dates |
| `code_signal` | object | Commit cadence, language footprint, trajectory |
| `repos` | array | Top repositories with stars, language, last commit |
| `skills` | array | Skill name, years of experience, evidence string |
| `writing` | array | Blog posts, talks, OSS PRs |
| `source` | string | `github` \| `hn` \| `github+hn` |

See technical spec Section 6.4 for the full shape with an example.

## Source-specific notes

- **GitHub source** — `repos`, `code_signal`, languages are reliable. `current_role` and `career` are best-effort (parsed from bio + most recent activity).
- **HN source** — `current_role`, `location`, `open_to_work` are reliable (self-stated). `repos` and `code_signal` are sparse unless linked GitHub is also indexed.
- **github+hn (merged)** — best signal. Identity reconciliation handled in `ingestion/src/sieve_ingestion/fingerprint/builder.py`.

## Update protocol

1. Open an issue describing the schema change and why
2. Update `shared/schemas/candidate.json`
3. Update this doc
4. Update ingestion's fingerprint builder
5. Update backend's reader
6. Update frontend's TypeScript types (if exposed)
7. Three-way review on the PR
