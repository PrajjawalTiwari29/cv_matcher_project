import json
from services.llm_client import llm_client
from schemas.match_schemas import MatchRequest, MatchResponse
from core.logger import logger

async def process_cv_match(request: MatchRequest) -> MatchResponse:
    prompt = f"""
    You are an expert HR AI Assistant.
    Compare the following CV with the Job Description.

    You MUST return the output EXACTLY as a valid JSON object matching the following structure without any markdown tags:
    {{
        "score": <integer from 0-100 indicating match quality>,
        "matching_skills": ["skill1", "skill2"],
        "missing_skills": ["skill3", "skill4"],
        "explanation": "<Brief explanation of the score and match>"
    }}

    CV:
    {request.cv_text}

    Job Description:
    {request.jd_text}
    """

    logger.info("starting_match_process", cv_length=len(request.cv_text), jd_length=len(request.jd_text))
    
    raw_response = await llm_client.generate_completion(prompt)
    
    try:
        # The LLM is forced to return JSON, but it might include formatting
        # Remove any potential markdown from the raw response before parsing
        clean_response = raw_response.strip()
        if clean_response.startswith("```json"):
            clean_response = clean_response[7:-3].strip()
        elif clean_response.startswith("```"):
            clean_response = clean_response[3:-3].strip()

        parsed_data = json.loads(clean_response)
        
        # Push unstructured JSON into structured Pydantic Schema
        valid_response = MatchResponse(**parsed_data)
        logger.info("match_process_successful", score=valid_response.score)
        
        return valid_response
        
    except json.JSONDecodeError as e:
        logger.error("llm_json_parsing_error", raw_response=raw_response, error=str(e))
        raise ValueError("Failed to parse LLM response into JSON")
    except Exception as e:
        logger.error("validation_error", raw_response=raw_response, error=str(e))
        raise ValueError("LLM response did not match schema format")
