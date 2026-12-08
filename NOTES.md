
# Notes
- **Broke:** `normalize_city` used case-sensitive aliases; `min_years` selected the last number instead of the lowest; `dedupe` compared raw strings, missing case, spacing and city-alias duplicates.
- **Changed:** Made city aliases case-insensitive; selected the minimum experience value; normalized company, title and city; canonicalized URLs and merged duplicate groups transitively using union-find.
- **Found beyond tests:** Deduplication could merge posts with different experience requirements and drop fresher copies. Now the record with the lowest minimum experience wins.
- **Result:** 325 raw records -> 231 unique jobs -> 176 fresher-friendly jobs.
- **Added:** `search()` with city/title filters and newest-first sorting; FastAPI `GET /jobs`; Swagger docs; responsive frontend; additional search and API tests. Original tests untouched.
- **Threw away:** Adding experience to the deduplication key because original test dictionaries may not contain that field. No database, authentication or Docker because JSON is sufficient for this task.
- **Limitations:** No pagination; Remote is treated as a separate city; `.title()` can alter unusual names; unknown cities return an empty list.
- **Deployment:** Successfully deployed on Render at https://job-feed-engineering.onrender.com/
- **Dataset:** Fictional sample listings with placeholder application URLs, used to demonstrate the job feed functionality.
