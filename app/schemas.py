from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field

Severity = Literal["Low", "Medium", "High", "Critical"]

IncidentStatus = Literal["Open", "In Progress", "Resolved", "Closed"]


class IncidentBase(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    description: str = Field(min_length=5)
    error_log: Optional[str] = None
    severity: Severity = "Medium"


class IncidentCreate(IncidentBase):
    pass


class IncidentReplace(IncidentBase):
    status: IncidentStatus


class IncidentUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=3, max_length=200)
    description: Optional[str] = Field(default=None, min_length=5)
    error_log: Optional[str] = None
    severity: Optional[Severity] = None
    status: Optional[IncidentStatus] = None


class IncidentResponse(IncidentBase):
    id: int
    user_id: int
    category: str
    status: IncidentStatus
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)

    email: EmailStr = Field(max_length=255)

    password: str = Field(min_length=8, max_length=128)


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class Token(BaseModel):
    access_token: str
    token_type: str


# ANALYTICS SCHEMAS


class DistributionItem(BaseModel):
    label: str
    count: int


class TrendItem(BaseModel):
    date: str
    count: int


class AnalyticsResponse(BaseModel):
    total_incidents: int
    open_incidents: int
    in_progress_incidents: int
    resolved_incidents: int
    closed_incidents: int
    critical_incidents: int
    resolution_rate: float

    severity_distribution: list[DistributionItem]
    status_distribution: list[DistributionItem]
    daily_trend: list[TrendItem]


# ==============================
# INCIDENT ANALYSIS SCHEMAS
# ==============================


class AnalysisRequest(BaseModel):
    title: str = Field(min_length=3, max_length=200)

    description: str = Field(min_length=5, max_length=10000)

    error_log: Optional[str] = Field(default=None, max_length=20000)


class AnalysisResponse(BaseModel):
    category: str

    recommended_severity: Severity

    suggestion: str

    matched_keywords: list[str]

    match_score: int

    source: str

    # Hybrid classification fields

    rule_category: str

    ml_category: str

    ml_confidence: float = Field(ge=0, le=1)

    ml_available: bool

    decision_reason: str

    probabilities: dict[str, float]


class SolutionResponse(BaseModel):
    id: int

    incident_id: int

    suggestion: str

    source: str

    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ==========================================
# TROUBLESHOOTING RECOMMENDATION SCHEMAS
# ==========================================


class RecommendationRequest(AnalysisRequest):
    severity: Optional[Severity] = None


class RecommendationResponse(BaseModel):
    category: str

    classification_source: str

    recommended_severity: Severity

    effective_severity: Severity

    priority: Literal["P1", "P2", "P3", "P4"]

    assigned_team: str

    escalation_required: bool

    escalation_action: str

    detected_issues: list[str]

    matched_context_keywords: list[str]

    possible_causes: list[str]

    troubleshooting_steps: list[str]

    preventive_measures: list[str]

    recommendation_source: str


# ==========================================
# HISTORICAL INCIDENT RETRIEVAL SCHEMAS
# ==========================================


class HistoricalSearchRequest(AnalysisRequest):
    pass


class HistoricalSolutionResponse(BaseModel):
    suggestion: str

    source: str


class SimilarIncidentResponse(BaseModel):
    incident_id: int

    title: str

    category: str

    severity: Severity

    status: IncidentStatus

    similarity_score: float = Field(ge=0, le=1)

    similarity_percentage: float = Field(ge=0, le=100)

    solutions: list[HistoricalSolutionResponse]


class HistoricalSearchResponse(BaseModel):
    total_matches: int

    similar_incidents: list[SimilarIncidentResponse]
