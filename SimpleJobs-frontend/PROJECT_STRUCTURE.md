# Django Frontend Project Structure

```
job_search_frontend/
├── job_search_frontend/
│   ├── __init__.py
│   ├── settings.py          # Django settings
│   ├── urls.py             # Main URL configuration
│   ├── wsgi.py             # WSGI application
│   └── asgi.py             # ASGI application
├── jobs/                   # Main Django app
│   ├── __init__.py
│   ├── admin.py            # Django admin configuration
│   ├── apps.py             # App configuration
│   ├── models.py           # Django models (SavedSearch, etc.)
│   ├── views.py            # View controllers (API communication)
│   ├── urls.py             # App URL patterns
│   └── migrations/         # Database migrations
├── templates/              # HTML templates
│   ├── base.html           # Base template
│   └── jobs/
│       ├── job_list.html       # Job listing page
│       ├── job_search.html     # Search form
│       ├── job_search_results.html # Search results
│       ├── job_detail.html     # Individual job page
│       └── analytics.html      # Analytics dashboard
├── static/                 # Static files (CSS, JS, images)
├── manage.py              # Django management script
└── requirements_django.txt # Django dependencies
```

## Integration Architecture

```
┌─────────────────────┐    HTTP/REST API    ┌──────────────────────┐
│   Django Frontend   │◄──────────────────►│   FastAPI Backend    │
│   (Port 8080)      │                     │   (Port 8000)       │
├─────────────────────┤                     ├──────────────────────┤
│ • Templates         │                     │ • Job CRUD          │
│ • Views             │                     │ • Search & Filter   │
│ • Forms             │                     │ • Analytics         │
│ • Static Assets     │                     │ • Arbeitnow Client  │
│ • User Sessions     │                     │ • SQL Server DB     │
└─────────────────────┘                     └──────────────────────┘
```

## Setup Instructions

1. **Create Django project structure**:
   ```bash
   mkdir job_search_frontend
   cd job_search_frontend
   mkdir job_search_frontend jobs templates templates/jobs static
   ```

2. **Install Django dependencies**:
   ```bash
   pip install -r requirements_django.txt
   ```

3. **Apply Django migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create Django superuser** (optional):
   ```bash
   python manage.py createsuperuser
   ```

5. **Run Django development server**:
   ```bash
   python manage.py runserver 8080
   ```

6. **Run FastAPI backend** (in separate terminal):
   ```bash
   cd ../job-search-api
   uvicorn app.main:app --reload --port 8000
   ```

## Access URLs

- **Django Frontend**: http://localhost:8080
- **FastAPI Backend**: http://localhost:8000
- **Django Admin**: http://localhost:8080/admin
- **FastAPI Docs**: http://localhost:8000/docs