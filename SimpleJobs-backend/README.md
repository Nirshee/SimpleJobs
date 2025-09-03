# Job Search API

A comprehensive job search API built with FastAPI, SQLAlchemy, and PostgreSQL.

## Features

- ✅ **Job Management**: CRUD operations for jobs
- ✅ **Advanced Search & Filtering**: Location, company, remote, job types, tags, full-text search
- ✅ **Data Integration**: Fetches jobs from Arbeitnow API with deduplication
- ✅ **Analytics**: Pandas-powered job market insights
- ✅ **Monitoring**: Prometheus metrics for API health
- ✅ **API Documentation**: Auto-generated Swagger docs at `/docs`
- ✅ **Database**: PostgreSQL with SQLAlchemy ORM

## Quick Start

1. **Clone and setup:**
   ```bash
   git clone <repository>
   cd job-search-api
   ```

2. **Run with Docker:**
   ```bash
   docker-compose up -d
   ```

3. **Or run locally:**
   ```bash
   # Install dependencies
   pip install -r requirements.txt
   
   # Setup PostgreSQL database
   # Update DATABASE_URL in .env
   
   # Run the application
   cd app
   python main.py
   ```

4. **Access the API:**
   - API Documentation: http://localhost:8000/docs
   - Health Check: http://localhost:8000/health
   - Metrics: http://localhost:8000/metrics

## API Endpoints

### Jobs
- `GET /api/v1/jobs/` - Search and filter jobs
- `POST /api/v1/jobs/` - Create a new job
- `GET /api/v1/jobs/{job_id}` - Get job by ID
- `PUT /api/v1/jobs/{job_id}` - Update job
- `DELETE /api/v1/jobs/{job_id}` - Delete job

### Analytics
- `GET /api/v1/jobs/analytics/` - Get job market analytics

### Data Management
- `POST /api/v1/jobs/refresh/` - Refresh jobs from Arbeitnow API

## Search Parameters

- `location`: Filter by job location
- `company_name`: Filter by company name
- `remote`: Filter remote jobs (true/false)
- `job_types`: Filter by job types
- `tags`: Filter by tags
- `search_term`: Search in title and description
- `limit`: Number of results (default: 50, max: 100)
- `offset`: Pagination offset

## Example Searches

```bash
# Search for remote jobs in India
curl "http://localhost:8000/api/v1/jobs/?location=India&remote=true"

# Search for Python developer jobs
curl "http://localhost:8000/api/v1/jobs/?search_term=Python"

# Get analytics
curl "http://localhost:8000/api/v1/jobs/analytics/"
```

## Architecture

- **FastAPI**: Modern, fast web framework for building APIs
- **SQLAlchemy**: SQL toolkit and Object-Relational Mapping
- **PostgreSQL**: Robust relational database
- **Pandas**: Data analysis and processing
- **Prometheus**: Monitoring and metrics
- **Pydantic**: Data validation using Python type annotations

## Database Schema

The `Job` model includes:
- Basic info: title, company_name, location, description, url
- Classifications: job_types, tags, remote flag
- Metadata: created_at, updated_at
- Indexes for optimized querying

## Monitoring

Prometheus metrics are available at `/metrics`:
- `api_requests_total`: Total API requests counter
- `api_request_duration_seconds`: Request duration histogram

## Development

The application supports hot reload in development mode. The startup process automatically:
1. Creates database tables
2. Fetches initial job data from Arbeitnow
3. Transforms and stores data with deduplication

## Future Enhancements

- React frontend integration
- Advanced filtering with Elasticsearch
- Job recommendation engine
- Email notifications for job alerts
- Authentication and user management