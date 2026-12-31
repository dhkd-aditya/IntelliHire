from pydantic import BaseModel, Field
from typing import Literal, Optional
from datetime import datetime


ApplicationStatus = Literal[
    "applied",
    "under_review",
    "shortlisted",
    "rejected",
    "interview",
    "hired"
]


class ApplicationCreate(BaseModel):
    candidate_id: int = Field(gt=0)
    job_id: int = Field(gt=0)


class ApplicationStatusUpdate(BaseModel):
    status: ApplicationStatus


class ApplicationResponse(BaseModel):
    id: int
    candidate_id: int
    job_id: int
    status: ApplicationStatus
    applied_at: datetime
    updated_at: Optional[datetime] = None

    candidate_name: str
    candidate_email: Optional[str] = None
    job_title: str