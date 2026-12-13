
from pydantic import BaseModel, Field


class LoginEvent(BaseModel):
    username: str = Field(min_length=1, max_length=100)
    source_ip: str = Field(min_length=7, max_length=45)
    failed_attempts: int = Field(ge=0, le=100)


class MitreMapping(BaseModel):
    technique_id: str
    technique_name: str
    tactic: str
    description: str
    reference: str


class LoginAnalysisResult(BaseModel):
    username: str
    source_ip: str
    failed_attempts: int
    severity: str
    risk_score: int
    suspicious: bool
    reasons: list[str]
    mitre_mapping: MitreMapping | None = None
