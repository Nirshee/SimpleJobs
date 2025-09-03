from fastapi import APIRouter
import pandas as pd

router = APIRouter(prefix="/jobs", tags=["Jobs"])

@router.get("/")
def list_jobs(location: str = None):
    jobs = pd.DataFrame({
        "id": [1, 2, 3],
        "title": ["Python Developer", "React Developer", "Data Engineer"],
        "location": ["Dubai", "Dubai", "Abu Dhabi"]
    })

    if location:
        jobs = jobs[jobs["location"].str.lower() == location.lower()]

    return jobs.to_dict(orient="records")
