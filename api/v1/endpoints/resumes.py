from fastapi import APIRouter, HTTPException, status, UploadFile, File
from schemas.resume_schemas import ResumeProcessResponse
from services.resumes import process_resume_data
from core.logger import logger

router = APIRouter()

@router.post("/process", response_model=ResumeProcessResponse, status_code=status.HTTP_200_OK)
async def process_resume(
    file: UploadFile = File(..., description="The CV file in PDF format")
):
    """
    Uploads a CV PDF, extracts text, redacts sensitive information, 
    and returns structured profile data.
    """
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only .pdf files are supported")
        
    try:
        # Read file into memory
        file_bytes = await file.read()
        
        # Process resume (parsing + redaction)
        result = await process_resume_data(file_bytes)
        
        if not result.success:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, 
                detail="Failed to process resume data"
            )
            
        return result
    except Exception as e:
        logger.exception("resume_upload_error", error=str(e))
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail="An internal error occurred while processing the resume."
        )
