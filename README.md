# SimpleJobs

# =============================================
# BACKEND README.md
# =============================================

# SimpleJobs - Backend API

> A powerful FastAPI backend for job searching with SQL Server integration, external API data fetching, and comprehensive analytics.

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com)
[![SQL Server](https://img.shields.io/badge/SQL%20Server-2019+-red.svg)](https://www.microsoft.com/sql-server)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue.svg)](docker-compose.yml)

## 📖 Table of Contents

- [✨ Features](#-features)
- [🏗️ Architecture](#️-architecture)
- [🚀 Quick Start](#-quick-start)
- [📡 API Documentation](#-api-documentation)
- [🔍 Usage Examples](#-usage-examples)
- [📊 Analytics](#-analytics)
- [🛠️ Development](#️-development)
- [🚀 Deployment](#-deployment)
- [🤝 Contributing](#-contributing)

## ✨ Features

### 🔍 **Advanced Job Search**
- **Multi-parameter filtering** (location, company, job type, remote work)
- **Full-text search** across job titles and descriptions
- **Pagination support** for large datasets
- **Real-time search** with optimized SQL queries

### 📊 **Powerful Analytics**
- **Job market insights** powered by Pandas
- **Company and location trends** analysis
- **Remote work statistics** and patterns
- **Job type distribution** visualization

### 🔄 **Data Integration**
- **External API integration** (Arbeitnow API)
- **Smart deduplication** by URL to prevent duplicates
- **Automated data refresh** with scheduling support
- **Location relabeling** and data transformation

### 📈 **Monitoring & Reliability**
- **Prometheus metrics** for performance monitoring
- **Health check endpoints** for system status
- **Structured logging** with different severity levels
- **Error handling** with graceful degradation

### 🗃️ **Database Excellence**
- **SQL Server integration** with connection pooling
- **Optimized indexes** for fast query performance
- **Bulk operations** for efficient data processing
- **Migration support** with SQLAlchemy

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    SimpleJobs API                          │
├─────────────────────────────────────────────────────────────┤
│  Controllers (API Routes)                                  │
│  ├── Job Management (CRUD)                                 │
│  ├── Search & Filtering                                    │
│  ├── Analytics Engine                                      │
│  └── System Management                                     │
├─────────────────────────────────────────────────────────────┤
│  Business Logic Layer                                      │
│  ├── Repositories (Data Access)                            │
│  ├── Services (Business Rules)                             │
│  └── Validators (Data Validation)                          │
├─────────────────────────────────────────────────────────────┤
│  Data Layer                                                │
│  ├── SQLAlchemy Models                                     │
│  ├── Database Connection                                   │
│  └── Migration Scripts                                     │
├─────────────────────────────────────────────────────────────┤
│  External Integrations                                     │
│  ├── Arbeitnow API Client                                  │
│  ├── Prometheus Metrics                                    │
│  └── Logging System                                        │
└─────────────────────────────────────────────────────────────┘
                                │
                                ▼
                    ┌─────────────────────┐
                    │   SQL Server DB     │
                    │   ├── Jobs Table    │
                    │   ├── Indexes       │
                    │   └── Constraints   │
                    └─────────────────────┘
```

## 🚀 Quick Start

### Prerequisites

- **Python 3.11+** installed
- **SQL Server** (Express or Full version)
- **ODBC Driver 17** for SQL Server
- **Git** for version control

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/[YOUR-USERNAME]/simplejobs-backend.git
   cd simplejobs-backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/macOS  
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   # Copy environment template
   cp .env.example .env
   
   # Edit .env with your settings
   DATABASE_URL=mssql+pyodbc://NIRSHEE\SQLEXPRESS/DocTracker?driver=ODBC+Driver+17+for+SQL+Server&Trusted_Connection=yes&TrustServerCertificate=yes
   ```

5. **Run the application**
   ```bash
   uvicorn app.main:app --reload
   ```

6. **Access the API**
   - **Swagger UI**: http://localhost:8000/docs
   - **Health Check**: http://localhost:8000/health
   - **Metrics**: http://localhost:8000/metrics

### 🐳 Docker Quick Start

```bash
# Run with Docker Compose (includes SQL Server)
docker-compose up -d

# Or build and run manually
docker build -t simplejobs-api .
docker run -p 8000:8000 simplejobs-api
```

## 📡 API Documentation

### 🔍 **Job Search Endpoints**

| Method | Endpoint | Description | Parameters |
|--------|----------|-------------|------------|
| `GET` | `/api/v1/jobs/` | Search and filter jobs | `location`, `company_name`, `remote`, `search_term`, `limit`, `offset` |
| `GET` | `/api/v1/jobs/{id}` | Get specific job details | `id` (path parameter) |
| `POST` | `/api/v1/jobs/` | Create new job | Job data in request body |
| `PUT` | `/api/v1/jobs/{id}` | Update existing job | `id` (path) + updated data |
| `DELETE` | `/api/v1/jobs/{id}` | Delete job | `id` (path parameter) |

### 📊 **Analytics & Management**

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/v1/jobs/analytics/` | Get job market analytics |
| `POST` | `/api/v1/jobs/refresh/` | Refresh jobs from external API |
| `GET` | `/api/v1/jobs/debug/` | Get debug information |
| `POST` | `/api/v1/jobs/clear/` | Clear all jobs (development) |

### 🏥 **System Endpoints**

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/health` | System health check |
| `GET` | `/metrics` | Prometheus metrics |
| `GET` | `/` | API information |

## 🔍 Usage Examples

### Basic Job Search
```bash
# Get all jobs with pagination
curl "http://localhost:8000/api/v1/jobs/?limit=20&offset=0"

# Search for remote jobs
curl "http://localhost:8000/api/v1/jobs/?remote=true"

# Search by location
curl "http://localhost:8000/api/v1/jobs/?location=India"

# Search by company
curl "http://localhost:8000/api/v1/jobs/?company_name=Google"
```

### Advanced Search
```bash
# Combine multiple filters
curl "http://localhost:8000/api/v1/jobs/?location=India&remote=true&job_types=Full-time"

# Full-text search in titles and descriptions
curl "http://localhost:8000/api/v1/jobs/?search_term=Python+Developer"

# Search with pagination
curl "http://localhost:8000/api/v1/jobs/?search_term=Data+Scientist&limit=10&offset=20"
```

### Analytics
```bash
# Get comprehensive job market analytics
curl "http://localhost:8000/api/v1/jobs/analytics/"

# Response includes:
# - Total job count
# - Top 10 locations by job count
# - Top 10 companies by job postings
# - Remote work percentage
# - Most popular job types
```

### Data Management
```bash
# Refresh jobs from external API
curl -X POST "http://localhost:8000/api/v1/jobs/refresh/"

# Get system health
curl "http://localhost:8000/health"

# Debug information
curl "http://localhost:8000/api/v1/jobs/debug/"
```

## 📊 Analytics

The analytics engine provides comprehensive insights:

### 📈 **Key Metrics**
- **Total Jobs**: Current job count in database
- **Remote Percentage**: Percentage of jobs offering remote work
- **Company Distribution**: Top companies by job postings
- **Location Analysis**: Geographic distribution of opportunities
- **Job Type Trends**: Popular employment types (Full-time, Contract, etc.)

### 📊 **Sample Analytics Response**
```json
{
  "total_jobs": 1250,
  "remote_percentage": 42.5,
  "locations": [
    {"location": "India", "count": 450},
    {"location": "Remote", "count": 380},
    {"location": "Mumbai", "count": 120}
  ],
  "companies": [
    {"company": "Tech Corp", "count": 85},
    {"company": "StartupXYZ", "count": 72}
  ],
  "top_job_types": [
    {"job_type": "Full-time", "count": 890},
    {"job_type": "Contract", "count": 180}
  ]
}
```

## 🛠️ Development

### Project Structure
```
app/
├── controllers/           # API route handlers
│   └── job_controller.py  # Job-related endpoints
├── models/               # SQLAlchemy database models
│   └── job.py           # Job model definition
├── repositories/        # Data access layer
│   └── job_repository.py # Job data operations
├── schemas/            # Pydantic validation schemas
│   └── job.py         # Job data schemas
├── third_party/       # External API clients
│   └── arbeitnow_client.py # Job data fetching
├── database.py        # Database configuration
└── main.py           # FastAPI application setup
```

### Development Setup
```bash
# Install development dependencies
pip install -r requirements.txt

# Run with hot reload
uvicorn app.main:app --reload --port 8000

# Run tests
pytest

# Format code
black app/
isort app/

# Lint code
flake8 app/
```

### Environment Variables
```bash
# .env file
DATABASE_URL=mssql+pyodbc://NIRSHEE\SQLEXPRESS/DocTracker?driver=ODBC+Driver+17+for+SQL+Server&Trusted_Connection=yes&TrustServerCertificate=yes
ENVIRONMENT=development
LOG_LEVEL=INFO
FASTAPI_HOST=0.0.0.0
FASTAPI_PORT=8000
```

## 🚀 Deployment

### Production Environment
```bash
# Install production dependencies
pip install -r requirements.txt

# Set environment variables
export DATABASE_URL="your-production-db-url"
export ENVIRONMENT="production"

# Run with Gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

### Docker Deployment
```dockerfile
# Multi-stage build for optimized image
FROM python:3.11-slim as builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY ./app /app
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```


## 📈 Monitoring

### Prometheus Metrics
```
# Available metrics at /metrics
api_requests_total                    # Total API requests
api_request_duration_seconds         # Request duration histogram
jobs_total                          # Total jobs in system
jobs_refresh_total                  # Job refresh operations
```

### Health Checks
```json
GET /health
{
  "status": "healthy",
  "timestamp": 1640995200.0,
  "database": "connected",
  "external_api": "available"
}
```

### Logging
```python
# Structured logging with levels
INFO:     Fetched 150 jobs from external API
WARNING:  Rate limit approaching for external API
ERROR:    Database connection failed, retrying...
DEBUG:    Processing job data transformation
```

### Development Guidelines
- Follow PEP 8 style guidelines
- Add type hints to all functions
- Write unit tests for new features
- Update documentation for API changes
- Use meaningful commit messages

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🔗 Related Projects

- **Frontend Application**: [SimpleJobs Frontend](https://github.com/[YOUR-USERNAME]/simplejobs-frontend)



## 🌟 Acknowledgments

- **FastAPI** - Modern web framework for building APIs
- **SQLAlchemy** - Python SQL toolkit and ORM
- **Pandas** - Data analysis and manipulation library
- **Arbeitnow** - Job data source API

---

**⭐ If you found this project helpful, please give it a star on GitHub!**

---

# =============================================
# FRONTEND README.md  
# =============================================

# 🎨 SimpleJobs - Frontend Interface

> A beautiful, responsive Django frontend that seamlessly integrates with the SimpleJobs API to provide an exceptional job searching experience.

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![Django](https://img.shields.io/badge/Django-4.2+-green.svg)](https://djangoproject.com)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.1+-purple.svg)](https://getbootstrap.com)
[![Responsive](https://img.shields.io/badge/Mobile-Responsive-orange.svg)](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Responsive/responsive_design_building_blocks)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 📖 Table of Contents

- [✨ Features](#-features)
- [🖥️ Screenshots](#️-screenshots)
- [🏗️ Architecture](#️-architecture)
- [🚀 Quick Start](#-quick-start)
- [🌐 User Interface](#-user-interface)
- [🔧 Configuration](#-configuration)
- [🛠️ Development](#️-development)
- [🚀 Deployment](#-deployment)
- [🤝 Contributing](#-contributing)

## ✨ Features

### 🎨 **Modern User Interface**
- **Responsive Design** - Perfect experience on desktop, tablet, and mobile
- **Bootstrap 5** - Modern, clean, and professional styling
- **Interactive Elements** - Smooth hover effects and animations
- **Intuitive Navigation** - Easy-to-use interface for all user levels

### 🔍 **Advanced Job Search**
- **Comprehensive Filtering** - Location, company, job type, remote work options
- **Real-time Search** - Instant results as you type
- **Saved Searches** - Save and reuse your favorite search criteria
- **Search History** - Keep track of your recent searches

### 📊 **Visual Analytics**
- **Interactive Dashboard** - Job market insights with charts and graphs
- **Trend Analysis** - Visual representation of job market trends
- **Company Insights** - Top hiring companies and their job distributions
- **Location Mapping** - Geographic distribution of job opportunities

### 📱 **User Experience**
- **Fast Loading** - Optimized for speed and performance
- **Error Handling** - Graceful error messages and recovery
- **Accessibility** - WCAG compliant for all users
- **SEO Optimized** - Search engine friendly URLs and meta tags

## 🖥️ Screenshots

### 🏠 **Homepage - Job Listings**
```
┌─────────────────────────────────────────────────────────┐
│  🏠 SimpleJobs Portal      🔍 Search  📊 Analytics     │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  💼 Available Jobs                    🔄 Refresh Jobs   │
│                                                         │
│  ┌─────────────────────┐  ┌─────────────────────┐      │
│  │ 💻 Senior Developer │  │ 📊 Data Scientist   │      │
│  │ 🏢 Tech Corp        │  │ 🏢 AI Startup       │      │
│  │ 📍 Remote  🏠       │  │ 📍 Mumbai           │      │
│  │ 🏷️ Full-time       │  │ 🏷️ Contract        │      │
│  └─────────────────────┘  └─────────────────────┘      │
│                                                         │
│  ← Previous    Page 1 of 15    Next →                   │
└─────────────────────────────────────────────────────────┘
```

### 🔍 **Advanced Search Interface**
```
┌─────────────────────────────────────────────────────────┐
│              🔍 Advanced Job Search                     │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  Keywords: [Python Developer          ]  🔍            │
│  Location: [India                     ]  📍            │
│  Company:  [                          ]  🏢            │
│  Job Type: [Full-time ▼              ]  💼            │
│                                                         │
│  ☑️ Remote jobs only                                    │
│                                                         │
│  [Clear] [Search Jobs]                                  │
│                                                         │
│  ✅ 45 jobs found matching your criteria               │
└─────────────────────────────────────────────────────────┘
```

### 📊 **Analytics Dashboard**
```
┌─────────────────────────────────────────────────────────┐
│                📊 Job Market Analytics                  │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  📈 1,250     🏠 42.5%     🏢 156      📍 25           │
│     Total      Remote      Companies   Locations        │
│                                                         │
│  🏆 Top Locations          🏢 Top Companies             │
│  ████████ India (450)     ████████ Tech Corp (85)      │
│  ██████ Remote (380)      ██████ StartupXYZ (72)       │
│  ███ Mumbai (120)         ████ Innovation Co (58)      │
│                                                         │
│  💼 Job Types Distribution                              │
│  ██████████████ Full-time (890)                        │
│  █████ Contract (180)                                   │
│  ███ Part-time (120)                                    │
└─────────────────────────────────────────────────────────┘
```

## 🏗️ Architecture

### System Integration
```
┌─────────────────────┐    HTTP/REST API    ┌──────────────────────┐
│   Django Frontend   │◄──────────────────►│   FastAPI Backend    │
│   (Port 8080)      │                     │   (Port 8000)       │
├─────────────────────┤                     ├──────────────────────┤
│ 🎨 Templates        │                     │ 📡 REST API         │
│ 🎯 Views            │                     │ 🔍 Search Engine    │
│ 📝 Forms            │                     │ 📊 Analytics        │
│ 🎨 Static Assets    │                     │ 🗃️ Database         │
│ 👤 User Sessions    │                     │ 🔄 Data Integration  │
│ 🔧 Admin Panel      │                     │ 📈 Monitoring       │
└─────────────────────┘                     └──────────────────────┘
```

## 🚀 Quick Start

### Prerequisites
- **Python 3.11+** installed
- **SimpleJobs Backend** running on port 8000
- **Git** for version control

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/[YOUR-USERNAME]/simplejobs-frontend.git
   cd simplejobs-frontend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/macOS
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements_django.txt
   ```

4. **Configure settings**
   ```bash
   # Copy environment template
   cp .env.example .env
   
   # Edit .env with your backend URL
   FASTAPI_BASE_URL=http://localhost:8000
   ```

5. **Setup Django**
   ```bash
   # Apply database migrations
   python manage.py migrate
   
   # Create superuser (optional)
   python manage.py createsuperuser
   
   # Collect static files
   python manage.py collectstatic
   ```

6. **Run the application**
   ```bash
   python manage.py runserver 8080
   ```

7. **Access the application**
   - **Frontend**: http://localhost:8080
   - **Django Admin**: http://localhost:8080/admin/

### 🔗 **Backend Integration**

Make sure your SimpleJobs backend is running:
```bash
# In a separate terminal
cd ../simplejobs-backend
uvicorn app.main:app --reload --port 8000
```

## 🌐 User Interface

### 🏠 **Main Pages**

#### Job Listings (`/`)
- **Card-based Layout** - Clean, scannable job cards
- **Quick Filters** - Filter by remote, location, company
- **Pagination** - Navigate through large result sets
- **Sort Options** - Sort by date, relevance, company

#### Advanced Search (`/search/`)
- **Comprehensive Filters** - All search parameters available
- **Auto-suggestions** - Smart completion for companies and locations
- **Search History** - Quick access to previous searches
- **Result Preview** - See result count before searching

#### Job Details (`/job/{id}/`)
- **Full Description** - Complete job information
- **Company Profile** - Company information and other jobs
- **Apply Button** - Direct link to external application
- **Share Options** - Share job via email or social media

#### Analytics Dashboard (`/analytics/`)
- **Visual Charts** - Interactive data visualizations
- **Market Trends** - Job market analysis and insights
- **Export Options** - Download reports in various formats
- **Filtering** - Filter analytics by date, location, etc.

### 🎨 **Design Elements**

#### Color Scheme
```css
Primary:    #007bff (Bootstrap Blue)
Success:    #28a745 (Green)
Warning:    #ffc107 (Amber)  
Danger:     #dc3545 (Red)
Dark:       #343a40 (Dark Gray)
Light:      #f8f9fa (Light Gray)
```

#### Typography
- **Headings**: Inter, system fonts
- **Body Text**: -apple-system, BlinkMacSystemFont, "Segoe UI"
- **Code**: "SFMono-Regular", Consolas, monospace

#### Components
- **Cards**: Shadow on hover, smooth transitions
- **Buttons**: Rounded corners, loading states
- **Forms**: Floating labels, validation feedback
- **Navigation**: Sticky header, responsive collapse

## 🔧 Configuration

### Backend API Settings
```python
# settings.py
FASTAPI_BASE_URL = 'http://localhost:8000'
FASTAPI_API_BASE = f'{FASTAPI_BASE_URL}/api/v1'
API_TIMEOUT = 30
API_RETRIES = 3
```

### Pagination Settings
```python
JOBS_PER_PAGE = 20
MAX_SEARCH_RESULTS = 1000
SEARCH_TIMEOUT = 30
```

## 🛠️ Development

### Project Structure
```
simplejobs-frontend/
├── simplejobs_frontend/    # Django project settings
│   ├── settings.py        # Configuration
│   ├── urls.py           # Main URL routing
│   └── wsgi.py          # WSGI application
├── jobs/                 # Main Django app
│   ├── views.py         # View controllers
│   ├── urls.py          # App URL patterns
│   ├── models.py        # Django models
│   ├── forms.py         # Django forms
│   └── admin.py         # Admin configuration
├── templates/           # HTML templates
│   ├── base.html       # Base template
│   └── jobs/           # Job-specific templates
├── static/             # Static files
│   ├── css/           # Custom CSS
│   ├── js/            # JavaScript files
│   └── images/        # Image assets
├── requirements_django.txt # Python dependencies
└── manage.py          # Django management
```

### Development Commands
```bash
# Run development server with hot reload
python manage.py runserver 8080

# Make database migrations
python manage.py makemigrations
python manage.py migrate

# Collect static files
python manage.py collectstatic

# Run Django shell
python manage.py shell

# Run tests
python manage.py test
```

## 🚀 Deployment

### Production Checklist
- [ ] Set `DEBUG = False`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Set up SSL certificates
- [ ] Configure static file serving
- [ ] Set up database (PostgreSQL recommended)
- [ ] Configure caching (Redis)
- [ ] Set up logging
- [ ] Configure monitoring

### Environment Variables
```bash
# Production .env
DEBUG=False
SECRET_KEY=your-secret-key
DATABASE_URL=postgresql://user:pass@host:port/db
REDIS_URL=redis://localhost:6379/0
FASTAPI_BASE_URL=https://api.yoursite.com
ALLOWED_HOSTS=yoursite.com,www.yoursite.com
```

### Docker Deployment
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements_django.txt .
RUN pip install --no-cache-dir -r requirements_django.txt

# Copy project
COPY . .

# Collect static files
RUN python manage.py collectstatic --noinput

# Run with Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "simplejobs_frontend.wsgi"]
```

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md).

### Quick Start for Contributors
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/ui-improvement`)
3. Make your changes
4. Add tests for new functionality
5. Ensure tests pass (`python manage.py test`)
6. Commit changes (`git commit -m 'Add new UI feature'`)
7. Push to branch (`git push origin feature/ui-improvement`)
8. Open a Pull Request


## 🌟 Acknowledgments

- **Django** - The web framework for perfectionists with deadlines
- **Bootstrap** - The world's most popular CSS framework
- **Font Awesome** - The internet's icon library and toolkit

---

**⭐ If you found this project helpful, please give it a star on GitHub!**


- **Python 3.11+** installed
- **SQL Server** (Express or Full version)
- **ODBC Driver 17** for SQL Server
- **Git** for version control

### Installation

1. **Clone the repository**
   ```bash 
   git clone https://github.com/Nirshee/SimpleJobs.git
   cd SimpleJobs-backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/macOS  
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   # Copy environment template
   cp .env.example .env
   
   # Edit .env with your settings
   DATABASE_URL=mssql+pyodbc://[SERVER]/[DATABASE]?driver=ODBC+Driver+17+for+SQL+Server&Trusted_Connection=yes&TrustServerCertificate=yes
   ```

5. **Run the application**
   ```bash
   uvicorn app.main:app --reload
   ```

6. **Access the API**
   - **Swagger UI**: http://localhost:8000/docs
   - **Health Check**: http://localhost:8000/health
   - **Metrics**: http://localhost:8000/metrics

### 🐳 Docker Quick Start

```bash
# Run with Docker Compose (includes SQL Server)
docker-compose up -d

# Or build and run manually
docker build -t [SimpleJobs]-api .
docker run -p 8000:8000 [SimpleJobs]-api
```


### Project Structure
```
app/
├── controllers/           # API route handlers
│   └── job_controller.py  # Job-related endpoints
├── models/               # SQLAlchemy database models
│   └── job.py           # Job model definition
├── repositories/        # Data access layer
│   └── job_repository.py # Job data operations
├── schemas/            # Pydantic validation schemas
│   └── job.py         # Job data schemas
├── third_party/       # External API clients
│   └── arbeitnow_client.py # Job data fetching
├── database.py        # Database configuration
└── main.py           # FastAPI application setup
```

### Development Setup
```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run with hot reload
uvicorn app.main:app --reload --port 8000

# Run tests
pytest

# Format code
black app/
isort app/

# Lint code
flake8 app/
```

### Environment Variables
```bash
# .env file
DATABASE_URL=mssql+pyodbc://server/database?options
ENVIRONMENT=development
LOG_LEVEL=INFO
FASTAPI_HOST=0.0.0.0
FASTAPI_PORT=8000
```

## 🚀 Deployment

### Production Environment
```bash
# Install production dependencies
pip install -r requirements.txt

# Set environment variables
export DATABASE_URL="your-production-db-url"
export ENVIRONMENT="production"

# Run with Gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

**⭐ If you found this project helpful, please give it a star on GitHub!**

