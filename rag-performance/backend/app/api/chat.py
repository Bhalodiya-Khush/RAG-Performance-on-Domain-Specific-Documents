"""Question-answering API placeholders."""
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(tags=["chat"])


class ChatRequest(BaseModel):
    question: str
    domain: str | None = None
    approach: str | None = None


@router.post("/chat", status_code=501)
async def chat(request: ChatRequest):
    """Answer a question; implementations are added in later phases."""
    return {"detail": "Question answering is not implemented"}


@router.get("/approaches", status_code=501)
async def approaches():
    """List approaches; placeholder until domain implementations are connected."""
    return {"detail": "Approach selection is not implemented"}


@router.get("/domains", status_code=501)
async def domains():
    """List supported domains; placeholder until routing is connected."""
    return {"detail": "Domain selection is not implemented"}
