from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, Index
from sqlalchemy.sql import func
from ..database import Base

class Job(Base):
    __tablename__ = "jobs"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False, index=True)
    company_name = Column(String(255), nullable=False, index=True)
    location = Column(String(255), nullable=False, index=True)
    job_types = Column(String(500))  # Store as comma-separated values
    description = Column(Text)
    url = Column(String(1000), unique=True, nullable=False)  # Unique constraint for deduplication
    tags = Column(Text)  # Store as comma-separated values
    remote = Column(Boolean, default=False, index=True)
    created_at = Column(DateTime, server_default=func.getdate())  # SQL Server function
    updated_at = Column(DateTime, onupdate=func.getdate())  # SQL Server function
    
    # Create composite indexes for common queries
    __table_args__ = (
        Index('ix_location_remote', 'location', 'remote'),
        Index('ix_company_location', 'company_name', 'location'),
    )
    
    def __repr__(self):
        return f"<Job(id={self.id}, title='{self.title}', company='{self.company_name}', location='{self.location}')>"

