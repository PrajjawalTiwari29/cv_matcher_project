from pydantic import BaseModel, Field
from typing import List

class MatchRequest(BaseModel):
    cv_text: str = Field(..., description="The full text extracted from the CV")
    jd_text: str = Field(..., description="The full job description text")

class MatchResponse(BaseModel):
    score: int = Field(..., ge=0, le=100, description="Match score from 0 to 100")
    matching_skills: List[str] = Field(..., description="Skills present in both CV and JD")
    missing_skills: List[str] = Field(..., description="Skills required by JD but missing in CV")
    explanation: str = Field(..., description="Brief explanation of the score and match")
