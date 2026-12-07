"""Job feed API.  GET /jobs?city=Pune&q=analyst  ->  JSON list, newest first.  Docs at /docs."""
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Query, Response
from fastapi.responses import FileResponse

from jobfeed.feed import load, search

BASE_DIR = Path(__file__).resolve().parent
JOBS = load(str(BASE_DIR / "data" / "jobs.json"))

app = FastAPI(title="Pehla Kadam Job Feed", version="1.0.0")


@app.get("/", include_in_schema=False)
def home():  # optional mobile-first page that calls /jobs
    return FileResponse(BASE_DIR / "static" / "index.html")


@app.get("/jobs")
def get_jobs(
    response: Response,
    city: Optional[str] = Query(None, description="City, e.g. Pune (aliases like Bangalore work)"),
    q: Optional[str] = Query(None, description="Text to find in the job title"),
    fresher_only: bool = Query(True, description="Only posts that accept 0-1 years"),
):
    results = search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
    response.headers["X-Total-Count"] = str(len(results))
    return results
