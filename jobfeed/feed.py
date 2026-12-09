"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip().lower()
    return CITY_ALIASES.get(c, c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1


def dedupe(jobs):
    """Remove duplicate posts, ignoring case and URL tracking parameters."""
    seen, seen_urls, out = set(), set(), []

    for j in jobs:
        company = j["company"].strip().casefold()
        title = j["title"].strip().casefold()
        city = normalize_city(j["city"]).casefold()

        key = (company, title, city)

        url = j.get("url", "").strip()
        canonical_url = None

        if url:
            parts = urlsplit(url)
            query = [
                (k, v) for k, v in parse_qsl(parts.query)
                if not k.lower().startswith("utm_")
                and k.lower() not in {"fbclid", "gclid", "mc_cid", "mc_eid"}
            ]

            canonical_url = urlunsplit((
                parts.scheme.lower(),
                parts.netloc.lower(),
                parts.path,
                urlencode(sorted(query)),
                ""
            ))

        if key in seen or (canonical_url and canonical_url in seen_urls):
            continue

        seen.add(key)
        if canonical_url:
            seen_urls.add(canonical_url)

        out.append(j)

    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


# ====== New code by me =======

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Search jobs by city and role, optionally limiting results to freshers."""

    # Start with all jobs or the fresher feed
    if fresher_only:
        results = fresher_feed(jobs)
    else:
        results = [
            dict(j, city=normalize_city(j["city"]))
            for j in dedupe(jobs)
        ]

    # Filter by city
    if city:
        target_city = normalize_city(city).casefold()
        results = [
            job for job in results
            if normalize_city(job["city"]).casefold() == target_city
        ]

    # Filter by job title
    if role_contains:
        query = role_contains.strip().casefold()
        results = [
            job for job in results
            if query in job["title"].casefold()
        ]

    # Sort newest first
    results.sort(
        key=lambda job: job.get("posted_on", ""),
        reverse=True
    )

    return results

