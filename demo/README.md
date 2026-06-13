# Demo

Curated demo materials. Owner of this directory is responsible for:

- **Picking 5-8 strong demo JDs** that exercise the system well (variety of seniority, archetype, domain)
- **Building a ground-truth eval set** for each (top-5 expected candidates)
- **Recording a backup demo video** as insurance against day-of failures
- **Drafting slides** for the live demo on June 30

## What's where

```
jds/                          # Raw JD text files, one per demo scenario
expected_top_candidates.json  # Ground-truth eval set (handle by JD)
slides/                       # Demo deck (Keynote / Slides / PDF)
recordings/                   # Backup demo videos
eval/
  └── ground_truth.py         # Eval harness for measuring ranking quality
```

## Curating demo JDs

Good demo JDs:

- **Cover a range:** at least one AI eng, at least one SDE, at least one boundary case
- **Have non-trivial constraints:** "RAG in production" forces real evidence, not just keyword match
- **Hide failure modes:** include a JD that would trip a naive keyword matcher (so Sieve's behavioral signal shines)

Bad demo JDs:

- Generic "looking for great engineers" — Sieve can't differentiate, ranking is noisy
- Niche domain Sieve's corpus doesn't cover — embarrassing empty results

## Eval harness

`eval/ground_truth.py` measures Precision@5 and NDCG@10 against the curated top-5.

Run it after every ranking pipeline change:

```bash
cd demo && python eval/ground_truth.py
```

Target: Precision@5 >= 0.6, NDCG@10 >= 0.7. See technical spec Section 16.
