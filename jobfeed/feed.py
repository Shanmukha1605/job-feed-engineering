"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    if not city:
        return ""
    c = " ".join(str(city).split())  # trim + collapse inner spaces
    return CITY_ALIASES.get(c.lower(), c.title())  # alias lookup is case-insensitive

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    if not experience:
        return None
    e = str(experience).lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None  # lowest number: "0-2 yrs" -> 0, "3-1 years" -> 1

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience"))
    return y is not None and y <= 1

def _norm(text):
    return " ".join(str(text or "").split()).lower()

def _years(job):
    y = min_years(job.get("experience"))
    return 99 if y is None else y

TRACKING_PARAMS = {"fbclid", "gclid", "ref", "source"}

def canonical_url(url):
    """URL without tracking params (utm_*, fbclid, ...), fragment, trailing slash or host case."""
    if not url:
        return ""
    p = urlsplit(str(url).strip())
    query = [(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True)
             if not k.lower().startswith("utm_") and k.lower() not in TRACKING_PARAMS]
    return urlunsplit((p.scheme.lower(), p.netloc.lower(), p.path.rstrip("/") or "/",
                       urlencode(sorted(query)), ""))

def dedupe(jobs):
    """Remove the same post listed twice.

    Two posts are the same if company + title + city match (ignoring case, extra spaces
    and city aliases) OR their URLs match once tracking params are stripped. Matches are
    transitive: if A~B by identity and B~C by URL, all three are one group (union-find).
    From each group keep the post that accepts the fewest years, so a fresher post is never
    dropped for a senior copy (ties: first seen). Groups keep first-seen order."""
    jobs = list(jobs)
    parent = list(range(len(jobs)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]  # path halving
            i = parent[i]
        return i

    seen = {}  # identity or url key -> index of the first post that had it
    for i, j in enumerate(jobs):
        keys = [("id", _norm(j.get("company")), _norm(j.get("title")), normalize_city(j.get("city")).lower())]
        url = canonical_url(j.get("url"))
        if url:
            keys.append(("url", url))
        for k in keys:
            if k in seen:
                ra, rb = find(i), find(seen[k])
                if ra != rb:
                    parent[max(ra, rb)] = min(ra, rb)  # smaller index stays root = first seen
            else:
                seen[k] = i

    best = {}
    for i, j in enumerate(jobs):
        r = find(i)
        if r not in best or _years(j) < _years(jobs[best[r]]):
            best[r] = i
    return [jobs[best[r]] for r in sorted(best)]

def clean(jobs):
    """Dedupe, then normalise city names."""
    return [dict(j, city=normalize_city(j.get("city"))) for j in dedupe(jobs)]

def fresher_feed(jobs):
    return [j for j in clean(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Clean the jobs, filter them, return newest first.

    city: matched after normalisation, case-insensitive ("bangalore" finds Bengaluru).
    role_contains: case-insensitive substring of the job title.
    fresher_only: keep only posts that accept 0-1 years (default True).
    """
    out = clean(jobs)
    if fresher_only:
        out = [j for j in out if is_fresher(j)]
    if city and city.strip():
        want = normalize_city(city).lower()
        out = [j for j in out if j["city"].lower() == want]
    if role_contains and role_contains.strip():
        needle = _norm(role_contains)
        out = [j for j in out if needle in _norm(j.get("title"))]
    return sorted(out, key=lambda j: (j.get("posted_on") or "", str(j.get("id", ""))), reverse=True)
