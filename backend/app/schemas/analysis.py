from datetime import datetime
from typing import List

from pydantic import BaseModel


class AnalyzeResponse(BaseModel):
    id: int
    overall_score: float
    skill_score: float
    experience_score: float
    education_score: float
    semantic_score: float
    matched_skills: List[str]
    missing_skills: List[str]
    summary: str
    created_at: datetime


class AnalysisDetail(AnalyzeResponse):
    resume_filename: str
    resume_text: str
    job_text: str
