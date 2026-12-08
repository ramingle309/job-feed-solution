from jobfeed.feed import load, search, fresher_feed
from app import app


def test_search_filters_and_sorts():
    jobs = load()
    r = search(jobs, city="pune", role_contains="ANALYST")
    assert r and all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in r)
    dates = [j["posted_on"] for j in r]
    assert dates == sorted(dates, reverse=True)


def test_search_aliases_and_fresher_flag():
    jobs = load()
    assert {j["city"] for j in search(jobs, city="Bangalore")} == {"Bengaluru"}
    assert len(search(jobs, fresher_only=False)) > len(search(jobs))
    assert len(search(jobs)) == len(fresher_feed(jobs))


def test_endpoint():
    c = app.test_client()
    r = c.get("/jobs?city=Pune&q=analyst")
    assert r.status_code == 200 and isinstance(r.get_json(), list)
    assert c.get("/jobs?fresher_only=false").get_json() != c.get("/jobs").get_json()
