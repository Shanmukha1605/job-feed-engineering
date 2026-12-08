# Pehla Kadam Job Feed
# Pehla Kadam – Fresher Job Discovery Platform

**Live Demo:** https://job-feed-engineering.onrender.com/

**GitHub Repository:** https://github.com/Shanmukha1605/job-feed-engineering

A fresher-focused job discovery platform with a FastAPI backend and responsive frontend.

## Features

- Fresher-friendly job listings
- Search jobs by title
- Filter jobs by city
- Duplicate job detection
- REST API using FastAPI
- Responsive user interface

## Tech Stack

- Python
- FastAPI
- HTML, CSS and JavaScript
- JSON dataset
- Pytest

## Run Locally

```bash
pip install -r requirements.txt
uvicorn app:app --reload
```

Open http://127.0.0.1:8000/

## API

- `GET /jobs` – List fresher jobs
- `GET /jobs?city=Pune` – Filter by city
- `GET /jobs?q=analyst` – Search by job title
- `GET /docs` – Swagger API documentation

## Testing

```bash
python -m pytest -q
```

**Test Result:** 15 passed.
Fixed `jobfeed/feed.py` (the 3 failing tests pass, tests untouched), added `search()`, a small API and a mobile-first page.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate      macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pytest -q
uvicorn app:app --reload
```
Open http://127.0.0.1:8000 for the page, `/jobs` for the API, `/docs` for interactive API docs.

## Search API
`GET /jobs?city=Pune&q=analyst` returns a JSON list, newest first, fresher posts only by default.
- `city`: aliases work and case is ignored (`bangalore` finds Bengaluru)
- `q`: case-insensitive text in the job title
- `fresher_only=false`: include all experience levels
- Total count is in the `X-Total-Count` response header

## Deploy (Render / Railway)
Build: `pip install -r requirements.txt`   Start: `uvicorn app:app --host 0.0.0.0 --port $PORT`
