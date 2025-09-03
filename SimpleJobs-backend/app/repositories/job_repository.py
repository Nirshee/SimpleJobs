from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, func, desc
from typing import List, Optional, Dict, Any
import pandas as pd
from ..models.job import Job
from ..schemas.job import JobCreate, JobUpdate, JobSearchParams

class JobRepository:
    def __init__(self, db: Session):
        self.db = db
    
    async def create_job(self, job_data: JobCreate) -> Job:
        """Create a new job"""
        db_job = Job(**job_data.dict())
        self.db.add(db_job)
        self.db.commit()
        self.db.refresh(db_job)
        return db_job
    
    async def bulk_create_jobs(self, jobs_data: List[Dict[str, Any]]) -> int:
        """Bulk create jobs with deduplication by URL"""
        if not jobs_data:
            return 0
        
        # Get existing URLs to avoid duplicates
        existing_urls = set(
            url[0] for url in self.db.query(Job.url).all()
        )
        
        # Filter out duplicates
        new_jobs = []
        for job_data in jobs_data:
            if job_data.get('url') not in existing_urls:
                new_jobs.append(Job(**job_data))
                existing_urls.add(job_data.get('url'))
        
        if new_jobs:
            self.db.add_all(new_jobs)
            self.db.commit()
        
        return len(new_jobs)
    
    async def get_job(self, job_id: int) -> Optional[Job]:
        """Get job by ID"""
        return self.db.query(Job).filter(Job.id == job_id).first()
    
    async def update_job(self, job_id: int, job_update: JobUpdate) -> Optional[Job]:
        """Update job by ID"""
        job = self.db.query(Job).filter(Job.id == job_id).first()
        if job:
            update_data = job_update.dict(exclude_unset=True)
            for field, value in update_data.items():
                setattr(job, field, value)
            self.db.commit()
            self.db.refresh(job)
        return job
    
    async def delete_job(self, job_id: int) -> bool:
        """Delete job by ID"""
        job = self.db.query(Job).filter(Job.id == job_id).first()
        if job:
            self.db.delete(job)
            self.db.commit()
            return True
        return False
    
    async def search_jobs(self, params: JobSearchParams) -> List[Job]:
        """Search jobs with filtering"""
        query = self.db.query(Job)
        
        # Apply filters
        conditions = []
        
        if params.location:
            conditions.append(Job.location.ilike(f"%{params.location}%"))
        
        if params.company_name:
            conditions.append(Job.company_name.ilike(f"%{params.company_name}%"))
        
        if params.remote is not None:
            conditions.append(Job.remote == params.remote)
        
        # if params.job_types:
        #     conditions.append(Job.job_types.ilike(f"%{params.job_types}%"))
        
        # if params.tags:
        #     conditions.append(Job.tags.ilike(f"%{params.tags}%"))
        
        # if params.search_term:
        #     search_condition = or_(
        #         Job.title.ilike(f"%{params.search_term}%"),
        #         Job.description.ilike(f"%{params.search_term}%")
        #     )
        #     conditions.append(search_condition)
        
        if conditions:
            query = query.filter(and_(*conditions))
        
        # Apply pagination
        # query = query.offset(params.offset or 0).limit(params.limit or 50)
        
        return query.all()
    
    async def get_analytics(self) -> Dict[str, Any]:
        """Get job analytics using pandas for data analysis"""
        # Fetch all jobs data
        jobs = self.db.query(Job).all()
        
        if not jobs:
            return {
                "total_jobs": 0,
                "locations": [],
                "companies": [],
                "remote_percentage": 0.0,
                "top_job_types": []
            }
        
        # Convert to pandas DataFrame for analysis
        jobs_data = []
        for job in jobs:
            jobs_data.append({
                'id': job.id,
                'title': job.title,
                'company_name': job.company_name,
                'location': job.location,
                'job_types': job.job_types,
                'remote': job.remote,
                'tags': job.tags
            })
        
        df = pd.DataFrame(jobs_data)
        
        # Location analysis
        location_counts = df['location'].value_counts().head(10)
        locations = [{"location": loc, "count": int(count)} for loc, count in location_counts.items()]
        
        # Company analysis
        company_counts = df['company_name'].value_counts().head(10)
        companies = [{"company": comp, "count": int(count)} for comp, count in company_counts.items()]
        
        # Remote percentage
        remote_percentage = (df['remote'].sum() / len(df)) * 100
        
        # Job types analysis
        job_types_list = []
        for job_types in df['job_types'].dropna():
            if job_types:
                job_types_list.extend([jt.strip() for jt in job_types.split(',')])
        
        job_types_df = pd.DataFrame(job_types_list, columns=['job_type'])
        job_types_counts = job_types_df['job_type'].value_counts().head(10)
        top_job_types = [{"job_type": jt, "count": int(count)} for jt, count in job_types_counts.items()]
        
        return {
            "total_jobs": len(df),
            "locations": locations,
            "companies": companies,
            "remote_percentage": round(remote_percentage, 2),
            "top_job_types": top_job_types
        }
