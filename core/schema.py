from pydantic import BaseModel

class ResumeAnalyze(BaseModel):
    match_score: int
    missing_skills: list[str]
    strengths: list[str]
    suggestion: str