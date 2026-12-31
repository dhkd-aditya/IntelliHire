from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime


class CandidateCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=150)
    email: EmailStr
    phone: Optional[str] = None
    total_experience: float = Field(default=0, ge=0, le=60)


class CandidateUpdate(BaseModel):
    full_name: Optional[str] = Field(default=None, min_length=2, max_length=150)
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    total_experience: Optional[float] = Field(default=None, ge=0, le=60)


class CandidateResponse(BaseModel):
    id: int
    full_name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    total_experience: float
    resume_path: Optional[str] = None
    created_at: datetime