"""Evaluation schemas."""
from pydantic import BaseModel


class EvaluationRequest(BaseModel):
    """Shared evaluation input for all approaches."""

    questions: list[str]
    reference_answers: list[str]
