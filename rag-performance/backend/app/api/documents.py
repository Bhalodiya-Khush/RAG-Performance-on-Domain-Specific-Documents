"""Document upload API placeholders."""
from fastapi import APIRouter, UploadFile, File

router = APIRouter(tags=["documents"])


@router.post("/documents/upload", status_code=501)
async def upload_document(file: UploadFile = File(...)):
    """Accept a PDF upload; processing is implemented in a later phase."""
    return {"detail": "PDF document processing is not implemented"}
