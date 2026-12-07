from jobfeed.feed import load, search, fresher_feed, normalize_city
from fastapi.testclient import TestClient
import app as app_module

JOBS = load("data/jobs.json")

def test_search_newest_first_and_fresher_only():
    r = search(JOBS)
    assert r and [j["posted_on"] for j in r] == sorted((j["posted_on"] for j in r), reverse=True)
    assert len(r) == len(fresher_feed(JOBS))

def test_city_and_role_filters_case_insensitive():
    r = search(JOBS, city="bangalore", role_contains="ANALYST")
    assert r and all(j["city"] == "Bengaluru" and "analyst" in j["title"].lower() for j in r)

def test_delhi_and_new_delhi_are_one_city_and_no_dupes():
    r = search(JOBS, fresher_only=False)
    keys = [(j["company"].lower(), j["title"].lower(), j["city"]) for j in r]
    assert len(keys) == len(set(keys))
    assert {j["city"] for j in r}.isdisjoint({"Delhi", "Gurgaon", "Navi Mumbai", "PUNE", "bangalore"})

def test_fresher_only_false_returns_more():
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))

def test_empty_inputs_ignored_and_no_match_is_empty():
    assert search(JOBS, city="", role_contains="  ") == search(JOBS)
    assert search(JOBS, city="Atlantis") == []

def test_http_endpoint_and_docs():
    c = TestClient(app_module.app)
    r = c.get("/jobs", params={"city": "Pune", "q": "analyst"})
    d = r.json()
    assert r.status_code == 200 and isinstance(d, list) and d and all(j["city"] == "Pune" for j in d)
    assert r.headers["X-Total-Count"] == str(len(d))
    assert len(c.get("/jobs", params={"fresher_only": "false"}).json()) > len(c.get("/jobs").json())
    assert c.get("/docs").status_code == 200 and c.get("/").status_code == 200

def test_dedupe_keeps_fresher_copy():
    from jobfeed.feed import dedupe
    senior = {"company": "A", "title": "T", "city": "Delhi", "experience": "3-5 years"}
    fresher = {"company": "a", "title": "t", "city": "New Delhi", "experience": "Fresher"}
    assert dedupe([senior, fresher]) == [fresher]


def test_missing_fields_do_not_crash():
    from jobfeed.feed import min_years, is_fresher, dedupe
    assert min_years(None) is None and min_years("") is None
    assert is_fresher({}) is False
    assert normalize_city(None) == ""
    assert len(search([{"company": "A", "title": "T", "city": "Pune"}], fresher_only=False)) == 1
    assert len(dedupe([{"company": "A", "title": "T"}, {"company": "a", "title": "t"}])) == 1


def test_canonical_url_strips_tracking_but_keeps_real_params():
    from jobfeed.feed import canonical_url
    assert canonical_url("HTTPS://X.com/1/?utm_source=feed&gclid=9#top") == "https://x.com/1"
    assert canonical_url("https://x.com/job?id=7&utm_medium=a") == "https://x.com/job?id=7"
    assert canonical_url(None) == ""

def test_dedupe_by_url_when_titles_differ_only_by_tracking():
    from jobfeed.feed import dedupe
    a = {"company": "A", "title": "Dev", "city": "Pune", "url": "https://x/1"}
    b = {"company": "A2", "title": "Dev II", "city": "Pune", "url": "https://x/1?utm_source=feed"}
    c = {"company": "A", "title": "Dev", "city": "Pune", "url": "https://x/2"}
    assert dedupe([a, b]) == [a]
    assert dedupe([a, c]) == [a]            # same identity, different url -> still duplicate
    assert len(dedupe([a, {"company": "Z", "title": "Q", "city": "Pune", "url": "https://x/2"}])) == 2


def test_min_years_is_really_the_minimum():
    from jobfeed.feed import min_years
    assert min_years("3-1 years") == 1
    assert min_years("5+ years") == 5 and min_years("0-2 yrs") == 0

def test_dedupe_merges_chained_duplicates():
    from jobfeed.feed import dedupe
    A = {"company": "A", "title": "T", "city": "Pune", "url": "https://x/1", "experience": "3-5 years"}
    B = {"company": "B", "title": "U", "city": "Pune", "url": "https://x/2", "experience": "Fresher"}
    C = {"company": "A", "title": "T", "city": "Pune", "url": "https://x/2", "experience": "2+ years"}
    assert dedupe([A, B, C]) == [B]          # one group, fresher copy kept
    assert dedupe([C, B, A]) == [B]          # order does not matter
    D = {"company": "D", "title": "V", "city": "Pune", "url": "https://x/9", "experience": "1-3 years"}
    assert dedupe([A, D, B, C]) == [B, D]    # groups keep first-seen order
