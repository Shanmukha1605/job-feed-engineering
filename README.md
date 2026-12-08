
# Pehla Kadam – Fresher Job Discovery Platform

**Live Demo:** https://job-feed-engineering.onrender.com/

**GitHub Repository:** https://github.com/Shanmukha1605/job-feed-engineering

A fresher-focused job discovery platform built to help users explore entry-level job opportunities through search and city filtering.

## Features

- Fresher-friendly job listings
- Search jobs by title
- Filter jobs by city
- Case-insensitive city alias normalization
- Duplicate job detection
- Newest-first sorting
- REST API using FastAPI
- Responsive user interface
- Loading and empty states

## Screenshots

### Homepage
![Pehla Kadam Homepage](docs/homepage.png)

### Job Search and City Filtering
![Search Results](docs/search-results.png)

### Backend API Response
![API Response](docs/api-response.png)

### Automated Test Results
![Test Results](docs/test-results.png)

## Tech Stack

- Python
- FastAPI
- HTML, CSS and JavaScript
- JSON dataset
- Pytest

## Run Locally

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

pip install -r requirements.txt
python -m uvicorn app:app --reload
```

Open http://127.0.0.1:8000/

## API Endpoints

| Endpoint | Description |
|---|---|
| `GET /jobs` | List fresher-friendly jobs |
| `GET /jobs?city=Pune` | Filter by city |
| `GET /jobs?q=analyst` | Search by job title |
| `GET /jobs?city=Pune&q=analyst` | Combine filters |
| `GET /jobs?fresher_only=false` | Include all experience levels |
| `GET /docs` | Interactive Swagger documentation |

## Testing

Run:

```bash
python -m pytest -q
```

**Verified result:** 15 tests passed.

## Dataset

The dataset contains fictional sample job listings used to demonstrate search, filtering and deduplication. Application URLs are placeholders, not real job vacancies.

## Deployment

Hosted on Render:

https://job-feed-engineering.onrender.com/

Build command:

```bash
pip install -r requirements.txt
```

Start command:

```bash
uvicorn app:app --host 0.0.0.0 --port $PORT
```
