"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, os, re

DEFAULT_DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "jobs.json")

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path=DEFAULT_DATA):
    # default is resolved from the package location, so it works from any working directory
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = " ".join(city.split())
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = tuple(" ".join(str(j[f]).split()).lower() for f in ("company", "title"))
        k += (normalize_city(j["city"]).lower(),)
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Clean the jobs, optionally filter by city / title text / fresher, newest first.

    city: matched after normalisation, case-insensitive ("bangalore" finds Bengaluru).
    role_contains: case-insensitive substring of the job title.
    fresher_only: True (default) keeps only posts that accept 0-1 years.
    Works on raw or already-cleaned jobs (cleaning is idempotent).
    """
    out = [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]
    if fresher_only:
        out = [j for j in out if is_fresher(j)]
    if city and city.strip():
        want = normalize_city(city)
        out = [j for j in out if j["city"] == want]
    if role_contains and role_contains.strip():
        needle = " ".join(role_contains.split()).lower()
        out = [j for j in out if needle in " ".join(j["title"].split()).lower()]
    return sorted(out, key=lambda j: (j["posted_on"], j["id"]), reverse=True)
