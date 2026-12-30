from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
class JobCreate(BaseModel):

    user_id: int

    title: str = Field(min_length=2, max_length=150)

    department: Optional[str] = None

    description: str = Field(min_length=10)

    required_skills: Optional[str] = None

    experience_required: float = Field(default=0, ge=0, le=99)

    location: Optional[str] = None

    employment_type: Optional[str] = None

    status: str = "draft"


class JobUpdate(BaseModel):

    title: Optional[str] = Field(default=None, min_length=2, max_length=150)

    department: Optional[str] = None

    description: Optional[str] = Field(default=None, min_length=10)

    required_skills: Optional[str] = None

    experience_required: Optional[float] = Field(default=None, ge=0, le=99)

    location: Optional[str] = None

    employment_type: Optional[str] = None

    status: Optional[str] = None



class JobResponse(BaseModel):

    id: int

    user_id: int

    title: str

    department: Optional[str] = None

    description: str

    required_skills: Optional[str] = None

    experience_required: float

    location: Optional[str] = None

    employment_type: Optional[str] = None

    status: str

    created_at: datetime
    
