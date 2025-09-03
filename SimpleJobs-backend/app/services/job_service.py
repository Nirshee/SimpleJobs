from ..repositories.job_repository import JobRepository

class JobService:
    def __init__(self):
        self.repo = JobRepository()

    def get_all_jobs(self):
        return self.repo.fetch_all_jobs()

    def search_jobs(self, keyword: str):
        jobs = self.repo.fetch_all_jobs()
        filtered = [job for job in jobs if keyword.lower() in job["title"].lower()]
        return filtered
