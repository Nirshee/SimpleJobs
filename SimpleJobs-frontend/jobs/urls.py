from django.urls import path
from . import views

app_name = 'jobs'

urlpatterns = [
    path('', views.JobListView.as_view(), name='job_list'),
    path('search/', views.JobSearchView.as_view(), name='job_search'),
    path('job/<int:job_id>/', views.JobDetailView.as_view(), name='job_detail'),
    path('analytics/', views.AnalyticsView.as_view(), name='analytics'),
    path('refresh/', views.RefreshJobsView.as_view(), name='refresh_jobs'),
]