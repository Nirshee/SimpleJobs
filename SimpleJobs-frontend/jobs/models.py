from django.db import models

# Note: We're not storing job data in Django
# All data comes from FastAPI backend
# This file can be used for Django-specific models like user preferences, saved searches, etc.

class SavedSearch(models.Model):
    """Model for saving user search queries"""
    name = models.CharField(max_length=100)
    search_term = models.CharField(max_length=200, blank=True)
    location = models.CharField(max_length=100, blank=True)
    company_name = models.CharField(max_length=100, blank=True)
    job_types = models.CharField(max_length=200, blank=True)
    remote_only = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name