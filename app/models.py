from typing import Literal
from pydantic import BaseModel


class Evidence(BaseModel):
    title: str
    url: str
    content: str


class ProcessAnalysis(BaseModel):
    process_name: str
    business_purpose: str
    key_activities: list[str]
    current_challenges: list[str]
    ai_opportunity: list[str]
    automation_potential: Literal["Low", "Medium", "High"]
    human_involvement: list[str]
    technologies: list[str]
    business_benefits: list[str]
    risks: list[str]
    evidence: list[Evidence]