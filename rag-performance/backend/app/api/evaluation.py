"""Performance evaluation API placeholders."""
from fastapi import APIRouter

router = APIRouter(tags=["evaluation"])


@router.post("/evaluation", status_code=501)
async def evaluate():
    """Run evaluation; implementation is deferred to a later phase."""
    return {"detail": "Performance evaluation is not implemented"}


@router.get("/evaluation/comparison", status_code=501)
async def comparison():
    """Return approach comparison; no fake scores are generated."""
    return {"detail": "Performance comparison is not implemented"}
