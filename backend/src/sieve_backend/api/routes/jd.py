"""JD upload and session creation endpoints."""

from fastapi import APIRouter

from sieve_backend.api.schemas import JDUploadRequest, SessionCreatedResponse

router = APIRouter(prefix="/api", tags=["jd"])


@router.post("/jd", response_model=SessionCreatedResponse)
async def upload_jd(request: JDUploadRequest) -> SessionCreatedResponse:
    """
    Parse JD, run full ranking pipeline, create session, return summary.

    Pipeline (see spec Section 7):
      1. JD decompose      -> ranking.jd_parser
      2. Bi-encoder        -> ranking.retriever
      3. Cross-encoder     -> ranking.reranker
      4. Multi-axis score  -> ranking.scoring
      5. LLM rerank        -> ranking.llm_reranker
      6. Card pre-generate -> ranking.card_pregen
    """
    # TODO: orchestrate the 6 stages
    raise NotImplementedError("Implement in Week 2")
