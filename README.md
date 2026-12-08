
# Pehla Kadam – Fresher Job Discovery Platform

**Live Demo:** https://job-feed-engineering.onrender.com/

**GitHub Repository:** https://github.com/Shanmukha1605/job-feed-engineering

A fresher-focused job discovery platform with a FastAPI backend and responsive frontend.

## Features

- Fresher-friendly job listings
- Search jobs by title
- Filter jobs by city
- City alias normalization
- Duplicate job detection
- Newest-first sorting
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
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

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

## Dataset Note

The included dataset contains fictional sample job listings for demonstrating search, filtering and deduplication. Example application URLs are placeholders, not real job vacancies.
