from fastapi import APIRouter, HTTPException, status, UploadFile, File, Form
from schemas.match_schemas import MatchRequest, MatchResponse
from services.matcher import process_cv_match
from services.parser import extract_text_from_pdf
from core.logger import logger

router = APIRouter()

@router.post("/match", response_model=MatchResponse, status_code=status.HTTP_200_OK)
async def match_cv_to_jd(request: MatchRequest):
    """
    Submits CV text and JD text to the Generative AI model for matching and scoring.
    
    In a true high-volume production scenario, this would push a task to Celery and 
    immediately return 202 Accepted. For now, it awaits the LLM response asynchronously.
    """
    try:
        # Await the execution of the match processor
        result = await process_cv_match(request)
        return result
    except ValueError as e:
        logger.error("match_error", error=str(e))
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(e))
    except Exception as e:
        logger.exception("internal_server_error", error=str(e))
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="An internal error occurred while processing.")

@router.post("/match/pdf", response_model=MatchResponse, status_code=status.HTTP_200_OK)
async def match_cv_pdf_to_jd(
    cv_file: UploadFile = File(..., description="The CV file in PDF format"),
    jd_text: str = Form(..., description="The full job description text")
):
    """
    Submits a PDF file for the CV and text for the JD to the Generative AI model.
    Extracts text from the PDF seamlessly before processing.
    """
    if not cv_file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only .pdf files are supported")
        
    try:
        # Read file into memory and extract text
        cv_bytes = await cv_file.read()
        cv_text = extract_text_from_pdf(cv_bytes)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(e))
        
    # Re-use the existing match_request schema logic
    request_data = MatchRequest(cv_text=cv_text, jd_text=jd_text)
    
    try:
        result = await process_cv_match(request_data)
        return result
    except ValueError as e:
        logger.error("match_error", error=str(e))
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(e))
    except Exception as e:
        logger.exception("internal_server_error", error=str(e))
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="An internal error occurred while processing.")
