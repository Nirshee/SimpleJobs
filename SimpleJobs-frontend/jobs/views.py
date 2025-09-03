import httpx
import asyncio
from django.shortcuts import render, redirect
from django.views import View
from django.contrib import messages
from django.conf import settings
from django.http import JsonResponse
from django.core.paginator import Paginator
import logging

logger = logging.getLogger(__name__)

class APIClient:
    """Client for communicating with FastAPI backend"""
    
    def __init__(self):
        self.base_url = settings.FASTAPI_API_BASE
        self.timeout = 30.0
    
    async def get_jobs(self, params=None):
        """Get jobs from FastAPI"""
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.get(f"{self.base_url}/jobs/", params=params or {})
                response.raise_for_status()
                return response.json()
        except Exception as e:
            logger.error(f"Error fetching jobs: {e}")
            return []
    
    async def get_job(self, job_id):
        """Get single job by ID"""
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.get(f"{self.base_url}/jobs/{job_id}")
                response.raise_for_status()
                return response.json()
        except Exception as e:
            logger.error(f"Error fetching job {job_id}: {e}")
            return None
    
    async def get_analytics(self):
        """Get job analytics"""
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.get(f"{self.base_url}/jobs/analytics/")
                response.raise_for_status()
                return response.json()
        except Exception as e:
            logger.error(f"Error fetching analytics: {e}")
            return None
    
    async def refresh_jobs(self):
        """Refresh jobs from Arbeitnow API"""
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.post(f"{self.base_url}/jobs/refresh/")
                response.raise_for_status()
                return response.json()
        except Exception as e:
            logger.error(f"Error refreshing jobs: {e}")
            return None

class JobListView(View):
    """Main job listing page"""
    
    def get(self, request):
        api_client = APIClient()
        
        # Get query parameters
        page = request.GET.get('page', 1)
        limit = 20
        offset = (int(page) - 1) * limit
        
        params = {
            'limit': limit,
            'offset': offset
        }
        
        # Run async function
        jobs = asyncio.run(api_client.get_jobs(params))
        
        context = {
            'jobs': jobs,
            'current_page': int(page),
            'has_next': len(jobs) == limit,
            'next_page': int(page) + 1 if len(jobs) == limit else None,
            'prev_page': int(page) - 1 if int(page) > 1 else None,
        }
        
        return render(request, 'jobs/job_list.html', context)

class JobSearchView(View):
    """Job search with filters"""
    
    def get(self, request):
        return render(request, 'jobs/job_search.html')
    
    def post(self, request):
        api_client = APIClient()
        
        # Get search parameters
        search_params = {
            'search_term': request.POST.get('search_term', ''),
            'location': request.POST.get('location', ''),
            'company_name': request.POST.get('company_name', ''),
            'job_types': request.POST.get('job_types', ''),
            'remote': request.POST.get('remote') == 'on',
            'limit': 50
        }
        
        # Remove empty parameters
        search_params = {k: v for k, v in search_params.items() if v}
        
        jobs = asyncio.run(api_client.get_jobs(search_params))
        
        context = {
            'jobs': jobs,
            'search_params': search_params,
            'total_results': len(jobs)
        }
        
        return render(request, 'jobs/job_search_results.html', context)

class JobDetailView(View):
    """Individual job detail page"""
    
    def get(self, request, job_id):
        api_client = APIClient()
        job = asyncio.run(api_client.get_job(job_id))
        
        if not job:
            messages.error(request, 'Job not found')
            return redirect('jobs:job_list')
        
        context = {'job': job}
        return render(request, 'jobs/job_detail.html', context)

class AnalyticsView(View):
    """Analytics dashboard"""
    
    def get(self, request):
        api_client = APIClient()
        analytics = asyncio.run(api_client.get_analytics())
        
        context = {'analytics': analytics}
        return render(request, 'jobs/analytics.html', context)

class RefreshJobsView(View):
    """Refresh jobs from API"""
    
    def post(self, request):
        api_client = APIClient()
        result = asyncio.run(api_client.refresh_jobs())
        
        if result:
            messages.success(request, f"Successfully refreshed jobs! Added {result.get('new_jobs_added', 0)} new jobs.")
        else:
            messages.error(request, "Failed to refresh jobs. Please try again.")
        
        return redirect('jobs:job_list')
