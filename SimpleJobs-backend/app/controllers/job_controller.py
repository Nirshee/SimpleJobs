from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from ..database import get_db
from ..repositories.job_repository import JobRepository
from ..schemas.job import JobCreate, JobResponse, JobUpdate, JobSearchParams, JobAnalytics
from ..third_party.arbeitnow_client import ArbeitnowClient

router = APIRouter()

def get_job_repository(db: Session = Depends(get_db)) -> JobRepository:
    return JobRepository(db)

@router.post("/jobs/", response_model=JobResponse)
async def create_job(
    job: JobCreate,
    job_repo: JobRepository = Depends(get_job_repository)
):
    """Create a new job"""
    try:
        return await job_repo.create_job(job)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/jobs/{job_id}", response_model=JobResponse)
async def get_job(
    job_id: int,
    job_repo: JobRepository = Depends(get_job_repository)
):
    """Get job by ID"""
    job = await job_repo.get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job

@router.put("/jobs/{job_id}", response_model=JobResponse)
async def update_job(
    job_id: int,
    job_update: JobUpdate,
    job_repo: JobRepository = Depends(get_job_repository)
):
    """Update job by ID"""
    job = await job_repo.update_job(job_id, job_update)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job

@router.delete("/jobs/{job_id}")
async def delete_job(
    job_id: int,
    job_repo: JobRepository = Depends(get_job_repository)
):
    """Delete job by ID"""
    success = await job_repo.delete_job(job_id)
    if not success:
        raise HTTPException(status_code=404, detail="Job not found")
    return {"message": "Job deleted successfully"}

@router.get("/nirjobs/", response_model=List[JobResponse])
async def search_jobs(
    location: Optional[str] = Query(None, description="Filter by location"),
    company_name: Optional[str] = Query(None, description="Filter by company name"),
    remote: Optional[bool] = Query(None, description="Filter by remote jobs"),
    # job_types: Optional[str] = Query(None, description="Filter by job types"),
    # tags: Optional[str] = Query(None, description="Filter by tags"),
    # search_term: Optional[str] = Query(None, description="Search in title and description"),
    # limit: Optional[int] = Query(50, ge=1, le=100, description="Limit results"),
    # offset: Optional[int] = Query(0, ge=0, description="Offset for pagination"),
    job_repo: JobRepository = Depends(get_job_repository)
):
    """Search and filter jobs"""
    search_params = JobSearchParams(
        location=location,
        company_name=company_name,
        remote=remote,
        # job_types=job_types,
        # tags=tags,
        # search_term=search_term,
        # limit=limit,
        # offset=offset
    )
    return await job_repo.search_jobs(search_params)

@router.get("/jobs/analytics/", response_model=JobAnalytics)
async def get_job_analytics(
    job_repo: JobRepository = Depends(get_job_repository)
):
    """Get job analytics and statistics"""
    return await job_repo.get_analytics()

@router.post("/jobs/refresh/")
async def refresh_jobs(
    job_repo: JobRepository = Depends(get_job_repository)
):
    """Refresh jobs from Arbeitnow API"""
    try:
        arbeitnow_client = ArbeitnowClient()
        jobs_data = await arbeitnow_client.fetch_jobs()
        
        if jobs_data:
            stored_count = await job_repo.bulk_create_jobs(jobs_data)
            return {
                "message": f"Successfully refreshed jobs",
                "new_jobs_added": stored_count,
                "total_jobs_fetched": len(jobs_data)
            }
        else:
            return {"message": "No new jobs found", "new_jobs_added": 0}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error refreshing jobs: {str(e)}")
