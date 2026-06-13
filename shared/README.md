# Shared

Contract layer between ingestion, backend, and frontend. JSON schemas live here.

Any change requires a three-way review:
- Backend lead (does the consumer side handle the change?)
- Frontend lead (does the rendering side handle the change?)
- Data engineer (does the producer side emit the new shape?)

## Files

| File | Owner of shape | Consumers |
|------|----------------|-----------|
| `schemas/candidate.json` | Data engineer writes; backend reads; frontend renders | All three |
| `schemas/jd_parsed.json` | Backend writes (LLM output) | Frontend |
| `schemas/card.json` | Backend writes; frontend reads | Two |

When changing any schema:

1. Update the JSON file here
2. Update [`docs/data-schema.md`](../docs/data-schema.md) (for `candidate.json`)
3. Update the Pydantic models in `ingestion/src/sieve_ingestion/fingerprint/schema.py`
4. Update the Pydantic models in `backend/src/sieve_backend/api/schemas.py`
5. Update the TypeScript types in `frontend/src/api/types.ts`
6. Bump the `$schema_version` field
