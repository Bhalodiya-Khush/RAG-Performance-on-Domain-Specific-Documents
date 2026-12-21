"""Document schemas."""
from pydantic import BaseModel


class DocumentMetadata(BaseModel):
    """Metadata for an uploaded document."""

    filename: str
    domain: str | None = None
