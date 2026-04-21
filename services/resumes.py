import json
from core.logger import logger
from services.llm_client import llm_client
from services.parser import extract_text_from_pdf
from schemas.resume_schemas import ResumeProcessResponse, ExtractedInfo

async def process_resume_data(file_bytes: bytes) -> ResumeProcessResponse:
    """
    Coordinated process to extract text, redact sensitive info, 
    and extract structured data from a CV.
    """
    # 1. Extract raw text
    raw_text = extract_text_from_pdf(file_bytes)
    
    # 2. LLM Prompt for Extraction and Redaction
    prompt = f"""
    You are an expert HR AI. Process the following CV text.
    Tasks:
    1. Extract key information: Name, Email, Phone, Skills, Experience Years, Education.
    2. Provide a redacted version of the text where sensitive identifiers (Name, Email, Phone, Address) are replaced with [REDACTED].
    
    Return the output EXACTLY as a valid JSON object matching this structure:
    {{
        "extracted_info": {{
            "name": "...",
            "email": "...",
            "phone": "...",
            "skills": ["...", "..."],
            "experience_years": 0.0,
            "education": ["...", "..."]
        }},
        "redacted_text": "..."
    }}

    CV TEXT:
    {raw_text}
    """

    logger.info("processing_resume", text_length=len(raw_text))
    
    raw_response = await llm_client.generate_completion(prompt)
    
    try:
        # Clean response if LLM added formatting
        clean_response = raw_response.strip()
        if clean_response.startswith("```json"):
            clean_response = clean_response[7:-3].strip()
        elif clean_response.startswith("```"):
            clean_response = clean_response[3:-3].strip()

        parsed_data = json.loads(clean_response)
        
        return ResumeProcessResponse(
            success=True,
            extracted_info=ExtractedInfo(**parsed_data.get("extracted_info", {})),
            redacted_text=parsed_data.get("redacted_text", "Failed to redact text."),
            raw_text_length=len(raw_text)
        )
    except Exception as e:
        logger.error("resume_processing_error", error=str(e), raw_response=raw_response)
        # Fallback if LLM fails
        return ResumeProcessResponse(
            success=False,
            extracted_info=ExtractedInfo(),
            redacted_text="Processing failed. Could not structure data.",
            raw_text_length=len(raw_text)
        )
