import httpx
import asyncio
from typing import List, Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)

class ArbeitnowClient:
    """Client for fetching jobs from Arbeitnow API"""
    
    def __init__(self):
        self.base_url = "https://www.arbeitnow.com/api/job-board-api"  # Updated URL with www
        self.timeout = 30.0
    
    async def fetch_jobs(self, limit: int = 100) -> List[Dict[str, Any]]:
        """
        Fetch jobs from Arbeitnow API and transform them for our database
        """
        try:
            async with httpx.AsyncClient(
                timeout=self.timeout,
                follow_redirects=True  # Follow redirects automatically
            ) as client:
                response = await client.get(f"{self.base_url}?limit={limit}")
                response.raise_for_status()
                
                data = response.json()
                jobs_raw = data.get('data', [])
                
                # Transform and relabel data
                transformed_jobs = []
                for job_raw in jobs_raw:
                    transformed_job = self._transform_job(job_raw)
                    if transformed_job:
                        transformed_jobs.append(transformed_job)
                
                logger.info(f"Fetched and transformed {len(transformed_jobs)} jobs from Arbeitnow")
                return transformed_jobs
                
        except httpx.RequestError as e:
            logger.error(f"Request error when fetching jobs: {e}")
            return []
        except httpx.HTTPStatusError as e:
            logger.error(f"HTTP error when fetching jobs: {e}")
            return []
        except Exception as e:
            logger.error(f"Unexpected error when fetching jobs: {e}")
            return []
    
    def _transform_job(self, job_raw: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Transform raw job data from Arbeitnow to our schema
        Relabels location to 'India' as requested
        """
        try:
            # Extract and transform data
            title = job_raw.get('title', '').strip()
            company_name = job_raw.get('company_name', '').strip()
            url = job_raw.get('url', '').strip()
            
            # Skip if essential fields are missing
            if not title or not company_name or not url:
                return None
            
            # Relabel location to India (as requested)
            location = "India"
            
            # Handle job types
            job_types = job_raw.get('job_types', [])
            if isinstance(job_types, list):
                job_types_str = ', '.join(job_types)
            else:
                job_types_str = str(job_types) if job_types else None
            
            # Handle tags
            tags = job_raw.get('tags', [])
            if isinstance(tags, list):
                tags_str = ', '.join(tags)
            else:
                tags_str = str(tags) if tags else None
            
            # Handle description
            description = job_raw.get('description', '')
            if description and len(description) > 5000:  # Truncate very long descriptions
                description = description[:5000] + "..."
            
            # Determine if remote
            remote = False
            if job_types_str:
                remote = 'remote' in job_types_str.lower()
            if not remote and description:
                remote = 'remote' in description.lower()
            
            return {
                'title': title,
                'company_name': company_name,
                'location': location,  # Always set to India
                'job_types': job_types_str,
                'description': description,
                'url': url,
                'tags': tags_str,
                'remote': remote
            }
            
        except Exception as e:
            logger.error(f"Error transforming job data: {e}")
            return None

