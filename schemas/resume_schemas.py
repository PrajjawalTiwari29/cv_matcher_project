from pydantic import BaseModel, Field
from typing import List, Optional

class ResumeSection(BaseModel):
    title: str
    content: str

class ExtractedInfo(BaseModel):
    name: Optional[str] = Field(None, description="Full name of the candidate")
    email: Optional[str] = Field(None, description="Email address")
    phone: Optional[str] = Field(None, description="Phone number")
    skills: List[str] = Field(default_factory=list, description="List of technical and soft skills")
    experience_years: Optional[float] = Field(None, description="Total years of professional experience")
    education: List[str] = Field(default_factory=list, description="Academic qualifications")

class ResumeProcessResponse(BaseModel):
    success: bool
    extracted_info: ExtractedInfo
    redacted_text: str = Field(..., description="The CV text with sensitive info masked")
    raw_text_length: int
