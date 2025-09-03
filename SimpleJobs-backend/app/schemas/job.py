from pydantic import BaseModel, HttpUrl
from typing import Optional, List
from datetime import datetime

class JobBase(BaseModel):
    title: str
    company_name: str
    # location: str
    # job_types: Optional[str] = None
    # description: Optional[str] = None
    # url: str
    # tags: Optional[str] = None
    # remote: bool = False

class JobCreate(JobBase):
    pass

class JobUpdate(BaseModel):
    title: Optional[str] = None
    company_name: Optional[str] = None
    location: Optional[str] = None
    job_types: Optional[str] = None
    description: Optional[str] = None
    tags: Optional[str] = None
    remote: Optional[bool] = None

class JobResponse(JobBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

class JobSearchParams(BaseModel):
    location: Optional[str] = None
    company_name: Optional[str] = None
    remote: Optional[bool] = None
    job_types: Optional[str] = None
    tags: Optional[str] = None
    search_term: Optional[str] = None  # For searching in title/description
    limit: Optional[int] = 50
    offset: Optional[int] = 0

class JobAnalytics(BaseModel):
    total_jobs: int
    locations: List[dict]
    companies: List[dict]
    remote_percentage: float
    top_job_types: List[dict]
