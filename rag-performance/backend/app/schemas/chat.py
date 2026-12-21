"""Chat schemas."""
from pydantic import BaseModel


class ChatResponse(BaseModel):
    """Response shape for future question-answering implementations."""

    answer: str
    sources: list[dict] = []
