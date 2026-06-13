"""Walk popular AI/SDE repos to discover candidates.

Strategy: for each seed repo, fetch top 100 contributors. For each contributor,
fetch their profile + top 20 repos + recent events.

Spec ref: technical-spec.pdf Section 6.2.
"""

SEED_REPOS_AI_ENG = [
    ("langchain-ai", "langchain"),
    ("ggml-org", "llama.cpp"),
    ("vllm-project", "vllm"),
    ("huggingface", "transformers"),
    ("stanfordnlp", "dspy"),
    ("run-llama", "llama_index"),
]

SEED_REPOS_SDE = [
    ("fastapi", "fastapi"),
    ("vercel", "next.js"),
    ("tokio-rs", "tokio"),
    ("django", "django"),
]


class ContributorWalker:
    """Walks contributors of seed repos to build a candidate handle list."""

    def __init__(self, client) -> None:
        self.client = client

    async def collect_handles(self, max_total: int = 2000) -> list[str]:
        """Walk all seed repos and return deduplicated handles."""
        # TODO: implement
        raise NotImplementedError
