from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import uvicorn
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response
import time
import logging

from .database import engine, Base, get_db
from .controllers.job_controller import router as job_router
from .third_party.arbeitnow_client import ArbeitnowClient
from .repositories.job_repository import JobRepository

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Prometheus metrics
REQUEST_COUNT = Counter('api_requests_total', 'Total API requests', ['method', 'endpoint', 'status'])
REQUEST_DURATION = Histogram('api_request_duration_seconds', 'API request duration')

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Handle startup and shutdown events"""
    # Startup
    logger.info("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    
    # Fetch and store initial job data
    logger.info("Fetching initial job data...")
    try:
        arbeitnow_client = ArbeitnowClient()
        job_repo = JobRepository(next(get_db()))
        
        jobs_data = await arbeitnow_client.fetch_jobs()
        if jobs_data:
            stored_count = await job_repo.bulk_create_jobs(jobs_data)
            logger.info(f"Stored {stored_count} jobs in database")
        else:
            logger.warning("No jobs data fetched from Arbeitnow")
    except Exception as e:
        logger.error(f"Error during startup job fetch: {e}")
    
    yield
    
    # Shutdown
    logger.info("Application shutdown")

app = FastAPI(
    title="Job Search API",
    description="A comprehensive job search API with filtering, analytics, and monitoring",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Prometheus middleware
@app.middleware("http")
async def prometheus_middleware(request, call_next):
    start_time = time.time()
    
    response = await call_next(request)
    
    duration = time.time() - start_time
    REQUEST_DURATION.observe(duration)
    REQUEST_COUNT.labels(
        method=request.method,
        endpoint=request.url.path,
        status=response.status_code
    ).inc()
    
    return response

# Include routers
app.include_router(job_router, prefix="/api/v1", tags=["jobs"])

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to Job Search API",
        "docs": "/docs",
        "metrics": "/metrics"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": time.time()}

@app.get("/metrics")
async def metrics():
    """Prometheus metrics endpoint"""
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
