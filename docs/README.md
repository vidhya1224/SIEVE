# Docs

Living documentation for Sieve. Start here:

| File | Purpose |
|------|---------|
| `technical-spec.pdf` | Full 60-page design document (all 19 sections). |
| `api-contract.md` | Single source of truth for backend endpoints. Frontend and backend both implement this. |
| `data-schema.md` | Candidate fingerprint structure. Ingestion writes it, backend reads it, frontend renders it. |
| `decisions/` | Architecture Decision Records (ADRs) explaining non-obvious choices. |

## When to update what

- **API change** → update `api-contract.md` *before* implementing. Both frontend and backend should review.
- **Schema change** → update `data-schema.md` *and* `shared/schemas/*.json` in the same PR. Three-way review (backend + frontend + data).
- **Non-obvious technical decision** → add a new ADR in `decisions/` following the template.

## Where the PDF comes from

The PDF is rendered from the same markdown source. Don't edit the PDF directly — update the technical-spec source and re-render. (Build instructions live in the repo wiki.)
