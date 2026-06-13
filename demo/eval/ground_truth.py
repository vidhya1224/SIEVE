"""Eval harness for measuring ranking quality against curated ground truth.

Spec ref: technical-spec.pdf Section 16.1.

Metrics:
  - Precision@5 (how many of system's top 5 are in our secret top 5)
  - NDCG@10 (normalized DCG of system's top 10 against our ranking)
  - Bottom-20 recall (how many of our bottom 20 are in system's bottom 20)

Run after every ranking change to catch regressions.
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
GROUND_TRUTH_PATH = HERE.parent / "expected_top_candidates.json"


def precision_at_k(system_ranking: list[str], expected_top: list[str], k: int = 5) -> float:
    if not system_ranking or not expected_top:
        return 0.0
    top_k = set(system_ranking[:k])
    return len(top_k & set(expected_top)) / k


def main():
    if not GROUND_TRUTH_PATH.exists():
        print("No ground truth found. Populate expected_top_candidates.json first.")
        sys.exit(1)

    with open(GROUND_TRUTH_PATH) as f:
        ground_truth = json.load(f)

    print("Eval harness — TODO: integrate with backend ranking API and compute metrics per JD")
    for jd_id, gt in ground_truth.items():
        if jd_id.startswith("$"):
            continue
        print(f"  {jd_id}: expected top {len(gt.get('top_5_handles', []))} candidates")


if __name__ == "__main__":
    main()
